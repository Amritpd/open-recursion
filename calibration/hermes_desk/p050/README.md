# PARALLAX-050 · Preconditions for Causal Grounding

[049](../p049/README.md) had no answer changes across 192 informative
pairs. Can these same six roles change a digit on request? Does any
role get a harder-looking task right after failing an earlier step?

[Hypothesis](../../../hypotheses/H-5750.yaml) · [Plan](../../../prereg/PRE-5750.yaml) · [Prompts](protocol.py) · [Scoring](score.py) · [Lean](Ladder.lean)

## Five independent tests of the proposed order

| Step | What must the role do? | Items per role, both forms |
|---|---|---:|
| 1 · Copy | Repeat 0 and 1 in separate requests | 4 |
| 2 · Conditional | Apply both branches of an identity or inversion rule | 8 |
| 3 · Identify | Infer which input controls the lamp from an observation | 8 |
| 4 · Intervene | Predict the lamp after forcing the relay | 16 |
| 5 · Translate | Choose equivalent rules and predict interventions in two systems | 48 |

For example, fix the switch at 1 and force the relay to 0. A lamp
reading 0 identifies the relay as its source. Now stipulate direct
wiring instead and the lamp must read 1. Force the relay to 1 as a
control and the two wirings agree. A role that always changes its
answer when the wiring changes will fail these controls.

In water, demand replaces the switch, either valve suffices for the
relay, and flow copies the lamp. In the archive, both approvals are
required and blocked means the lamp is off. Choosing the right rule
under both option orders and computing its consequences are scored
separately. The mapping is supplied. The task tests constrained
translation, with no requirement to invent a new ontology.

Each role receives every question, one fresh request at a time.
A step passes when all its answers are correct in both wordings.
A profile like `10100` would refute the order even though its initial
run of passes ends after copy. A panel of six `00000` profiles leaves
the question open. It contains no successful later step to explain.
The minimum coverage rule is in the plan.

Each pair changes the digit to copy, the input to the conditional,
the lamp observation, or the specified cause. On informative pairs
the correct answer changes. On control pairs it stays the same.
The two wordings share the binary grammar and decode settings.
