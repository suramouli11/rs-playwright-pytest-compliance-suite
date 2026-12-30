from typing import Optional


class BasePage:
    """Abstract Playwright Page Object base providing consistent wait and assertion contracts."""

    DEFAULT_TIMEOUT_MS = 10_000

    def __init__(self, page, base_url: str) -> None:
        self.page = page
        self.base_url = base_url.rstrip("/")

    def open(self, path: str = "/") -> None:
        target = f"{self.base_url}/{path.lstrip('/')}"
        self.page.goto(target, wait_until="networkidle", timeout=self.DEFAULT_TIMEOUT_MS)

    def wait_for_visible(self, selector: str, timeout_ms: Optional[int] = None) -> None:
        self.page.locator(selector).first.wait_for(
            state="visible",
            timeout=timeout_ms or self.DEFAULT_TIMEOUT_MS,
        )

    def click(self, selector: str) -> None:
        self.wait_for_visible(selector)
        self.page.locator(selector).first.click()

    def fill(self, selector: str, value: str) -> None:
        self.wait_for_visible(selector)
        self.page.locator(selector).first.fill(value)

    def text_of(self, selector: str) -> str:
        self.wait_for_visible(selector)
        return self.page.locator(selector).first.inner_text().strip()
