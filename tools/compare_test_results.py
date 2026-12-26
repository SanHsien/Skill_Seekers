"""Compare two pytest JUnit reports and fail on tests that only the new one breaks.

    python tools/compare_test_results.py base.xml new.xml

Upstream does not test on Windows, so the full suite has known failures there. What matters
when adopting upstream changes is whether a test that passed before now fails.
"""

from __future__ import annotations

import sys
import xml.etree.ElementTree as ET
from pathlib import Path


def outcomes(path: Path) -> dict[str, str]:
    """Map each test to passed, skipped or failed. A test reported twice keeps its worst outcome."""
    rank = {"passed": 0, "skipped": 0, "failed": 1}
    result: dict[str, str] = {}
    for case in ET.parse(path).getroot().iter("testcase"):
        name = f"{case.get('classname', '')}::{case.get('name', '')}"
        if case.find("failure") is not None or case.find("error") is not None:
            outcome = "failed"
        elif case.find("skipped") is not None:
            outcome = "skipped"
        else:
            outcome = "passed"
        if rank[outcome] >= rank.get(result.get(name, "passed"), 0):
            result[name] = outcome
    if not result:
        raise ValueError(f"{path} contains no tests")
    return result


def main(argv: list[str]) -> int:
    base, new = (outcomes(Path(name)) for name in argv)
    failed = {name for name, outcome in new.items() if outcome == "failed"}
    known = {name for name, outcome in base.items() if outcome == "failed"}
    for label, report in (("base", base), ("new", new)):
        counts = [sum(value == kind for value in report.values()) for kind in ("passed", "failed", "skipped")]
        print(f"{label}: {counts[0]} passed, {counts[1]} failed, {counts[2]} skipped")
    print(f"fixed: {len(known - failed)}")
    for name in sorted(failed - known):
        print(f"NEW FAILURE{'' if name in base else ' (new test)'}: {name}")
    return 1 if failed - known else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
