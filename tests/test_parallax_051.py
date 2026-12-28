from contextlib import nullcontext
import hashlib
import json
import random
import shutil

import pytest
import yaml

from calibration.hermes_desk.p051 import protocol as p, score, collect


def fixture(fn=p.solve):
    return [(c,fn(c),44) for c in p.panel()]


def test_frozen_panel():
    root = score.HERE.parents[2]
    pre = yaml.safe_load((root/"prereg/PRE-5751.yaml").read_text())
    assert pre["evaluation_data_sha256"] == hashlib.sha256((score.HERE/"protocol.py").read_bytes()).hexdigest()
    cases = list(p.panel())
    assert cases == list(p.panel()) and len(set(cases)) == len(cases) == 528
    assert len({json.dumps(p.messages(c)) for c in cases}) == 528
    assert [p.MODELS.count(k) for k in ("qwen","qwen3","smol")] == [2,2,2]
    for c in cases:
        if c.skill >= 5:
            continue
        assert p.solve(c) == p.solve(c._replace(skill=0 if c.skill < 3 else 3))
        assert (p.solve(c) == p.solve(c._replace(side=1-c.side))) == (c.left == c.right)
        swap = c._replace(left=c.right,right=c.left,side=1-c.side)
        assert p.solve(c) == p.solve(swap)
        for j in (0,1):
            edit = c._replace(left=c.left ^ (j == 0),right=c.right ^ (j == 1))
            assert (p.solve(edit) != p.solve(c)) == (c.side == j)


def test_oracle():
    d,words = score.pool(fixture())
    assert len(words) == 6 and all(len(w)==88 for w in words)
    assert len(score.vector(d)) == 155
    assert d["profiles"]["11111"] == 24 and d["copy"]["joint"]["11"] == 12
    for s in d["skills"].values():
        assert s["exact"] == 6 and s["forms"] == s["positions"] == [12,12]
        assert s["cue_switch"] == s["cue_solved"] == 24
        assert score.metrics(s["tables"]) == [96,48,0,48]


def test_constant_and_position_strategies():
    for fn in (lambda c:"0",lambda c:"1"):
        d,_ = score.pool(fixture(fn))
        assert d["profiles"]["00000"] == 24
        for s in d["skills"].values():
            assert score.metrics(s["tables"]) == [48,0,0,0]
    d,_ = score.pool(fixture(lambda c:str(c.left)))
    for s in d["skills"].values():
        assert s["cue_switch"] == s["cue_solved"] == s["exact"] == 0
    assert d["skills"]["binding"]["positions"] == [12,0]
    assert d["skills"]["composition"]["positions"] == [0,0]


def test_all_functions():
    # Undo the complement twice. Every function must round-trip for either side.
    for key in score.CODES:
        def emit(c):
            a,b = (c.right,c.left) if c.side else (c.left,c.right)
            return str(int(key[2*a+b]) ^ (c.skill in (3,4)))
        d,_ = score.pool(fixture(emit))
        for s in d["skills"].values():
            assert s["tables"][key] == 24
            h,t,u,w = score.metrics(s["tables"])
            assert h+t == 48+2*w
            assert (t == 48 and u == 0) == (key in ("0011","1100"))
            assert (w == 48) == (key == "0011")


def test_ignored_second_step():
    d,_ = score.pool(fixture(lambda c:p.solve(c._replace(skill=2)) if c.skill==4 else p.solve(c)))
    assert d["profiles"]["11110"] == 24
    assert score.metrics(d["skills"]["composition"]["tables"]) == [0,48,0,0]


def test_direction_and_ties():
    for a,b,verdict in [(2,1,"supports"),(1,2,"refutes"),(0,0,"inconclusive"),(6,6,"inconclusive")]:
        h = dict.fromkeys(score.MASKS,0)
        h.update({"10000":a, "00100":b, "11111":24-a-b})
        assert score.decision(h) == (a,b,verdict)
    for patch in ({"00000":True},{"00000":1},{"00000":-1},{"bad":0}):
        with pytest.raises(ValueError):
            score.decision({**h,**patch})


def test_invalid():
    rows = fixture()
    c,a,n = rows[0]
    for bad in (rows[1:],rows[::-1],rows+rows[:1],rows[:1]+rows[:-1],
                [(c,a,True)]+rows[1:],[(c,"01",n)]+rows[1:]):
        with pytest.raises(ValueError):
            score.pool(bad)


@pytest.mark.skipif(not shutil.which("lean"),reason="separate Lean job")
@pytest.mark.parametrize("seed",[None,5751])
def test_private_lean(seed):
    rng = random.Random(seed)
    rows = fixture() if seed is None else fixture(
        lambda c:p.solve(c) if rng.random()<0.55 else str(rng.randrange(2)))
    assert score.release(rows) == score.pool(rows)[0]


@pytest.mark.parametrize("fail",[True,False])
def test_transport(tmp_path,monkeypatch,fail):
    monkeypatch.setattr(collect,"inference",lambda *args:nullcontext("local"))
    cases = iter(p.panel())
    def send(url,model,messages,grammar):
        c = next(cases)
        assert p.MODELS[c.seat]==model and p.messages(c)==messages and grammar==p.GRAMMAR
        return dict(model=model,choices=[dict(message=dict(content="private" if fail else p.solve(c)),
                    finish_reason="stop")],usage=dict(prompt_tokens=43,completion_tokens=1))
    monkeypatch.setattr(collect,"request",send)
    monkeypatch.setattr(score,"release",lambda rows:score.pool(rows)[0])
    if fail:
        with pytest.raises(ValueError):
            collect.collect(None,None,tmp_path)
        assert json.loads((tmp_path/"failure.json").read_text())==dict(stage="format",category="ValueError",completed=0)
        assert not (tmp_path/"aggregate.json").exists()
    else:
        collect.collect(None,None,tmp_path)
        assert json.loads((tmp_path/"aggregate.json").read_text())==score.pool(fixture())[0]
        assert next(cases,None) is None
