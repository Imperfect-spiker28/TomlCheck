"""Zero-dependency TOML syntax and PEP 621 pyproject.toml validator."""

from .checker import Finding, Report, check_toml

__all__ = ["Finding", "Report", "check_toml"]
__version__ = "0.1.0"
