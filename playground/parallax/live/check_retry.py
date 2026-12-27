"""Check local usage controls and optionally the experimental A2A #2670 retry examples."""
import argparse
import json
from pathlib import Path

CONTROLS = Path(__file__).with_name("retry_history.json")


def assess(steps, *, history_available=False):
    """Assess usage for the final step's task. Unkeyed examples assume one task."""
    if type(history_available) is not bool:
        raise ValueError("Declare history availability as a boolean.")
    # A surviving retry cannot establish what preceded it, even if mislabeled.
    counted = history_available and bool(steps) and steps[0].get("op") == "apply"
    if any("idempotency_key" in step for step in steps):
        # The surviving record is observable even if its key is unusable.
        key = steps[-1].get("idempotency_key")
        prior = []
        if isinstance(key, str) and key.strip():
            prior = [step for step in steps[:-1] if step.get("idempotency_key") == key]
        # Dropping even one attempt invalidates the supplied history counts.
        counted = counted and len(prior) == len(steps) - 1
        steps = prior + [steps[-1]]
    totals = {}
    missing = 0
    crashed = False
    for step in steps:
        report = step.get("usage")
        if report is None:
            missing += 1
            crashed |= step.get("crashed") is True
            continue
        for unit, count in report.items():
            if type(count) is not int or count < 0:
                raise ValueError("This example expects nonnegative integer counts.")
            totals[unit] = totals.get(unit, 0) + count
    if not counted:
        history = "unavailable"
    elif missing:
        history = "crashed-attempt-recorded" if crashed else "missing-report-recorded"
    else:
        history = "complete"
    return dict(reported=totals, history=history, attempts=len(steps) if counted else None,
                unreported=missing if counted else None,
                interpretation="exact" if history == "complete" else "lower bound")


def check(path):
    """The upstream retry examples supply full step lists and expected usage sums."""
    cases = json.loads(path.read_text(encoding="utf-8"))["cases"]
    if not cases:
        raise ValueError("No retry cases.")
    for case in cases:
        audit = assess(case["steps"], history_available=case.get("history_available", True))
        if audit["reported"] != case["result"]["usage"] or audit["history"] != "complete":
            raise ValueError(f"Inspect usage for {case['name']}")
    print(f"{len(cases)} usage totals matched. No task status or protocol conformance checked.")


def check_controls():
    """Carry the history grade alongside the total in every printed row."""
    for case in json.loads(CONTROLS.read_text(encoding="utf-8"))["cases"]:
        row = assess(case["steps"], history_available=case["history_available"])
        if row != case["expected"]:
            raise ValueError(f"Unexpected grade for {case['name']}: {row}")
        qualifier = "exactly" if row["interpretation"] == "exact" else "at least"
        attempts = row["attempts"] if row["attempts"] is not None else "unknown"
        missing = row["unreported"] if row["unreported"] is not None else "unknown"
        print(f"{case['name']} | searches: {qualifier} {row['reported']['search']} | "
              f"history: {row['history']} | attempts: {attempts} | missing reports: {missing}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("vectors", type=Path, nargs="?", help="Optional upstream retry.json")
    args = parser.parse_args()
    if args.vectors is not None:
        check(args.vectors)
    check_controls()
