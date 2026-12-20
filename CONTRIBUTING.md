# Contributing

Thanks for helping improve Power Browser.

## Development setup

    python -m venv .venv
    source .venv/bin/activate
    python -m pip install -e ".[dev]"
    python -m playwright install chromium

On Windows, activate .venv/Scripts/Activate.ps1.

## Quality checks

    ruff check .
    mypy src
    pytest

## Engineering rules

- Keep the MCP transport on stdio by default.
- Do not add unrestricted raw CDP or arbitrary JavaScript evaluation.
- Validate every navigation and outbound request against the network policy.
- Never expose secrets, cookies, browser storage, or local files by default.
- Add tests for security-sensitive behavior.
- Keep tool descriptions precise and parameter types explicit.
- Keep stdout reserved for MCP protocol messages; log diagnostics to stderr.

## Pull requests

Describe the problem, implementation, security implications, and test evidence. Do not include credentials, session cookies, or private browsing data in issues or pull requests.
