import json
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
import pytest

_APP_DIR = Path(__file__).resolve().parent.parent / "app"

_RUNS = {
    "run-001": {
        "run_id": "run-001",
        "suite": "ethernet-100g",
        "status": "PASSED",
        "total_tests": 420,
        "passed": 416,
        "failed": 4,
        "pass_rate": 99.05,
        "xray_keys": ["RS-101", "RS-102"],
    }
}


class _MockComplianceHandler(BaseHTTPRequestHandler):
    def _send_json(self, code: int, body: dict):
        raw = json.dumps(body).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(raw)))
        self.end_headers()
        self.wfile.write(raw)

    def _send_html(self, code: int, html: str):
        raw = html.encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(raw)))
        self.end_headers()
        self.wfile.write(raw)

    def do_GET(self):
        if self.path == "/dashboard":
            self._send_html(200, (_APP_DIR / "dashboard.html").read_text(encoding="utf-8"))
        elif self.path.startswith("/runs/"):
            self._send_html(200, (_APP_DIR / "report.html").read_text(encoding="utf-8"))
        elif self.path == "/api/v1/health":
            self._send_json(200, {"status": "ok", "service": "compliance-api"})
        elif self.path.startswith("/api/v1/runs/"):
            rid = self.path.split("/")[-1]
            if rid in _RUNS:
                self._send_json(200, _RUNS[rid])
            else:
                self._send_json(404, {"error": "run not found"})
        elif self.path.startswith("/api/v1/runs"):
            self._send_json(200, {"runs": list(_RUNS.values())})
        else:
            self._send_json(404, {"error": "not found"})

    def do_POST(self):
        if self.path == "/api/v1/runs":
            length = int(self.headers.get("Content-Length", 0))
            payload = json.loads(self.rfile.read(length).decode("utf-8") or "{}")
            rid = f"run-{len(_RUNS) + 1:03d}"
            record = {
                "run_id": rid,
                "suite": payload.get("suite", "default"),
                "status": "RUNNING",
                "environment": payload.get("environment", "linux-x64"),
                "tags": payload.get("tags", []),
            }
            _RUNS[rid] = record
            self._send_json(201, record)
        else:
            self._send_json(404, {"error": "not found"})

    def log_message(self, format, *args):
        return


@pytest.fixture(scope="session")
def mock_api_url():
    server = HTTPServer(("127.0.0.1", 0), _MockComplianceHandler)
    port = server.server_address[1]
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    yield f"127.0.0.1:{port}"
    server.shutdown()
        "run_id": "run-001",
        "suite": "ethernet-100g",
        "status": "PASSED",
        "total_tests": 420,
        "passed": 416,
        "failed": 4,
        "pass_rate": 99.05,
        "xray_keys": ["RS-101", "RS-102"],
    }
}


class _MockComplianceHandler(BaseHTTPRequestHandler):
    def _send_json(self, code: int, body: dict):
        raw = json.dumps(body).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(raw)))
        self.end_headers()
        self.wfile.write(raw)

    def do_GET(self):
        if self.path == "/api/v1/health":
            self._send_json(200, {"status": "ok", "service": "compliance-api"})
        elif self.path.startswith("/api/v1/runs/"):
            rid = self.path.split("/")[-1]
            if rid in _RUNS:
                self._send_json(200, _RUNS[rid])
            else:
                self._send_json(404, {"error": "run not found"})
        elif self.path.startswith("/api/v1/runs"):
            self._send_json(200, {"runs": list(_RUNS.values())})
        else:
            self._send_json(404, {"error": "not found"})

    def do_POST(self):
        if self.path == "/api/v1/runs":
            length = int(self.headers.get("Content-Length", 0))
            payload = json.loads(self.rfile.read(length).decode("utf-8") or "{}")
            rid = f"run-{len(_RUNS) + 1:03d}"
            record = {
                "run_id": rid,
                "suite": payload.get("suite", "default"),
                "status": "RUNNING",
                "environment": payload.get("environment", "linux-x64"),
                "tags": payload.get("tags", []),
            }
            _RUNS[rid] = record
            self._send_json(201, record)
        else:
            self._send_json(404, {"error": "not found"})

    def log_message(self, format, *args):
        return


@pytest.fixture(scope="session")
def mock_api_url():
    server = HTTPServer(("127.0.0.1", 0), _MockComplianceHandler)
    port = server.server_address[1]
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    yield f"127.0.0.1:{port}"
    server.shutdown()
