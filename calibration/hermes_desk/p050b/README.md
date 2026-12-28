# PARALLAX-050B · Reasoning Path Integrity

[Hypothesis](../../../hypotheses/H-7750.yaml) · [Preregistration](../../../prereg/PRE-7750.yaml) · [Panel](protocol.py) · [Scoring](score.py) · [Lean](Integrity.lean)

In [049B](../p049b/README.md), seven of 48 longer responses reached
the correct endpoint without following every arrow. Can a role catch
such an error when someone else supplies the path? We measure detection
and localization in separate requests. This study evaluates visible
work. It cannot identify a model's internal reasoning process.

## Try a crossed block

Start at 0. Use these four operations in order. Each entry in a path
shows the state after the corresponding operation.

| Rules | Step 1 | Step 2 | Step 3 | Step 4 |
|---|---|---|---|---|
| Left | Add 1 mod 4 | Take remainder mod 2 | Add 1 mod 4 | Add 1 mod 4 |
| Right | Add 3 mod 4 | Take remainder mod 2 | Add 1 mod 4 | Add 1 mod 4 |

| Proposed path | Left rules | Right rules |
|---|---|---|
| 0 → 1 → 1 → 2 → 3 | Valid | First error at 1 |
| 0 → 3 → 1 → 2 → 3 | First error at 1 | Valid |

Both paths reach 3. Under the left rules, the second path has exactly
one invalid step. Taking the remainder merges the two possible states
1 and 3. This hides the error from any endpoint check.

For a different failure, replace the second step with add 3 mod 4 on
the left and add 1 mod 4 on the right. Both valid routes now return to
0 at step 2. Crossing their paths creates **two** violations. The second
jump undoes the first mistake. A reviewer must report the first one.
The examples illustrate the generator. The exact trials are in the panel.

## What counts

Each of the six Hermes roles sees twelve blocks. We cross four-letter
arrow maps and small counter operations with the two failure mechanisms
and first errors at positions 1, 2 and 3. Each block supplies four
correct-ending combinations above and one wrong ending with its only
violation at step 4. Each combination receives a Yes or No judgment and
an independent request for the first wrong step, using 0 for a clean
path. Seven final copy prompts test all output symbols. Requests have
fresh contexts and the runner shuffles them within each role and phase.

A joint block requires all four correct-ending judgments and all four
locations correct. The preregistered claim requires the same role to
pass two joint blocks differing in domain, mechanism and first-error
position. Copy and wrong-ending controls are descriptive. Shared weights
(two roles per model), related trials and constrained greedy decoding
limit the claim to this panel. The six roles are not independent samples.

## Checks

From the repository root with Python 3.12 and Lean 4.19.0 run

```sh
bash calibration/hermes_desk/p050b/check.sh
python -m pytest tests/test_parallax_050b.py -q
```

Lean proves the first-error checker accepts exactly the unique valid
path, proves the two error mechanisms and excludes rules-only and
trace-only shortcuts from perfect crossed classification. The private
recount recomputes all 187 counts from the encoded transition tables,
proposed paths and temporary answers with native evaluation. Python
validates the panel and prompts. Lean does not authenticate model outputs
or verify the English rendering. Only aggregate counts leave the runner.
