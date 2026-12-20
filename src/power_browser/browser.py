"""Playwright browser lifecycle and managed tab operations."""

from typing import Any

from playwright.async_api import Browser, BrowserContext, Page, async_playwright

from power_browser.config import Settings
from power_browser.security import UnsafeUrlError, validate_url


class BrowserManager:
    def __init__(self, settings: Settings) -> None:
        self.settings = settings
        self._playwright: Any = None
        self._browser: Browser | None = None
        self._context: BrowserContext | None = None
        self._pages: list[Page] = []

    async def start(self) -> None:
        if self._browser is not None:
            return
        self._playwright = await async_playwright().start()
        self._browser = await self._playwright.chromium.launch(headless=self.settings.headless)
        self._context = await self._browser.new_context(accept_downloads=False)
        self._context.set_default_timeout(self.settings.timeout_ms)
        self._context.set_default_navigation_timeout(self.settings.timeout_ms)
        self._context.on("page", self._track_page)
        await self._context.route("**/*", self._guard_request)
        self._pages = [await self._context.new_page()]

    def _track_page(self, page: Page) -> None:
        if page not in self._pages:
            self._pages.append(page)

    async def _guard_request(self, route: Any) -> None:
        try:
            await validate_url(route.request.url)
            await route.continue_()
        except UnsafeUrlError:
            await route.abort("blockedbyclient")

    async def close(self) -> None:
        if self._context is not None:
            await self._context.close()
        if self._browser is not None:
            await self._browser.close()
        if self._playwright is not None:
            await self._playwright.stop()
        self._context = None
        self._browser = None
        self._playwright = None
        self._pages = []

    async def _ready(self) -> None:
        if self._context is None:
            await self.start()

    async def page(self, index: int = 0) -> Page:
        await self._ready()
        self._pages = [page for page in self._pages if not page.is_closed()]
        if index < 0 or index >= len(self._pages):
            raise ValueError(f"Tab index {index} does not exist.")
        return self._pages[index]

    async def navigate(self, url: str) -> dict[str, str]:
        safe_url = await validate_url(url)
        page = await self.page()
        response = await page.goto(safe_url, wait_until="domcontentloaded")
        return {
            "url": page.url,
            "title": await page.title(),
            "status": str(response.status if response else "unknown"),
        }

    async def inspect(self, index: int = 0) -> dict[str, str]:
        page = await self.page(index)
        text = await page.locator("body").inner_text()
        return {
            "url": page.url,
            "title": await page.title(),
            "text": text[: self.settings.max_text_chars],
        }

    async def click(self, selector: str, index: int = 0) -> str:
        page = await self.page(index)
        await page.locator(selector).first.click()
        return f"Clicked the first element matching: {selector}"

    async def fill(self, selector: str, value: str, index: int = 0) -> str:
        page = await self.page(index)
        await page.locator(selector).first.fill(value)
        return f"Filled the first element matching: {selector}"

    async def screenshot(self, index: int = 0) -> str:
        page = await self.page(index)
        self.settings.screenshot_dir.mkdir(parents=True, exist_ok=True)
        path = self.settings.screenshot_dir / "power-browser-current.png"
        await page.screenshot(path=path, full_page=True)
        return str(path)

    async def navigate_history(self, direction: str, index: int = 0) -> str:
        page = await self.page(index)
        if direction == "back":
            await page.go_back()
        else:
            await page.go_forward()
        return page.url

    async def list_tabs(self) -> list[dict[str, str | int]]:
        await self._ready()
        self._pages = [page for page in self._pages if not page.is_closed()]
        result: list[dict[str, str | int]] = []
        for index, page in enumerate(self._pages):
            result.append({"index": index, "url": page.url, "title": await page.title()})
        return result

    async def new_tab(self, url: str | None = None) -> dict[str, str | int]:
        await self._ready()
        assert self._context is not None
        self._pages = [page for page in self._pages if not page.is_closed()]
        if len(self._pages) >= self.settings.max_tabs:
            raise ValueError("The configured maximum number of tabs has been reached.")
        page = await self._context.new_page()
        self._track_page(page)
        if url:
            await page.goto(await validate_url(url), wait_until="domcontentloaded")
        return {"index": self._pages.index(page), "url": page.url, "title": await page.title()}

    async def close_tab(self, index: int = 0) -> str:
        page = await self.page(index)
        await page.close()
        self._pages = [item for item in self._pages if not item.is_closed()]
        return f"Closed tab {index}."

    async def select_tab(self, index: int = 0) -> str:
        page = await self.page(index)
        await page.bring_to_front()
        return f"Selected tab {index}: {page.url}"
