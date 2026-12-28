# PARALLAX-047 · Teach-back in the agent’s own terms

[Hypothesis](../../../../hypotheses/H-5747.yaml) · [Plan](../../../../prereg/PRE-5747.yaml) · [Prompts](panel.py) · [Scoring](Teach.lean)

The first panel constrained each answer to two letters. It could
miss a useful explanation. This separate follow-up asks for an analogy,
a mapping, an invented example of improvement with partial loss, and a
counterfactual where only the quality of shared work changes.

1. Each role teaches once without assistance, revises with a fixed
   lesson and a human-designed teach-back instruction, then starts over
   with the original request. It chooses its own vocabulary.
2. A different frozen model reads just the resulting lesson, inside a
   quoted field in a fresh request. It also takes the same test without
   a lesson and with the source rule. Every listener has four paired
   cases. Answers are scored on all 24 pairs per condition.
3. Judge the teaching separately. Can a reader point to a starting state,
   an immediate high point and a later state in the teacher's analogy?
   Can the reader recompute both changes from its numbers? Would changing
   only the shared product leave both answers intact? Can the reader use
   that account on a new example? Mark missing evidence as missing.

These questions are for private human review. No human ratings enter
the registered test. We cannot infer what concepts a model represents
internally. Comparing the retained and reset conditions bundles a prior
draft with corrective feedback. A weak listener can obscure a good lesson.

Public results contain aggregate counts. The runner discards listener
answers after Lean rescoring. It seals the twelve synthetic teaching
cards for private reading using a one-time recipient certificate. No
private conversation is included in the exercise. A reproduction needs
its own recipient certificate. The collection job runs once.
