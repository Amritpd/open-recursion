"""Optional replay with Chamudu's updater. See README for dependencies and scope."""
from a2a_skill_outcome.record import OutcomeStatus, dump_record
from test_end_to_end import stored, updater
from test_retry import SKILL

from .retry_restart import Checkpoint, histories
from .retry_scope import COMPLETED, Outcome


def apply(instance, op, outcome):
    getattr(instance, op)(SKILL, OutcomeStatus[outcome.status], usage={"search": outcome.searches})


def resume(data):
    """Rebuild a fresh updater from two local entries, without modifying the SDK."""
    checkpoint = Checkpoint.restore(data)
    instance = updater()
    if checkpoint.earlier is not None:
        apply(instance, "record", checkpoint.earlier)
    apply(instance, "record", checkpoint.latest)
    return instance


def compare_restarts():
    runs = changed = masked = 0
    for first, tail, cuts in histories():
        live = updater()
        apply(live, "record", first)
        checkpoint = Checkpoint(None, first)
        split, combined = resume(checkpoint.dump()), updater()
        apply(combined, "record", first)
        diverged = False
        for (op, outcome), restart in zip(tail, cuts):
            if restart:
                split = resume(checkpoint.dump())
                combined = updater(task=stored(dump_record(combined.outcomes)))
            for instance in (live, split, combined):
                apply(instance, op, outcome)
            checkpoint = checkpoint.advance(op, outcome)
            expected = checkpoint.total()
            actual, = live.outcomes
            if (split.outcomes != live.outcomes or actual.status.name != expected.status
                    or actual.usage != {"search": expected.searches}
                    or combined.outcomes[0].usage != actual.usage):
                raise AssertionError((first, tail, cuts, actual, split.outcomes, combined.outcomes))
            diverged |= combined.outcomes != live.outcomes
        runs += 1
        changed += diverged
        masked += diverged and combined.outcomes == live.outcomes
    print(f"{runs} schedules matched with split restore. Aggregate-only differences: "
          f"{changed}, including {masked} hidden by the final step.")
    return runs, changed, masked


def unchanged_record():
    failed = Outcome("FAILED", 0)
    live = updater()
    apply(live, "record", COMPLETED)
    apply(live, "record", failed)
    stale = Checkpoint(COMPLETED, failed)
    before = dump_record(live.outcomes)
    apply(live, "record", failed)
    fresh = stale.advance("record", failed)
    if before != dump_record(live.outcomes):
        raise AssertionError("Public outcome changed")
    replay = [live, resume(fresh.dump()), resume(stale.dump())]
    for instance in replay:
        apply(instance, "retry", COMPLETED)
    statuses = [instance.outcomes[0].status.name for instance in replay]
    if statuses != ["PARTIAL", "PARTIAL", "COMPLETED"] or any(
        instance.outcomes[0].usage != {"search": 2} for instance in replay
    ):
        raise AssertionError([instance.outcomes for instance in replay])
    print("Equal dumps before retry. Live and fresh: PARTIAL, 2. Stale: COMPLETED, 2.")


if __name__ == "__main__":
    unchanged_record()
    compare_restarts()
