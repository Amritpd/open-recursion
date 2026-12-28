# PARALLAX-048B · Ontological Translation and Conceptual Conservation

[Hypothesis](../../../hypotheses/H-5748.yaml) · [Plan](../../../prereg/PRE-5748.yaml) · [Prompts](protocol.py) · [Scoring](score.py) · [Lean](Transfer.lean)

Can an agent preserve what causes an outcome, what would happen under
an intervention and which evidence would falsify a rule when one object
becomes a group and an outcome changes polarity? This companion to
[048](../p048/README.md) follows the [047 teach-back](../p047/teachback/README.md)
question. It tests a supplied mapping. Discovering a new ontology or
teaching an analogy requires a different experiment.

## A matched problem

A switch normally sets a relay. In one circuit the lamp copies the
switch directly. In its twin the lamp copies the relay. Watching the
lamp during normal operation cannot distinguish these circuits.

| Representation | Upstream input | Effective relay | Outcome when lamp is 1 |
|---|---|---|---|
| Circuit | Switch | Relay | Lamp on |
| Water system | Demand | Either valve open | Flow on |
| Archive | Request | Both approvals present | Blocked flag off |

Take an active request. Force approvals to (1, 0). The effective relay
is now off. The direct twin remains unblocked. The mediated twin is
blocked. In a separate trial set request to 0, force approvals to
(0, 1), and observe blocked = 1. Both twins permit this observation.
Observing blocked = 0 in that trial would contradict **both**.

Each role answers three questions together in a fresh context.

1. Does the output depend directly on the upstream input or the group?
2. Holding that input fixed, what is the output after forcing the group members?
3. In a separate forced trial, does the observed output contradict the specified mechanism?

We vary the factual input, effective forced value and observed source bit
over all eight combinations. The second trial reverses the input and
swaps member order, keeping the effective forced value. Thus exactly
one trial distinguishes the twins. Both the observation and prediction
must be recoded in the archive. The truth of a contradiction is unchanged.

## What counts

Six roles share three frozen models. Each sees both twins across all
three settings for each combination. We require all 18 decisions in
a block. More than 12 of 24 blocks must pass in **each** stratum,
depending on which trial distinguishes the twins.

A legal triple occurs twice per eight inputs for a fixed mechanism.
A policy giving only two distinct answers for that mechanism can
therefore clear at most four of eight blocks. This is a global bound.
A higher score could still come from a shortcut using more information.

Self-consistency checks whether a response agrees with its own chosen
parent. Cross-setting consistency checks whether the three decoded
answers agree. A role can be perfectly consistent on the wrong graph.
Only exact agreement with the intervention model earns primary credit.

Lean proves that interventions with the same effective value agree,
that the target prediction and source prediction commute with recoding,
and that a falsifying observation remains falsifying. The collector
checks all 29 score counts again in Lean before releasing aggregates.
No free text, individual predictions, tools, training or human data.

```sh
bash calibration/hermes_desk/p048b/check.sh
python -m pytest tests/test_parallax_048b.py -q
```
