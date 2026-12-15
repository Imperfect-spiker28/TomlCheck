from pathlib import Path

from tomlcheck.checker import check_toml


def test_valid_pyproject_passes(tmp_path: Path) -> None:
    (tmp_path / "README.md").write_text("# Demo\n", encoding="utf-8")
    pp = tmp_path / "pyproject.toml"
    pp.write_text(
        '[build-system]\nrequires = ["setuptools"]\nbuild-backend = "setuptools.build_meta"\n\n'
        '[project]\nname = "demo"\nversion = "0.1.0"\nrequires-python = ">=3.11"\n'
        'license = {text = "MIT"}\nreadme = "README.md"\n',
        encoding="utf-8",
    )

    report = check_toml(pp)
    assert report.passed
    assert report.findings == []


def test_invalid_toml_and_missing_readme_fail(tmp_path: Path) -> None:
    bad = tmp_path / "bad.toml"
    bad.write_text("[project\nname = 'broken'\n", encoding="utf-8")
    r_bad = check_toml(bad)
    assert not r_bad.passed
    assert any(f.rule_id == "TC001" for f in r_bad.findings)

    pp = tmp_path / "pyproject.toml"
    pp.write_text('[project]\nname = "demo"\nversion = "0.1.0"\nreadme = "MISSING.md"\n', encoding="utf-8")
    r_pp = check_toml(pp)
    assert not r_pp.passed
    assert any(f.rule_id == "TC003" for f in r_pp.findings)
