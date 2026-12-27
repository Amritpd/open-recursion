# PARALLAX-045 · Ontological rupture

[Hypothesis](../../../hypotheses/H-0045.yaml) · [Preregistration](../../../prereg/PRE-0046.yaml) · [Panel](protocol.py) · [Lean](Rupture.lean)

[044](../p044/) varied support for two given explanations. Here the
evidence can rule out both. Does the smallest adequate change require
a different belief, different wiring, or a new state variable?

## One instrument, six decisions

Each instrument starts with a belief that its output copies one of two
current sensors. Both copies are already live hypotheses. Training data
consist of eight independent resets. Each record gives current A and B,
previous A and B, and one observed bit. The previous readings are in the
experimenter's log. The original instrument has no memory.

| Decision | Exact criterion in the supplied language |
| --- | --- |
| Keep | Only the incumbent copy fits |
| Revise | Only the other current copy fits |
| Restructure | Only XOR or equality of current inputs fits |
| Expand | Only one previous bit, copied or inverted, fits |
| Ambiguous | Two rules fit, so return TIE |
| Conflict | No rule fits, so return NONE |

Every case except keep has four incumbent errors. All six have four
positive outputs. Count alone cannot distinguish the five challenges.
For example, current inputs 00 with outputs 0 and 1 refute **every**
deterministic function of the current bits. A change in previous A
can explain that split. If the previous readings are identical too,
a one-step history cannot resolve the conflict. The data alone cannot
tell us whether this reflects noise, an omitted cause or bad records.

Expansion is relative to the allowed input interface. One bit retained
at the previous tick suffices in expansion cases. In a language that
already treats lagged observations as features this is feature selection.
The menu specifies all eight programs. The experiment cannot establish
open-ended invention, a unique real mechanism or lasting learning.

## Matched comparisons

Six Hermes roles share three frozen models. The healthcare, trading
and construction labels change the context of the synthetic prompts.
Each of the 18 role and bank combinations sees six decisions twice.
The second orientation exchanges the sensor names throughout. We count
a pair only if both exact responses are correct. A constant TIE or NONE
solves 18/108 pairs. H-0045 requires strictly more on raw rows plus at
least one solved pair in each class. This is a finite hurdle, not a
significance test or a comparison against all simple heuristics.

Each case has three fresh presentations with the same constrained output
language. The raw view shows records. The signatures view computes every
rule's output string for the agent. The errors view counts mismatches
for it. These aids offload increasingly much of the comparison.
They are descriptive controls, in a fixed order, with no answer history.

For the 144 unique cases the remaining eight of sixteen possible inputs
form a sealed prediction test. All eight programs differ on that test.
The interpreter checks the selected program. Separately, we ask the
role to execute its program on those inputs. Joint success requires
exact selection and all eight bits right. A control supplies the correct
rule directly. An identical execution prompt is shared within the case.
The other 72 cases have no unique prediction target.

## Verification

From the repository root with Python 3.12, pytest and Lean 4.19.0 run

```sh
bash calibration/hermes_desk/p045/check.sh
python -m pytest tests/test_parallax_045.py -q
```

Lean checks the memory obstruction and independently counts decisions
and predictions from temporary anonymous pairs before release. Python
checks completeness, prompt accounting and interpreter agreement.
The host, encoder, inference engine and native evaluator remain trusted.
Private answers are discarded. Public margins cannot replay individuals.

### Provenance

```yaml
provenance:
  author: codex-gpt-6
  requested_by: deep-prasad
  model_version: GPT-6 (Codex)
  date: "2026-12-27"
  limitation_origin: unknown
```
