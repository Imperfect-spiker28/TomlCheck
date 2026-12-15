"""CLI entrypoint for TomlCheck."""

from __future__ import annotations

import argparse
from dataclasses import asdict
import json
from pathlib import Path

from .checker import check_toml


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="tomlcheck",
        description="Validate TOML syntax and PEP 621 pyproject.toml metadata.",
    )
    sub = parser.add_subparsers(dest="command", required=True)
    check_p = sub.add_parser("check", help="Validate a TOML or pyproject.toml file.")
    check_p.add_argument("path", nargs="?", default="pyproject.toml", help="Path to TOML file.")
    check_p.add_argument("--strict", action="store_true", help="Fail on warnings.")
    check_p.add_argument("--format", choices=("text", "json"), default="text", help="Output format.")
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    report = check_toml(Path(args.path).resolve())
    has_warnings = any(f.severity == "warning" for f in report.findings)
    passed = report.passed and (not args.strict or not has_warnings)

    if args.format == "json":
        payload = {
            "path": report.path,
            "tables_count": report.tables_count,
            "findings": [asdict(f) for f in report.findings],
            "passed": passed,
        }
        print(json.dumps(payload, indent=2))
    else:
        print(f"TOML: {report.path} ({report.tables_count} top-level keys)")
        for f in report.findings:
            print(f"[{f.severity.upper()}] {f.rule_id} ({f.key}): {f.message}")
        print(f"Result: {'PASS' if passed else 'FAIL'}")

    return 0 if passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
