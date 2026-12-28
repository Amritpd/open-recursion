# PARALLAX-052 · The Measurement Apparatus Problem

[051](../p051/README.md) observed 447 zero responses on 480 balanced
two-bit questions. Even on direct copying, appending the response
instruction coincided with fewer perfect passes. How much of a score
change comes from producing a readable answer, and how much comes
from giving the right answer when both replies are readable?

[Hypothesis](../../../hypotheses/H-5752.yaml) · [Plan](../../../prereg/PRE-5752.yaml) · [Prompts and parser](protocol.py) · [Scoring](score.py) · [Lean](Apparatus.lean)

## One question, sixteen interfaces

Take inputs 0 and 1. Flag 0 selects the first bit, and flag 1 the
second. With flag 1 the answer is 1. In the natural letter map, that
means B. Reverse the map and the same answer requires A. A role that
sticks to one symbol must fail at least one of these requests.

| Factor | First level | Second level |
|---|---|---|
| Alphabet | 0, 1 | A, B |
| Decoding | Grammar permits a single label | No grammar |
| Instruction | After the question | Before the question |
| Mapping | First symbol means 0 | First symbol means 1 |

For each role we cross all four factors with eight flag questions and
two controls that directly state the answer bit. The same 16-token
cap, seed, greedy decoding and system message apply within each role.
Only the grammar field changes between decoders. Role-specific shuffles
mix the conditions. Every request has a fresh context.

A stopped reply must contain exactly one allowed symbol after trimming
whitespace. Extra prose, empty answers and length stops are invalid.
Every attempt stays in the totals. We compare the two levels of each
factor on the same role, item and settings of the other three factors.
The primary comparison goes from after to before on selection questions.

## Reading a paired result

For a matched pair there are three possible outcomes on each side.
Rows and columns run in the order invalid, wrong, correct. Each matrix
in the aggregate is flattened in row order. The first matrix per factor
covers the supplied-bit controls and the second covers selection.

The net change in correct answers equals two contributions added together.

- **Both readable.** Wrong to correct minus correct to wrong.
- **Validity changed.** Invalid to correct minus correct to invalid.

The primary rule requires at least 192 of the 384 placement pairs
readable on both sides. Above or at that floor, more wrong-to-correct
changes than losses supports the claim. More losses refutes it. A tie
or inadequate coverage is inconclusive. Selection into the readable
subset depends on the interface, so this cannot identify latent ability.
