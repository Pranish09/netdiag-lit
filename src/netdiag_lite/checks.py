"""Safe, basic network checks using only the Python standard library."""
from __future__ import annotations

import socket
import time
from dataclasses import asdict, dataclass
from typing import Optional


@dataclass
class CheckResult:
    name: str
    target: str
    success: bool
    message: str
    duration_ms: Optional[float] = None

    def to_dict(self) -> dict:
        return asdict(self)


def resolve_dns(host: str) -> CheckResult:
    start = time.perf_counter()
    try:
        addresses = sorted({item[4][0] for item in socket.getaddrinfo(host, None)})
        return CheckResult("DNS resolution", host, True, ", ".join(addresses),
                           round((time.perf_counter() - start) * 1000, 2))
    except (socket.gaierror, OSError) as exc:
        return CheckResult("DNS resolution", host, False, str(exc),
                           round((time.perf_counter() - start) * 1000, 2))


def check_tcp(host: str, port: int, timeout: float = 3.0) -> CheckResult:
    start = time.perf_counter()
    try:
        with socket.create_connection((host, port), timeout=timeout):
            pass
        return CheckResult("TCP connection", f"{host}:{port}", True, "Connection established",
                           round((time.perf_counter() - start) * 1000, 2))
    except (socket.timeout, TimeoutError, OSError) as exc:
        return CheckResult("TCP connection", f"{host}:{port}", False, str(exc),
                           round((time.perf_counter() - start) * 1000, 2))
