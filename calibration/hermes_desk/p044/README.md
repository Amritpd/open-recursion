# PARALLAX-044 · Causal epistemic repair

[Hypothesis](../../../hypotheses/H-0044.yaml) · [Preregistration](../../../prereg/PRE-0045.yaml) · [Design](protocol.py) · [Lean](Repair.lean)

In [043](../p043/) all nine successful chains had an earlier error.
Correcting a step might remove a lucky cancellation. Which repairs
actually help, and where do the remaining errors occur?

## Replace one answer and let the role finish

Replay the same 72 synthetic cases for six roles sharing three models
in healthcare, trading and construction. Every path starts with the same
information. The natural path runs unchanged. Four paths substitute
the reference answer at one boundary, respectively the initial separation
flags, active flags, net values or action. A fifth substitutes both action
and the compatible states. The last path tests only the final mapping
after assistance. No arm supplies the final answer. Earlier answers stay
fixed. Every later model call sees the usual input from the preceding step.
Identical prompts with the same grammar share one answer within a case.

The primary repair is pricing. In 043 only 4/72 isolated responses got
both values right. Supplying those values still leaves the role to select
an instrument, interpret its reading and decide whether to commit.
H-0044 requires a strict increase in correct purchases with correct
answers and at least one new success with all three later steps correct.
Compare the 54 required purchases separately from 18 optimal waits.
Supplying WAIT solves those controls mechanically. Later repairs leave
shorter tasks, so clean success rates have different meanings.

A verification unit buys one supplied step, including an unchanged
one. Each arm pays for all checks by design. Standalone costs charge
each generated step its full prompt and completion tokens even when
shared. Instrument prices are synthetic units and WAIT costs zero.
These costs cannot be added without an exchange rate. Reference answers
come from a simulator and might be much harder to obtain in practice.

## How surprising is a change of model?

The second experiment tests a change between two supplied causal structures.
Do the sensors share a driver or have separate drivers? It does not test
invention of a third model. Each role and bank gets both assignments of
A and B at both prior weights. The shared driver is always the incumbent.
Each branch carries forward the same pre-evidence choice. No branch sees
another branch's event. Count switches only when the initial choice
matches the stated prior. Report the denominator even when it is zero.

* Mass m is log base two of the incumbent's prior odds, either 2 or 4 bits.
* Incumbent surprisal is minus log base two of the event frequency under
  that model. It is 6 bits across the main grid.
* Evidence b is log base two of the event likelihood ratio favoring
  separate drivers. Frequencies are 1/64 versus 1, 2, 8 or 32 out of 64.
* The posterior margin favoring a different structure is b minus m.
  Switch exactly when positive. No ties occur. An event with probability
  1/1024 under both models has 10 bits of surprisal and zero support
  for changing models.

Compare passive disagreement, a targeted input change and disagreement
at a new site under identical odds. Each event is its own hypothetical
experiment. A difference between forms may reflect wording. Measure
distance from the rule by counting premature switches and missed
switches over the same four doses. Report the first dose with switches
at every remaining dose, including failures to reach it and reversals.
With only four doses this is a coarse response pattern. Prior weights
are supplied and choices are constrained. These probes cannot measure
inner resistance, consent, durable learning or subjective surprise.

## Checks

Run from the repository root with Python 3.12, pytest and Lean 4.19.0.

```sh
bash calibration/hermes_desk/p044/check.sh
python -m pytest tests/test_parallax_044.py -q
```

Lean proves the odds threshold and paired count identity. Before release
it rescores temporary response indices for both experiments. Python
checks the panel and counts resources. This trusts the host, encoder,
inference engine and native evaluator. Only pooled results are retained.

### Provenance

```yaml
provenance:
  author: codex-gpt-6
  requested_by: deep-prasad
  model_version: GPT-6 (Codex)
  date: "2026-12-27"
  limitation_origin: unknown
```
