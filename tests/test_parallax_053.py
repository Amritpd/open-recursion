import shutil
import random
import json
import pytest
from calibration.hermes_desk.p053 import protocol as p, score, sources


def rows(f):
    return [(c, f(c), 1) for c in p.panel()]


def oracle(c):
    return int(p.ITEMS[c.item][2]) ^ c.reverse


def test_frozen():
    cases = list(p.panel())
    assert len(set(cases)) == len(cases) == p.CALLS == 312
    assert p.digest() == "edebac76a0c9a7f0dda5c82095ab055ce6d2f7d3fa8b6db112f08c36af014c0d"
    for c in cases:
        prompt = p.payload(c)["messages"][1]["content"]
        assert "pivot" not in prompt and "_onto" not in prompt
    assert len(set(x[0] for x in p.ITEMS[:12])) == 12
    assert all(sources.body(i) in sources.unit() for i in range(4))


@pytest.mark.parametrize("s,stop,n", [("Yes\n","stop",1), ("No","stop",0),
    ("Yes.","stop",2), (None,"stop",2), ("No","length",2)])
def test_format(s, stop, n):
    assert p.parse(s, stop) == n


def test_controls():
    good = score.pool(rows(oracle))[0]
    assert list(good["totals"].values()) == [6]*4
    for v in (0, 1, 2):
        d = score.pool(rows(lambda c: v))[0]
        assert sum(x["correct"] for x in d["groups"].values()) == (156 if v < 2 else 0)
        assert all(x["both"] == 0 for x in d["groups"].values())
    # Read style as route. Pass only comparisons that differ on both.
    def style(c):
        return oracle(c) ^ int(c.item < 8)
    d = score.pool(rows(style))[0]
    assert [d["groups"][k]["both"] for k in p.GROUPS[:3]] == [0,0,24]
    assert d["totals"]["all_comparisons"] == 0


def test_keep_roles_separate():
    d = score.pool(rows(lambda c: oracle(c) ^ int((c.seat == 0) == (c.item < 24))))[0]
    assert d["totals"]["all_proof_items"] == 5
    assert d["groups"]["supplied"]["perfect_roles"] == 1
    assert d["totals"]["qualified"] == 0


def test_reject_incomplete_or_corrupt():
    r = rows(oracle)
    for bad in (r[1:],r+r[:1],r[:1]+r[:-1],rows(lambda c: True),rows(lambda c: 3)):
        with pytest.raises(ValueError):
            score.pool(bad)


@pytest.mark.skipif(not shutil.which("lean"), reason="dedicated Lean workflow")
def test_private_audit():
    rng = random.Random(5753)
    for f in (oracle, lambda c: rng.randrange(3)):
        assert len(score.vector(score.release(rows(f)))) == 46
