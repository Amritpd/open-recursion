# PARALLAX-048 · Recognition vs Construction

[Hypothesis](../../../hypotheses/H-4748.yaml) · [Plan](../../../prereg/PRE-4748.yaml) · [Panel](protocol.py) · [Scoring](score.py) · [Lean](Recognition.lean)

Can a role tell which routes are impossible on graphs where it fails
to produce **either** reachable route in two tries each?

[Ryan Bethencourt's matched maze experiment](https://github.com/DeepNeuron/open-recursion/pull/270#issuecomment-8134828411)
motivated the question. The flat model won 350 medium comparisons and
returned 30 exact paths. At least 320 wins therefore coincided with an
exact miss. A miss could still contain a valid route. And a higher score
on one twin could leave both on the same side of a decision threshold.

This is a separate experiment using the six Hermes roles from 047,
two per frozen model. Ryan's maze checkpoints and v1.1 controls stay
separate. These puzzles have a unique route from each start, and the
requested intermediate letters specify the entire path. Enumerating
all possible answers checks that no valid alternative gets rejected.

## One graph, four judgments

Follow these mappings in order, using the output of one step as the
input of the next.

| Step | A goes to | B goes to | C goes to | D goes to |
|---|---|---|---|---|
| 1 | B | C | D | A |
| 2 | D | C | B | A |

From A you reach C via B. From B you reach B via C. Ask separately
about A to C, A to B, B to C and B to B. A score of 2 or 3 calls a
route impossible. A 0 or 1 calls it possible. A pair win just means
the impossible query received a higher score. A perfect graph requires
four correct calls, including both possible routes.

Now exchange the destinations of B and C in step 2. Every correct
verdict flips. Each version has identical endpoints, degrees and edge
counts. An endpoint-only strategy that wins on one version will reverse
on its twin. Selection on construction failures may break that balance.
A start-only or goal-only rule cannot get all four right on either graph.

## Collection and interpretation

Each role receives six such switches per depth, in shuffled single-query
requests without answer history. Both depths use four lanes. At two steps
the witness is one letter. At four it is three. All choices of letters,
including repeats, are allowed. Grammar constrains syntax only. After all
96 judgments per role, each feasible query gets two fresh construction
requests. The second reverses the order of source entries within each
step. Both explicitly grant feasibility. There are 1,152 calls overall.

The primary stratum requires **zero valid witnesses out of four** for
the role on a graph. The criterion in H-4748 must hold at both depths.
One perfect graph in sixteen is the expectation for four independent
fair binary guesses. This descriptive hurdle has no significance level.
The roles, switched graphs, prompts and construction attempts are
dependent. Conditioning on misses can select for difficulty or response
bias. A failed construction measures performance in this format and
budget. It cannot establish an agent's underlying inability, a proof of
impossibility or a separation of complexity classes.

Run the following from the repository root with Python 3.12 and Lean 4.19.0.

```sh
bash calibration/hermes_desk/p048/check.sh
python -m pytest tests/test_parallax_048.py -q
```

Python checks completeness and pooling. Lean proves soundness of the
path checker, exclusion of witnesses for unreachable goals, the ranking
implication and shortcut bounds. Before release it also recomputes 68
counts from temporary anonymous graphs, ratings and routes by native
evaluation. Only pooled counts leave the runner. These checks cannot
authenticate model responses or recover discarded observations.
