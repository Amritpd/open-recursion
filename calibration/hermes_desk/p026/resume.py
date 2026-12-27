"""Continue a verified log at a model boundary without repeating a request."""
import argparse
from hashlib import sha256
from importlib.metadata import version
import json
import os
from pathlib import Path
import tempfile

from . import collect, protocol as p

PREFIX = "1b042f1923b938ae53fe5addc90c298d52c9f4b5432e1aaea6fc8ef995c091a3"


def resume(server, weights, prefix, output):
    if sha256(prefix).hexdigest() != PREFIX:
        raise ValueError("Unexpected partial log")
    rows = iter(map(json.loads, prefix.splitlines()))
    original = p.run

    def continued(ask):
        def dispatch(meta, messages, grammar):
            if meta["model"] != "qwen":
                return ask(meta, messages, grammar)
            row = next(rows)
            if any(row[k] != v for k, v in meta.items()):
                raise ValueError("Partial log mismatch")
            return row["answer"]
        return original(dispatch)

    from unittest.mock import patch
    with output.open("x") as stream, patch.object(p, "run", continued):
        stream.write(prefix.decode())
        stream.flush()
        records = collect.collect(server, weights, stream)
    books, usage = p.replay(output)
    if books != records:
        raise ValueError("Replay mismatch")
    return usage


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for key in ("server", "weights", "prefix", "output"):
        parser.add_argument(key, type=Path)
    args = parser.parse_args()
    if version("hermes-agent") != "0.19.0":
        raise ValueError("Use hermes-agent[mcp]==0.19.0")
    with tempfile.TemporaryDirectory() as tmp:
        os.environ["HERMES_HOME"] = str(Path(tmp) / "hermes")
        print(json.dumps(resume(args.server, args.weights, args.prefix.read_bytes(), args.output)))
