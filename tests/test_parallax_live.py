"""Real loopback clients, competing writes and durable restart. No live provider needed."""
import json
import threading
from concurrent.futures import ThreadPoolExecutor
from contextlib import contextmanager
from http.client import HTTPConnection

import pytest

from playground.parallax.live.__main__ import server
from playground.parallax.live.ledger import provision


@contextmanager
def running(db):
    with server(db) as coordinator:
        thread = threading.Thread(target=coordinator.serve_forever, args=(.02,), daemon=True)
        thread.start()
        try:
            yield coordinator.server_port
        finally:
            coordinator.shutdown()
            thread.join()


def request(port, token, body=None, tag=None, expected=200):
    client = HTTPConnection("127.0.0.1", port, timeout=10)
    headers = {"Authorization": "Bearer " + token, "Content-Type": "application/json"}
    if tag:
        headers["If-None-Match"] = tag
    try:
        if body is None:
            client.request("GET", "/v1/state", headers=headers)
        else:
            client.request("POST", "/v1/events", json.dumps(body), headers)
        res = client.getresponse()
        data = res.read()
        assert res.status == expected, data
        return json.loads(data) if data else None, res.getheader("ETag")
    finally:
        client.close()


@pytest.fixture()
def room(tmp_path):
    db = tmp_path / "room.sqlite3"
    keys = [provision(db, name, kind) for name, kind in
            [("reviewer", "human"), ("a", "ai"), ("b", "human")]]
    with running(db) as port:
        yield port, keys


def event(action, seen, text="fixture", key="trial", **fields):
    return dict(request=key, event=dict(type=action, seen=seen, text=text, **fields))


def test_concurrent_retry_and_restart(tmp_path):
    path = tmp_path / "team.sqlite3"
    a, b = provision(path, "editor", "human"), provision(path, "critic", "ai")
    with running(path) as port:
        _, tag = request(port, b)
        request(port, b, tag=tag, expected=304)
        request(port, a, event("challenge", 0, role="Audit"))
        msg = event("dissent", 1, target=1, revisit="a replication")
        with ThreadPoolExecutor(max_workers=6) as pool:
            results = list(pool.map(lambda _: request(port, b, msg)[0], range(10)))
        assert sum(not r["replay"] for r in results) == 1
        assert all(r["id"] == 2 for r in results)
        request(port, b, event("response", 2, target=1), expected=409)
        request(port, a, event("decision", 1, target=1, key="early"), expected=409)
        request(port, a, event("decision", 2, target=1, key="later"))
        request(port, b, event("dissent", 1, target=1, revisit="new trial", key="late"))
        before, new_tag = request(port, a)
        assert before["dissent"] == [2, 4] and before["events"][3]["seen"] == 1
        assert new_tag != tag and a not in str(before) and b not in str(before)
    with running(path) as port:
        assert request(port, a)[0] == before
        assert request(port, b, msg)[0]["replay"]
        replacement = provision(path, "critic", "ai", rotate=True)
        request(port, b, expected=403)
        assert request(port, replacement)[0]["events"] == before["events"]


def test_fresh_reads_revisions_and_no_lost_writes(room):
    port, (h, a, b) = room
    request(port, h, event("challenge", 0, role="Analyze"))
    with ThreadPoolExecutor(max_workers=2) as pool:
        bodies = [event("evidence", 1, target=1, source="record A") for _ in (a, b)]
        ids = list(pool.map(lambda key, msg: request(port, key, msg)[0]["id"], (a, b), bodies))
    assert set(ids) == {2, 3}
    rev = event("revision", 3, target=ids[0], source="record B", key="update")
    request(port, b, rev, expected=400)
    request(port, a, rev)
    request(port, a, dict(rev, request="fork"), expected=409)
    state, _ = request(port, b)
    assert state["evidence"] == [ids[1], 4]
    assert state["events"][ids[0]-1]["source"] == "record A"


def test_review_is_matched_and_correctable(room):
    port, (h, a, b) = room
    request(port, h, event("challenge", 0, role="Acquire"))
    for token in (a, b):
        request(port, token, event("evidence", 1, target=1, source="A"))
    scores = [{"ref": 2, "pass": True}, {"ref": 3, "pass": False}]
    assessment = event("probe", 3, key="grade", target=1, outcomes=scores)
    request(port, a, assessment, expected=403)
    request(port, b, assessment, expected=400)
    request(port, h, event("probe", 3, key="repeat", target=1, outcomes=scores[:1]*2), expected=400)
    assert request(port, h)[0]["profiles"] == []
    request(port, h, assessment)
    profiles = request(port, a)[0]["profiles"]
    assert profiles[0]["mean"] == pytest.approx(2/3)
    assert profiles[1]["sd"] > 0
    request(port, h, event("probe", 4, key="fix", target=1, outcomes=[scores[0], {"ref": 3, "pass": True}]))
    state, _ = request(port, b)
    assert all(p["n"] == 1 and p["passed"] == 1 and p["probes"] == [5] for p in state["profiles"])
    assert not state["events"][3]["outcomes"][1]["pass"]
    request(port, h, event("challenge", 5, key="another", role="Audit"))
    request(port, h, event("probe", 6, key="wrong", target=6, outcomes=scores), expected=400)


def test_reject_bad_inputs(room):
    port, (h, a, b) = room
    request(port, "unknown", expected=403)
    request(port, h, event("challenge", 0, role="Audit"))
    request(port, a, event("decision", 1, target=1), expected=403)
    for msg in (event("response", 1, target=True), event("dissent", 1, target=1, revisit=" "),
                event("evidence", 1, target=1, source="a", author="reviewer"),
                event("dissent", 0, target=1, revisit="new data"), event("response", 2, target=1),
                event("response", 1, target=1, text="x"*2100)):
        request(port, b, msg, expected=400)
    assert request(port, h)[0]["version"] == 1


def test_retry_usage_unknown_is_distinct_from_empty_measurement():
    from playground.parallax.live.check_retry import assess

    retry = {"op": "retry", "usage": {"search": 1}}
    known = assess([{"op": "apply", "usage": {}}, retry])
    missing = assess([{"op": "apply"}, retry])
    assert known["reported"] == missing["reported"] == {"search": 1}
    assert known["unreported"] == 0 and missing["unreported"] == 1
    assert missing["interpretation"] == "lower bound" and missing["attempts"] == 2
    assert assess([retry, retry])["reported"]["search"] == 2
