import pytest
from src.pages.dashboard_page import DashboardPage
from src.pages.compliance_report_page import ComplianceReportPage

playwright_sync = pytest.importorskip("playwright.sync_api")


@pytest.mark.ui
@pytest.mark.smoke
@pytest.mark.xray("RS-301")
def test_real_chromium_dashboard_kpis_and_report(mock_api_url):
    base_url = f"http://{mock_api_url}" if "://" not in mock_api_url else mock_api_url
    with playwright_sync.sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        try:
            dash = DashboardPage(page, base_url).load()
            kpis = dash.get_kpis()
            assert kpis["total_runs"] == "42"
            assert kpis["pass_rate"] == "98.6%"
            assert dash.visible_run_count() >= 3

            dash.filter_by_suite("pcie-gen5")
            assert page.locator("tr[data-suite='pcie-gen5']").is_visible()

            report = ComplianceReportPage(page, base_url).open_report("run-001")
            assert report.status() == "PASSED"
            assert report.linked_xray_keys() == ["RS-101", "RS-102"]
            assert report.summary_counts() == {"passed": 416, "failed": 4}
        finally:
            browser.close()
