import pytest
from src.api.client import ComplianceAPIClient
from src.api.models import ComplianceRun
from src.utils.test_data import compute_suite_metrics, generate_run_payload


@pytest.mark.api
@pytest.mark.smoke
@pytest.mark.xray("RS-101")
def test_health_endpoint(mock_api_url):
    client = ComplianceAPIClient(f"http://{mock_api_url}" if "://" not in mock_api_url else mock_api_url)
    res = client.health()
    assert res["status_code"] == 200
    assert res["body"]["status"] == "ok"
    assert res["correlation_id"]


@pytest.mark.api
@pytest.mark.regression
@pytest.mark.xray("RS-102")
def test_list_and_trigger_compliance_run(mock_api_url):
    client = ComplianceAPIClient(f"http://{mock_api_url}" if "://" not in mock_api_url else mock_api_url)
    payload = generate_run_payload(suite="pcie-gen5", environment="linux-x64")
    created = client.trigger_run(suite=payload["suite"], environment=payload["environment"], tags=payload["tags"])
    assert created["status_code"] == 201
    run_id = created["body"]["run_id"]
    fetched = client.get_run(run_id)
    assert fetched["status_code"] == 200
    assert fetched["body"]["suite"] == "pcie-gen5"


@pytest.mark.api
@pytest.mark.regression
@pytest.mark.xray("RS-103")
def test_missing_run_returns_404(mock_api_url):
    client = ComplianceAPIClient(f"http://{mock_api_url}" if "://" not in mock_api_url else mock_api_url)
    res = client.get_run("non-existent-id")
    assert res["status_code"] == 404


@pytest.mark.api
@pytest.mark.flaky_guard
@pytest.mark.xray("RS-104")
def test_pass_rate_and_flakiness_calculations():
    run = ComplianceRun(run_id="r-1", suite="eth", status="PASSED", total_tests=1200, passed=1182, failed=18, duration_sec=420.5)
    assert run.pass_rate == 98.5
    metrics = compute_suite_metrics(
        [{"outcome": "passed"}] * 97
        + [{"outcome": "passed", "retried": "true"}] * 2
        + [{"outcome": "failed"}]
    )
    assert metrics["pass_rate_pct"] == 99.0
    assert metrics["flakiness_pct"] == 2.0
