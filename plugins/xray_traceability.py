import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Dict, List

_RESULTS: List[Dict[str, object]] = []


def pytest_configure(config):
    config.addinivalue_line("markers", "xray(key): link test to Jira/Xray requirement ID")


def pytest_runtest_makereport(item, call):
    if call.when != "call":
        return
    marker = item.get_closest_marker("xray")
    xray_keys = list(marker.args) if marker else []
    outcome = "passed" if call.excinfo is None else "failed"
    _RESULTS.append(
        {
            "nodeid": item.nodeid,
            "outcome": outcome,
            "duration_sec": round(call.duration, 4),
            "xray_keys": xray_keys,
            "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        }
    )


def pytest_sessionfinish(session, exitstatus):
    out_dir = Path("reports")
    out_dir.mkdir(parents=True, exist_ok=True)
    total = len(_RESULTS)
    passed = sum(1 for r in _RESULTS if r["outcome"] == "passed")
    failed = total - passed
    payload = {
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "exit_status": exitstatus,
        "summary": {
            "total": total,
            "passed": passed,
            "failed": failed,
            "pass_rate_pct": round((passed / total) * 100.0, 2) if total else 0.0,
        },
        "tests": _RESULTS,
    }
    (out_dir / "xray_results.json").write_text(json.dumps(payload, indent=2), encoding="utf-8")
