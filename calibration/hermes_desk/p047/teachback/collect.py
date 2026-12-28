"""Isolated CPU inference and private rescoring of the synthetic listening test."""
from contextlib import ExitStack
from importlib.metadata import version
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile

from . import panel as p
from ...collect import inference

HERE = Path(__file__).parent


def audit(cards, records):
    data, encoded = p.margins(cards, records)
    counts = [v for cell in data["arms"].values() for v in cell.values()]
    counts += [data["gain"], data["loss"]]
    source = (HERE.parent / "Memory.lean").read_text() + (HERE / "Teach.lean").read_text()
    source += f'\nexample : Teach.audit "{" ".join(encoded)}" = {counts} := by native_decide\n'
    with tempfile.TemporaryDirectory() as tmp:
        f = Path(tmp)/"Audit.lean"
        f.write_text(source)
        subprocess.run(["lean", "-j1", "-DwarningAsError=true", str(f)], check=True,
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=180)
    return data


def collect(server, weights, dest):
    from agent.auxiliary_client import call_llm
    with ExitStack() as stack:
        active = url = None
        tokens = calls = capped = 0

        def ask(model, messages, grammar):
            nonlocal active, url, tokens, calls, capped
            if active != model:
                stack.close()
                url = stack.enter_context(inference(server, weights, model, 19547))
                active = model
            extra = {"seed": 73}
            if grammar:
                extra["grammar"] = grammar
            result = call_llm(provider="custom", model=model, base_url=url, api_key="local",
                              messages=messages, temperature=0, max_tokens=16 if grammar else 192,
                              timeout=120, extra_body=extra)
            choice, = result.choices
            allowed = ("stop",) if grammar else ("stop", "length")
            if result.model != model or choice.finish_reason not in allowed:
                raise ValueError("unexpected completion")
            used = result.usage.prompt_tokens + result.usage.completion_tokens
            if type(used) is not int or not 0 < used <= 2048:
                raise ValueError("usage")
            calls += 1
            tokens += used
            capped += int(choice.finish_reason == "length")
            return choice.message.content or ""

        cards, rows = p.run(ask)
    if calls != p.CALLS:
        raise ValueError("call count")
    report = audit(cards, rows)
    report.update(calls=calls, tokens=tokens, capped=capped)
    # Only cleaned teaching material for private human reading. No listener answers.
    packet = [[cards[i][k] for k in (1, 2)] for i in range(6)]
    (dest/"cards.json").write_text(json.dumps(packet))
    (dest/"aggregate.json").write_text(json.dumps(report))


if __name__ == "__main__":
    if version("hermes-agent") != "0.19.0":
        raise ValueError("wrong version")
    with tempfile.TemporaryDirectory() as home:
        os.environ["HERMES_HOME"] = home
        collect(*map(Path, sys.argv[1:]))
