import argparse
import json
import sys
from pathlib import Path


def evaluate_gate(report_path: Path, min_pass_rate: float) -> int:
    data = json.loads(report_path.read_text(encoding="utf-8"))
    summary = data.get("summary", {})
    pass_rate = float(summary.get("pass_rate_pct", 0.0))
    total = int(summary.get("total", 0))
    failed = int(summary.get("failed", 0))
    print(f"[QUALITY GATE] total={total} failed={failed} pass_rate={pass_rate:.2f}% (threshold={min_pass_rate:.2f}%)")
    if total == 0:
        print("[FAIL] No tests executed.")
        return 1
    if pass_rate < min_pass_rate:
        print(f"[FAIL] Pass rate {pass_rate:.2f}% is below threshold {min_pass_rate:.2f}%.")
        return 1
    print("[PASS] Release quality gate satisfied.")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Evaluate CI/CD test quality gate from Xray JSON telemetry.")
    parser.add_argument("report", type=Path, help="Path to reports/xray_results.json")
    parser.add_argument("--min-pass-rate", type=float, default=98.0, help="Minimum pass rate percentage")
    args = parser.parse_args()
    return evaluate_gate(args.report, args.min_pass_rate)


if __name__ == "__main__":
    sys.exit(main())
