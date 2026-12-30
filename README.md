# Compliance Test Automation Platform — Playwright (POM) · Pytest · REST API · Docker

Production-grade QA automation framework designed for web dashboards, REST APIs, and compliance test suites in regulated test-and-measurement environments (modeled after enterprise CI/CD workflows at Rohde & Schwarz).

> **Note:** Live instrument backends and web portals are replaced with a self-contained deterministic mock API & dashboard target so the entire suite executes reproducibly offline or in CI without proprietary hardware or data.

## Key Engineering Highlights
- **Page Object Model (POM):** Reusable `BasePage`, `DashboardPage`, and `ComplianceReportPage` classes with explicit wait contracts and trace-on-failure hooks.
- **Resilient REST API Client:** Retry-aware `requests.Session` wrapper (`HTTPAdapter` + exponential backoff), schema validation, and correlation-ID logging.
- **Custom Pytest Traceability Plugin:** `@pytest.mark.xray("RS-101")` marker mapping automated test results to Jira/Xray user stories, emitting JUnit XML and structured JSON telemetry.
- **Parallel Containerized Execution:** `docker-compose.yml` configured for sharded parallel execution (`pytest-xdist`) across Linux CI runners.
- **Automated Quality Gates:** `.gitlab-ci.yml`, `Jenkinsfile`, and `scripts/quality_gate.py` enforce `>=98%` pass rate and `<3%` flakiness thresholds before release promotion.
- **Observability:** Importable `monitoring/grafana_dashboard.json` tracking pass rate, flakiness, duration P95, and defect escapes per release.

## Quick Start
```bash
pip install -r requirements.txt
playwright install --with-deps chromium
pytest -n auto --junitxml=reports/junit.xml
python scripts/quality_gate.py reports/xray_results.json --min-pass-rate 98.0
```

## Docker Parallel Run
```bash
docker compose up --build --abort-on-container-exit
```

## Built By
**Suramouli Naga Sandeep** — SDET & Test Automation Engineer
LinkedIn: https://linkedin.com/in/suramouli-sandeep | GitHub: https://github.com/suramouli11
