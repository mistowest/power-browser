"""URL validation and SSRF-oriented network destination checks."""

import asyncio
import ipaddress
import socket
from urllib.parse import urlsplit


class UnsafeUrlError(ValueError):
    """Raised when a URL violates the browser network policy."""


def _is_public_address(address: str) -> bool:
    ip = ipaddress.ip_address(address.split("%", maxsplit=1)[0])
    return ip.is_global


async def validate_url(url: str) -> str:
    """Validate a URL and resolve its host to reject non-public destinations."""
    try:
        parsed = urlsplit(url)
        if parsed.scheme not in {"http", "https"}:
            raise UnsafeUrlError("Only HTTP and HTTPS URLs are allowed.")
        if not parsed.hostname:
            raise UnsafeUrlError("The URL must include a hostname.")
        if parsed.username or parsed.password:
            raise UnsafeUrlError("Credentials embedded in URLs are not allowed.")
        host = parsed.hostname.rstrip(".").lower()
        if host == "localhost" or host.endswith(".localhost") or host.endswith(".local"):
            raise UnsafeUrlError("Local network destinations are blocked.")
        try:
            literal = ipaddress.ip_address(host)
        except ValueError:
            literal = None
        if literal is not None:
            if not literal.is_global:
                raise UnsafeUrlError("Non-public IP destinations are blocked.")
        else:
            loop = asyncio.get_running_loop()
            try:
                records = await loop.run_in_executor(
                    None,
                    socket.getaddrinfo,
                    host,
                    parsed.port or (443 if parsed.scheme == "https" else 80),
                    0,
                    socket.SOCK_STREAM,
                )
            except socket.gaierror as exc:
                raise UnsafeUrlError("The hostname could not be resolved.") from exc
            addresses: set[str] = set()
            for record in records:
                address = record[4][0]
                if isinstance(address, str):
                    addresses.add(address)
            if not addresses or not all(_is_public_address(item) for item in addresses):
                raise UnsafeUrlError("Hostnames resolving to non-public IPs are blocked.")
        return url
    except ValueError as exc:
        if isinstance(exc, UnsafeUrlError):
            raise
        raise UnsafeUrlError("Malformed URL.") from exc
