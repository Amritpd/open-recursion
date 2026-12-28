# PARALLAX-053 · Proof Identity and Structural Understanding

[Question](../../../hypotheses/H-5753.yaml) · [Preregistration](../../../prereg/PRE-5753.yaml) · [LeanDuet discussion](https://github.com/Liangebra/leanduet/issues/129#issuecomment-8139790957)

Can a reader identify *which argument was used* when the conclusion
is fixed and the presentation changes? This pilot tests the six desk
roles on public Lean source. It makes no measurement of LeanDuet.

## One theorem, two routes, two presentations

| Argument | Calculation chain | Named steps |
|---|---|---|
| Count each target exactly once | [Original](../../../research/parallax/orbit129/readings/Pair.lean#L13-L26) | [Rewrite](../../../research/parallax/orbit129/Named.lean#L11-L25) |
| Sum over the image, then extend | [New fourth proof](ImageCalc.lean#L8-L27) | [Original](../../../research/parallax/orbit129/readings/Pair.lean#L28-L46) |

All four prove the same bound. Increasing an exponent can only decrease
or preserve a power with base between zero and one. After this pointwise
comparison, one argument uses a bijection to rewrite the whole sum. The
other sums over the image, then adds nonnegative terms for remaining
targets. See the [mathematical readings](../../../research/parallax/orbit129/readings/README.md).

Remove surjectivity. The original equality by bijection loses a premise.
Both image arguments still work. Remove injectivity instead and all four
bodies fail unchanged. These are properties of these proof scripts.
A failure to elaborate one script leaves open other proofs of the bound.

[Source assembly](sources.py) takes the actual declarations, checks
the signatures, and generates eight deletion experiments. Each expected
failure must match the missing identifier diagnostic. [Lean](Audit.lean)
compares the four theorem types and checks the references and lambda
variables in each elaborated proof. This test uses a small list of
known lemmas. It cannot recognize every equivalent implementation.

## What the roles see

[Protocol](protocol.py) supplies the proof bodies without the signatures,
declaration names or companion explanations. The twelve ordered pairs
include four with the same route, four with different routes in the
same style and four with both features different. Each appears in
both question directions. Four individual route questions and eight
assumption deletions also have paired opposites. Two supplied answers
per direction check whether a role can report Yes and No.

A constant answer gets exactly half the individual items right and
zero pairs right. A style-only rule fails the first eight comparisons.
The primary criterion requires a single role to solve all 48 proof
requests and four controls. If no role passes the controls, the
primary claim stays inconclusive. Subscores report partial success.

Changing polarity also changes wording. A role can exploit lemma names,
the literal occurrence of a hypothesis, length or other cues. A perfect
result would still require transfer tests on new theorems and new routes.
These six roles share three frozen models. Questions reuse four proofs.

## Replay

With Lean 4.19.0 on PATH and a built Mathlib v4.19.0 checkout, run
from the repository root. The checkout argument can be omitted if
LEAN_PATH already points to the imports.

```sh
bash calibration/hermes_desk/p053/check.sh /absolute/path/to/mathlib4
python -m pytest tests/test_parallax_053.py -q
```
