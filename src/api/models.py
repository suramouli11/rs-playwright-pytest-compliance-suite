from dataclasses import dataclass, field
from typing import Dict, List, Optional


@dataclass
class ComplianceRun:
    run_id: str
    suite: str
    status: str  # PASSED | FAILED | MARGIN | RUNNING
    total_tests: int
    passed: int
    failed: int
    duration_sec: float
    environment: str = "linux-x64"
    xray_keys: List[str] = field(default_factory=list)
    metadata: Dict[str, str] = field(default_factory=dict)

    @property
    def pass_rate(self) -> float:
        if self.total_tests <= 0:
            return 0.0
        return round((self.passed / self.total_tests) * 100.0, 2)


@dataclass
class ApiResponse:
    status_code: int
    body: dict
    elapsed_ms: float
    correlation_id: str
    error: Optional[str] = None
