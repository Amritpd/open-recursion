# PARALLAX-049 · Causal Grounding Before Translation

[Hypothesis](../../../hypotheses/H-5749.yaml) · [Preregistration](../../../prereg/PRE-5749.yaml) · [Panel](protocol.py) · [Scorer](score.py) · [Lean](Ground.lean)

[048B](../p048b/README.md) found that only one of 144 matched pairs
tracked the direct cause correctly for both wirings. How much could be
lost in translation if a role already struggled in the circuit itself?
Here the source is a binary circuit. “Native” means the original
representation of the problem. We have no access to internal concepts.

## A pair that can expose a mistake

A relay normally copies a switch. The lamp copies either the switch
directly or the relay. Fix the switch at 1 and force the relay to 0.

| Task | Direct wiring | Mediated wiring |
|---|---|---|
| Identify the parent from the observed lamp | Lamp 1 implies switch | Lamp 0 implies relay |
| Predict the lamp given the wiring | 1 | 0 |
| Does an observation of 1 contradict that wiring? | No | Yes |

We also ask about an observation of 0 and reverse the starting state.
For separate control trials the forced relay equals the switch. Both
wirings then predict the same output. An identification question would
be ambiguous, so only prediction and contradiction get these controls.

## Score the source before admitting a translation

Each of six roles first gets all its native questions and then a second
wording of those questions. The two translations follow in interleaved
order. We administer every question in its own fresh request even if
the role failed the source. No answer or feedback is carried forward.

- **Native pair.** Answer both wiring variants correctly on one task.
- **Qualified pair.** Pass the same pair under both native wordings.
- **Retained pair.** Also pass that pair under both mappings. Water uses
  parallel valves with OR. An archive requires both approvals with AND
  and reverses the outcome bit to represent blocking.

This design has 48 informative pairs per setting. Identification and
prediction each contribute 12. Refutation contributes 24, one for each
possible reported value in each case. The primary denominator includes
only qualified pairs. A rate with no qualifying cases is undefined.
The plan requires at least two qualified pairs per task before testing
whether more than half survive both translations.

We also report how often correct single answers survive, how many
qualified pairs pass the controls and how often the same role succeeds
in both input directions. Solving one orientation with a shortcut can
look like native competence. All of these measures are behavioral.

## Verification

Lean proves why the informative intervention identifies the parent,
why the control cannot, how recoding preserves contradictions and why
a target-only success cannot count as retention. The hosted collector
checks all 93 score counts against Lean before releasing any aggregates.
Temporary predictions are discarded. The results apply to three frozen
models with two roles each. No claims about learning over time follow.

```sh
bash calibration/hermes_desk/p049/check.sh
python -m pytest tests/test_parallax_049.py -q
```
