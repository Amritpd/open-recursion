"""Optional local usage comparison for the experimental A2A #2670 retry fixtures."""
import argparse
import json
from pathlib import Path


def assess(steps):
    """An omitted report differs from an explicitly empty measurement in this fixture."""
    totals = {}
    unknown = 0
    for step in steps:
        report = step.get("usage")
        if report is None:
            unknown += 1
            continue
        for unit, count in report.items():
            if type(count) is not int or count < 0:
                raise ValueError("This example expects nonnegative integer counts.")
            totals[unit] = totals.get(unit, 0) + count
    return dict(reported=totals, attempts=len(steps), unreported=unknown,
                interpretation="lower bound" if unknown else "exact for reported steps")


def check(path):
    cases = json.loads(path.read_text(encoding="utf-8"))["cases"]
    if not cases:
        raise ValueError("No retry cases.")
    for case in cases:
        audit = assess(case["steps"])
        if audit["reported"] != case["result"]["usage"] or audit["unreported"]:
            raise ValueError(f"Inspect usage for {case['name']}")
    print(f"{len(cases)} usage totals matched. No task status or protocol conformance checked.")
    extra = assess([{"op": "apply"}, {"op": "retry", "usage": {"search": 1}}])
    print(json.dumps(extra))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("vectors", type=Path)
    check(parser.parse_args().vectors)
