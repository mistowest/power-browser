"""MCP tool registration and stdio entry point."""

import asyncio

from mcp.server.fastmcp import FastMCP

from power_browser.browser import BrowserManager
from power_browser.config import Settings

settings = Settings.from_env()
browser = BrowserManager(settings)
mcp = FastMCP("Power Browser")


@mcp.tool()
async def browser_navigate(url: str) -> dict[str, str]:
    """Navigate the current tab to a public HTTP(S) URL."""
    return await browser.navigate(url)


@mcp.tool()
async def browser_inspect(tab_index: int = 0) -> dict[str, str]:
    """Return the current URL, page title, and bounded visible page text."""
    return await browser.inspect(tab_index)


@mcp.tool()
async def browser_click(selector: str, tab_index: int = 0) -> str:
    """Click the first page element matching a CSS selector."""
    return await browser.click(selector, tab_index)


@mcp.tool()
async def browser_fill(selector: str, value: str, tab_index: int = 0) -> str:
    """Fill the first form element matching a CSS selector."""
    return await browser.fill(selector, value, tab_index)


@mcp.tool()
async def browser_screenshot(tab_index: int = 0) -> str:
    """Save a full-page screenshot and return its local output path."""
    return await browser.screenshot(tab_index)


@mcp.tool()
async def browser_back(tab_index: int = 0) -> str:
    """Navigate the selected tab backward in its history."""
    return await browser.navigate_history("back", tab_index)


@mcp.tool()
async def browser_forward(tab_index: int = 0) -> str:
    """Navigate the selected tab forward in its history."""
    return await browser.navigate_history("forward", tab_index)


@mcp.tool()
async def browser_tabs() -> list[dict[str, str | int]]:
    """List all currently managed browser tabs."""
    return await browser.list_tabs()


@mcp.tool()
async def browser_new_tab(url: str | None = None) -> dict[str, str | int]:
    """Create a tab, optionally navigating it to a public HTTP(S) URL."""
    return await browser.new_tab(url)


@mcp.tool()
async def browser_select_tab(tab_index: int) -> str:
    """Bring a managed tab to the foreground."""
    return await browser.select_tab(tab_index)


@mcp.tool()
async def browser_close_tab(tab_index: int) -> str:
    """Close a managed tab."""
    return await browser.close_tab(tab_index)


@mcp.tool()
async def browser_shutdown() -> str:
    """Close the browser and release all browser resources."""
    await browser.close()
    return "Power Browser session shut down."


def main() -> None:
    mcp.run(transport="stdio")


if __name__ == "__main__":
    main()
