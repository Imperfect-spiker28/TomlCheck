"""Core TOML syntax, PEP 621 metadata, and build-system validator."""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
import tomllib


@dataclass(frozen=True)
class Finding:
    rule_id: str
    severity: str
    key: str
    message: str


@dataclass
class Report:
    path: str
    tables_count: int
    findings: list[Finding] = field(default_factory=list)

    @property
    def passed(self) -> bool:
        return not any(f.severity == "error" for f in self.findings)


def check_toml(path: Path) -> Report:
    if not path.is_file():
        return Report(
            path=str(path),
            tables_count=0,
            findings=[Finding("TC000", "error", "-", f"TOML file not found: {path}")],
        )

    try:
        data = tomllib.loads(path.read_text(encoding="utf-8"))
    except tomllib.TOMLDecodeError as exc:
        return Report(
            path=str(path),
            tables_count=0,
            findings=[Finding("TC001", "error", "-", f"Invalid TOML syntax: {exc}")],
        )

    findings: list[Finding] = []
    if path.name == "pyproject.toml":
        bs = data.get("build-system")
        if not isinstance(bs, dict) or not bs.get("requires") or not bs.get("build-backend"):
            findings.append(
                Finding("TC002", "warning", "build-system", "Missing build-system.requires or build-backend.")
            )

        proj = data.get("project")
        if not isinstance(proj, dict):
            findings.append(Finding("TC002", "error", "project", "Missing [project] PEP 621 metadata table."))
        else:
            if not proj.get("name"):
                findings.append(Finding("TC002", "error", "project.name", "Missing project.name."))
            if not proj.get("version") and "version" not in proj.get("dynamic", []):
                findings.append(
                    Finding("TC002", "error", "project.version", "Missing project.version (and not in dynamic).")
                )
            if not proj.get("requires-python"):
                findings.append(
                    Finding("TC002", "warning", "project.requires-python", "Missing project.requires-python.")
                )
            if not proj.get("license"):
                findings.append(Finding("TC003", "warning", "project.license", "Missing project.license."))
            readme = proj.get("readme")
            if isinstance(readme, str) and not (path.parent / readme).is_file():
                findings.append(
                    Finding("TC003", "error", "project.readme", f"Declared readme file '{readme}' does not exist.")
                )

    return Report(path=str(path), tables_count=len(data), findings=findings)
