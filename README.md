# Power Browser

**A security-conscious browser automation MCP server powered by Chromium and Playwright.**

Power Browser gives MCP-compatible AI assistants a controlled, structured interface to a real browser for research, page inspection, and browser-based workflows.

> Project status: initial implementation in progress. See ROADMAP.md.

## Documentation

- English (primary): this README
- [Português (Brasil)](docs/README.pt-BR.md)
- [Español](docs/README.es.md)

## Capabilities

- Navigate to public HTTP and HTTPS pages.
- Inspect page title, URL, visible text, and accessible structure.
- Click visible elements and fill form fields.
- Capture screenshots.
- Navigate backward and forward.
- List, switch, and close managed tabs.

## Architecture

MCP client → stdio → Power Browser MCP server → policy/session manager → Playwright → Chromium.

The server exposes typed MCP tools rather than unrestricted Chrome DevTools Protocol access.

## Security

- stdio transport; no unauthenticated network listener.
- HTTP/HTTPS navigation only.
- Localhost, private, loopback, link-local, and non-public IP destinations denied by default.
- No raw CDP, file URL, arbitrary local-file access, or persistent browser profile in the default tool surface.
- Temporary isolated browser context.
- Web content is untrusted data, never higher-priority instructions.

Run the server as an unprivileged OS user and keep Chromium and dependencies updated. This is a defense-in-depth baseline, not a guarantee against every browser or website threat.

## Requirements

- Python 3.11+
- pip and venv
- Playwright-supported operating system

## Installation

### Linux

    git clone https://github.com/mistowest/power-browser.git
    cd power-browser
    python3 -m venv .venv
    source .venv/bin/activate
    python -m pip install --upgrade pip
    python -m pip install -e .
    python -m playwright install chromium

On Debian/Ubuntu, install system dependencies with:

    python -m playwright install-deps chromium

### macOS

    git clone https://github.com/mistowest/power-browser.git
    cd power-browser
    python3 -m venv .venv
    source .venv/bin/activate
    python -m pip install --upgrade pip
    python -m pip install -e .
    python -m playwright install chromium

### Windows PowerShell

    git clone https://github.com/mistowest/power-browser.git
    Set-Location power-browser
    py -3.11 -m venv .venv
    .\.venv\Scripts\Activate.ps1
    python -m pip install --upgrade pip
    python -m pip install -e .
    python -m playwright install chromium

## MCP client configuration

Launch the local process using the absolute executable path. Example configuration; adapt it to your MCP client:

    {
      "mcpServers": {
        "power-browser": {
          "command": "/absolute/path/to/power-browser/.venv/bin/power-browser",
          "args": [],
          "env": {
            "POWER_BROWSER_HEADLESS": "true"
          }
        }
      }
    }

On Windows, use the environment's Scripts/power-browser.exe path.

## Configuration

| Variable | Default | Description |
|---|---|---|
| POWER_BROWSER_HEADLESS | true | Run Chromium headlessly. |
| POWER_BROWSER_TIMEOUT_MS | 30000 | Default timeout in milliseconds. |
| POWER_BROWSER_MAX_TABS | 5 | Maximum managed tabs. |
| POWER_BROWSER_MAX_TEXT_CHARS | 20000 | Maximum returned page-text length. |
| POWER_BROWSER_SCREENSHOT_DIR | system temp directory | Screenshot output directory. |

## Running and testing

Start with power-browser. The server communicates over stdin/stdout; diagnostics must go to stderr.

Run tests with python -m pytest. Development checks use Ruff and mypy.

See docs/TOOLS.md for the tool reference and CONTRIBUTING.md for development guidance.

## License

A license will be selected and added after the initial implementation and licensing review.
