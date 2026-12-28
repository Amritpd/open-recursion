# PARALLAX-047 · Reciprocal Epistemic Development

[Hypothesis](../../../hypotheses/H-4747.yaml) · [Preregistration](../../../prereg/PRE-4747.yaml) · [Panel](protocol.py) · [Scorer](score.py) · [Lean](Memory.lean)

Can a role extract a reusable rule from a coaching exchange and use it
alone on a different problem? We take a distinction from the joint
[046 design](../p046/STUDY.md) and turn it into a fixed lesson. This
is scripted replay of a human–AI design principle. No live instructor
answers questions, grades models or sees a test probe.

Six Hermes roles share three frozen models. Each selects comparison
anchors on a practice example, gets feedback reflecting its choice and
the fixed rule, then selects again. The six possible orderings of the
practice labels occur once each. The only retained content is a template
rendered from two selected anchors. All inference requests are separate.
The agent has no human, tools, peers or answer history at test time.

A baseline of 2, immediate solo score of 5 and later solo score of 3
give E then D. The later score exceeds baseline but is down from the
immediate test. S means unchanged. An excellent joint product cannot
substitute for a solo measurement. Each comparison must survive changing
that product score from 0 to 9. Both presentations must be exactly right.
The code and route banks change vocabulary, order and score range. They
are constrained near transfer, not real coding and navigation tasks.

The hosted collector checks all model digests. Python checks the full
roster and usage. Lean recomputes the target directions and 118 pooled
counts from anonymous temporary responses before release. Public margins
cannot reproduce private responses. No participant or model training data
are collected. A note is external context. Frozen weights, fresh requests
and elapsed wall time cannot establish durable learning.

For local checks with Lean 4.19.0 and Python 3.12 run

```sh
bash calibration/hermes_desk/p047/check.sh
python -m pytest tests/test_parallax_047.py -q
```
