"""Command-line interface for NetDiag Lite."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from . import __version__
from .checks import check_tcp, resolve_dns


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="netdiag",
        description="Run basic DNS and TCP connectivity checks for a host.",
    )
    parser.add_argument("--host", default="example.com", help="Hostname or IP address.")
    parser.add_argument("--port", type=int, default=443, help="TCP port (default: 443).")
    parser.add_argument("--timeout", type=float, default=3.0, help="Connection timeout in seconds.")
    parser.add_argument("--json-report", type=Path, help="Optional path for a local JSON report.")
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    return parser


def run_diagnostics(host: str, port: int, timeout: float):
    return [resolve_dns(host), check_tcp(host, port, timeout)]


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    if not 1 <= args.port <= 65535:
        print("Error: --port must be between 1 and 65535.")
        return 2
    if args.timeout <= 0:
        print("Error: --timeout must be greater than zero.")
        return 2

    results = run_diagnostics(args.host, args.port, args.timeout)
    print("NetDiag Lite")
    print(f"Target: {args.host}\n")
    for result in results:
        status = "PASS" if result.success else "FAIL"
        timing = f" ({result.duration_ms:.2f} ms)" if result.duration_ms is not None else ""
        print(f"[{status}] {result.name}: {result.message}{timing}")

    passed = sum(result.success for result in results)
    failed = len(results) - passed
    print(f"\nSummary: {passed} passed, {failed} failed")

    if args.json_report:
        report = {
            "tool": "NetDiag Lite",
            "version": __version__,
            "host": args.host,
            "port": args.port,
            "results": [result.to_dict() for result in results],
            "summary": {"passed": passed, "failed": failed},
        }
        args.json_report.parent.mkdir(parents=True, exist_ok=True)
        args.json_report.write_text(json.dumps(report, indent=2), encoding="utf-8")
        print(f"JSON report saved to: {args.json_report}")
    return 0 if failed == 0 else 1
