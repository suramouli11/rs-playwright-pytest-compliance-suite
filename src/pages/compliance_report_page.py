from .base_page import BasePage


class ComplianceReportPage(BasePage):
    """Page Object for individual Compliance Run Reports & Xray links."""

    STATUS_BADGE = "[data-testid='run-status-badge']"
    PASS_COUNT = "[data-testid='metric-passed']"
    FAIL_COUNT = "[data-testid='metric-failed']"
    XRAY_LINKS = "[data-testid='xray-link']"
    DOWNLOAD_JUNIT_BTN = "[data-testid='btn-download-junit']"

    def open_report(self, run_id: str) -> "ComplianceReportPage":
        self.open(f"/runs/{run_id}")
        self.wait_for_visible(self.STATUS_BADGE)
        return self

    def status(self) -> str:
        return self.text_of(self.STATUS_BADGE).upper()

    def linked_xray_keys(self) -> list:
        return [el.inner_text().strip() for el in self.page.locator(self.XRAY_LINKS).all()]

    def summary_counts(self) -> dict:
        return {
            "passed": int(self.text_of(self.PASS_COUNT)),
            "failed": int(self.text_of(self.FAIL_COUNT)),
        }
