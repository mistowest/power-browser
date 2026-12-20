import pytest

from power_browser.security import UnsafeUrlError, validate_url


@pytest.mark.asyncio
@pytest.mark.parametrize(
    "url",
    [
        "file:///etc/passwd",
        "ftp://example.com",
        "http://localhost",
        "http://127.0.0.1",
        "http://192.168.1.1",
        "http://[::1]",
        "http://user:pass@example.com",
    ],
)
async def test_rejects_unsafe_urls(url: str) -> None:
    with pytest.raises(UnsafeUrlError):
        await validate_url(url)


@pytest.mark.asyncio
async def test_accepts_public_https_domain() -> None:
    assert await validate_url("https://example.com") == "https://example.com"
