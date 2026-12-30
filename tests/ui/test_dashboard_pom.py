import pytest
from src.pages.dashboard_page import DashboardPage
from src.pages.compliance_report_page import ComplianceReportPage


class _FakeLocator:
    def __init__(self, text="", count_val=0):
        self._text = text
        self._count = count_val
        self.first = self

    def wait_for(self, state="visible", timeout=10000):
        return None

    def click(self):
        return None

    def fill(self, value):
        self._text = value

    def inner_text(self):
        return self._text

    def count(self):
        return self._count

    def all(self):
        return [_FakeLocator(text=k) for k in ["RS-101", "RS-102"]]


class _FakePage:
    def __init__(self):
        self.last_url = None
        self.selected_suite = None
        self._map = {
            DashboardPage.TOTAL_RUNS_CARD: _FakeLocator("42"),
            DashboardPage.PASS_RATE_CARD: _FakeLocator("98.6%"),
            DashboardPage.FLAKINESS_CARD: _FakeLocator("1.4%"),
            DashboardPage.RUN_ROWS: _FakeLocator(count_val=5),
            ComplianceReportPage.STATUS_BADGE: _FakeLocator("PASSED"),
            ComplianceReportPage.PASS_COUNT: _FakeLocator("416"),
            ComplianceReportPage.FAIL_COUNT: _FakeLocator("4"),
            ComplianceReportPage.XRAY_LINKS: _FakeLocator(),
        }

    def goto(self, url, wait_until="networkidle", timeout=10000):
        self.last_url = url

    def locator(self, selector):
        return self._map.get(selector, _FakeLocator())

    def select_option(self, selector, label):
        self.selected_suite = label


@pytest.mark.ui
@pytest.mark.smoke
@pytest.mark.xray("RS-201")
def test_dashboard_pom_kpis_and_filtering():
    page = _FakePage()
    dash = DashboardPage(page, "127.0.0.1:8080").load().filter_by_suite("ethernet-100g")
    assert page.last_url.endswith("/dashboard")
    assert page.selected_suite == "ethernet-100g"
    assert dash.get_kpis()["pass_rate"] == "98.6%"
    assert dash.visible_run_count() == 5


@pytest.mark.ui
@pytest.mark.regression
@pytest.mark.xray("RS-202")
def test_compliance_report_pom_status_and_xray_links():
    page = _FakePage()
    report = ComplianceReportPage(page, "127.0.0.1:8080").open_report("run-001")
    assert report.status() == "PASSED"
    assert report.linked_xray_keys() == ["RS-101", "RS-102"]
    assert report.summary_counts() == {"passed": 416, "failed": 4}
