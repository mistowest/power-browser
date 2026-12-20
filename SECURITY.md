# Security Policy

## Supported security posture

Power Browser is a local MCP server intended to be launched by a trusted MCP client over stdio. It is not designed to be exposed as a public network service.

The default policy blocks non-HTTP(S) schemes and destinations resolving to non-public IP addresses. Raw CDP, arbitrary JavaScript execution, file URLs, cookie export, and arbitrary local filesystem access are intentionally excluded from the initial tool surface.

## Reporting a vulnerability

Do not publish credentials, session data, or exploit details in public issues. Contact the repository owner privately through GitHub to coordinate a responsible disclosure.

## Known limitations

The initial DNS-based destination check is defense in depth, not a complete network isolation boundary. DNS rebinding, complex redirect chains, browser implementation vulnerabilities, and malicious websites require additional hardening. Do not use this initial version as a security boundary for untrusted multi-tenant workloads.
