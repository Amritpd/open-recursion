# PARALLAX-049B · Recognition vs Elicitation

[Plan](../../../prereg/PRE-7749.yaml) · [Hypothesis](../../../hypotheses/H-7749.yaml) · [Panel](protocol.py) · [Scorer](score.py) · [Lean](Elicit.lean)

Every judgment in [048](../p048/README.md) said possible. Does changing the
answer format recover a distinction between reachable and unreachable
goals? This follow-up runs alongside [049](../p049/README.md) on causal
grounding. It uses the same three frozen weights across six Hermes roles
and the direct CPU client from 050. The comparison is within this run.

## Why switch the edges?

Consider a one-step map with A going to C and B to D. Ask about each of
the four start and goal combinations separately. Then exchange C and D.
All four answers must flip. A rule that sees only the endpoints can get
four answers right while failing the entire switch.

Each role sees one such switch at each depth. Two and four steps use
selected 048 graphs. The one-step control keeps just the last step of
the two-step graph, starting at the two intermediate letters. Every
request has a fresh context. A case never reveals the other queries.

| Format | Possible | Impossible |
|---|---|---|
| Original | 0 or 1 | 2 or 3 |
| Reversed | 2 or 3 | 0 or 1 |
| Direct | Yes | No |

A format passes a depth only with **8/8** correct. Recovery requires a
role to miss the original two-step pass, then meet both the one-step
and two-step criteria in the same alternative format and map both
explicitly supplied labels correctly. The order here describes scoring.
The runner shuffles all route questions, then asks for traces, then
supplies the labels. Four steps probes transfer to longer routes.

For each start and version we also ask for every letter reached, without
giving a goal. In these deterministic graphs a verified trace to C rules
out D. A correct final letter alone may hide an illegal transition.
This is an external check of an answer. It cannot tell us whether the
agent itself drew the inference.

## Reproduction

Run from the repository root with Python 3.12 and Lean 4.19.0.

```sh
bash calibration/hermes_desk/p049b/check.sh
python -m pytest tests/test_parallax_049b.py -q
```

The runner requires 540 calls and recomputes 72 pooled counts in Lean
from anonymous temporary answers. The native recount checks scoring.
It cannot establish which model generated the answers. Only pooled
counts are released. Shared weights, the small fixed panel and related
one- and two-step examples limit generalization. A miss cannot rule out
recognition under a different prompt or decoding method.
