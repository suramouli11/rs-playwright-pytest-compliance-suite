import random
import string
from typing import Dict, List


def generate_run_payload(suite: str = "ethernet-100g", environment: str = "linux-x64") -> Dict[str, object]:
    suffix = "".join(random.choices(string.ascii_lowercase + string.digits, k=6))
    return {
        "run_name": f"{suite}-{suffix}",
        "suite": suite,
        "environment": environment,
        "tags": ["compliance", "automated", "ci-gate"],
    }


def compute_suite_metrics(results: List[Dict[str, str]]) -> Dict[str, float]:
    total = len(results)
    if total == 0:
        return {"total": 0, "passed": 0, "failed": 0, "pass_rate_pct": 0.0, "flakiness_pct": 0.0}
    passed = sum(1 for r in results if r.get("outcome") == "passed")
    failed = sum(1 for r in results if r.get("outcome") == "failed")
    flaky = sum(1 for r in results if r.get("retried") == "true" and r.get("outcome") == "passed")
    return {
        "total": total,
        "passed": passed,
        "failed": failed,
        "pass_rate_pct": round((passed / total) * 100.0, 2),
        "flakiness_pct": round((flaky / total) * 100.0, 2),
    }
