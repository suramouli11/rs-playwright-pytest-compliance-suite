from .base_page import BasePage


class DashboardPage(BasePage):
    """Page Object for the Compliance Execution Dashboard."""

    PATH = "/dashboard"
    HEADER = "[data-testid='dashboard-title']"
    TOTAL_RUNS_CARD = "[data-testid='kpi-total-runs']"
    PASS_RATE_CARD = "[data-testid='kpi-pass-rate']"
    FLAKINESS_CARD = "[data-testid='kpi-flakiness']"
    SUITE_FILTER = "[data-testid='filter-suite']"
    RUN_ROWS = "table[data-testid='runs-table'] tbody tr"
    TRIGGER_RUN_BTN = "[data-testid='btn-trigger-run']"

    def load(self) -> "DashboardPage":
        self.open(self.PATH)
        self.wait_for_visible(self.HEADER)
        return self

    def filter_by_suite(self, suite_name: str) -> "DashboardPage":
        self.page.select_option(self.SUITE_FILTER, label=suite_name)
        return self

    def get_kpis(self) -> dict:
        return {
            "total_runs": self.text_of(self.TOTAL_RUNS_CARD),
            "pass_rate": self.text_of(self.PASS_RATE_CARD),
            "flakiness": self.text_of(self.FLAKINESS_CARD),
        }

    def visible_run_count(self) -> int:
        return self.page.locator(self.RUN_ROWS).count()

    def trigger_new_run(self) -> None:
        self.click(self.TRIGGER_RUN_BTN)
