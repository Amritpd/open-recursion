# PARALLAX-051 · The Anatomy of Conditional Competence

[050](../p050/README.md) found a drop from copying a digit to acting on a conditional rule. Here every task has the same number of questions. Does a role follow the requested input when another digit competes for its attention?

[Hypothesis](../../../hypotheses/H-5751.yaml) · [Registration](../../../prereg/PRE-5751.yaml) · [Prompts](protocol.py) · [Scorer](score.py) · [Lean](Conditional.lean)

## What would count as following a rule?

Take two slots, left and right. In each example below the target is on the right.

| Probe | Example | Answer |
|---|---|---:|
| Attention | Copy the bracketed bit in `0 [1]` | 1 |
| Binding | Given red = 0 and blue = 1, return blue | 1 |
| Selection | In `0 1`, flag 1 chooses the right slot | 1 |
| Inversion | Complement the bracketed bit in `0 [1]` | 0 |
| Composition | Use flag 1 to select the right bit in `0 1`, then complement it | 0 |

With one input alone, repeating 1 passes the first three examples. So for a fixed role, wording, target position and task we test all four settings. We vary the target holding the other bit fixed, and separately vary that distractor holding the target fixed. The same four answers enter both comparisons.

After undoing the requested complement, put the answers in order by (target, distractor) = 00, 01, 10, 11. The exact pattern is `0011`. A table like `1100` also responds to the target and ignores the distractor, but gets the polarity wrong. Lean proves these are the only two patterns with both properties. Changing the cue alone on unequal inputs tests whether a role can follow the other slot.

Each of six roles answers 88 questions in a fixed shuffled order, each in a fresh request. There are two wordings, two positions and four inputs per skill, plus eight direct copies. The primary test compares bracket-only and flag-only exact tables in the same 24 contexts. A tie is inconclusive. All other scores are descriptive.
