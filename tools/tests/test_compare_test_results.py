from __future__ import annotations

import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))

import compare_test_results as compare


def report(path: Path, **tests: str) -> str:
    body = {"pass": "", "fail": "<failure/>", "error": "<error/>", "skip": "<skipped/>"}
    cases = "".join(f'<testcase classname="m" name="{name}">{body[kind]}</testcase>' for name, kind in tests.items())
    path.write_text(f"<testsuites><testsuite>{cases}</testsuite></testsuites>", encoding="utf-8")
    return str(path)


def test_known_failures_do_not_hide_a_new_one(tmp_path, capsys) -> None:
    base = report(tmp_path / "base.xml", old="fail", good="pass")
    assert compare.main([base, report(tmp_path / "same.xml", old="fail", good="pass")]) == 0
    assert compare.main([base, report(tmp_path / "new.xml", old="fail", good="error", added="fail")]) == 1
    output = capsys.readouterr().out
    assert "NEW FAILURE: m::good" in output
    assert "NEW FAILURE (new test): m::added" in output
    assert "m::old" not in output


def test_empty_report_is_an_error_not_a_pass(tmp_path) -> None:
    good = report(tmp_path / "base.xml", good="pass")
    with pytest.raises(ValueError):
        compare.main([good, report(tmp_path / "empty.xml")])


def test_full_suite_only_runs_on_verify_branches() -> None:
    text = (ROOT / ".github/workflows/full-suite-compare.yml").read_text(encoding="utf-8")
    assert 'branches: ["verify/**"]' in text
    assert "schedule:" not in text and "pull_request" not in text
    assert "github.repository == 'SanHsien/Skill_Seekers'" in text
