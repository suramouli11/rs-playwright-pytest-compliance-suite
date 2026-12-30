import uuid
import time
from typing import Any, Dict, Optional

try:
    import requests
    from requests.adapters import HTTPAdapter
    from urllib3.util.retry import Retry
except ImportError:  # pragma: no cover
    requests = None


class ComplianceAPIClient:
    """Retry-aware REST API client for compliance runs and artifact retrieval."""

    def __init__(
        self,
        base_url: str,
        timeout_sec: int = 10,
        retries: int = 3,
        token: Optional[str] = None,
    ) -> None:
        self.base_url = base_url.rstrip("/")
        self.timeout_sec = timeout_sec
        self.headers: Dict[str, str] = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }
        if token:
            self.headers["Authorization"] = f"Bearer {token}"

        self.session = None
        if requests is not None:
            self.session = requests.Session()
            retry_cfg = Retry(
                total=retries,
                backoff_factor=0.3,
                status_forcelist=(429, 500, 502, 503, 504),
                allowed_methods=frozenset(["GET", "POST", "PUT", "DELETE"]),
            )
            adapter = HTTPAdapter(max_retries=retry_cfg)
            self.session.mount("http://", adapter)
            self.session.mount("https://", adapter)

    def _build_headers(self, correlation_id: Optional[str] = None) -> Dict[str, str]:
        req_headers = dict(self.headers)
        req_headers["X-Correlation-ID"] = correlation_id or str(uuid.uuid4())
        return req_headers

    def request(
        self,
        method: str,
        path: str,
        json_body: Optional[Dict[str, Any]] = None,
        params: Optional[Dict[str, Any]] = None,
        correlation_id: Optional[str] = None,
    ) -> Dict[str, Any]:
        if self.session is None:
            raise RuntimeError("requests package is required for HTTP calls")
        url = f"{self.base_url}/{path.lstrip('/')}"
        cid = correlation_id or str(uuid.uuid4())
        t0 = time.perf_counter()
        resp = self.session.request(
            method=method.upper(),
            url=url,
            json=json_body,
            params=params,
            headers=self._build_headers(cid),
            timeout=self.timeout_sec,
        )
        elapsed_ms = round((time.perf_counter() - t0) * 1000.0, 2)
        payload = resp.json() if resp.headers.get("Content-Type", "").startswith("application/json") else {"raw": resp.text}
        return {
            "status_code": resp.status_code,
            "body": payload,
            "elapsed_ms": elapsed_ms,
            "correlation_id": cid,
        }

    def list_runs(self, suite: Optional[str] = None) -> Dict[str, Any]:
        params = {"suite": suite} if suite else None
        return self.request("GET", "/api/v1/runs", params=params)

    def trigger_run(self, suite: str, environment: str = "linux-x64", tags: Optional[list] = None) -> Dict[str, Any]:
        return self.request(
            "POST",
            "/api/v1/runs",
            json_body={"suite": suite, "environment": environment, "tags": tags or []},
        )

    def get_run(self, run_id: str) -> Dict[str, Any]:
        return self.request("GET", f"/api/v1/runs/{run_id}")

    def health(self) -> Dict[str, Any]:
        return self.request("GET", "/api/v1/health")
