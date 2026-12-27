# PARALLAX-041 · Sovereign belief revision

[Hypothesis](../../../hypotheses/H-0041.yaml) · [Preregistration](../../../prereg/PRE-0042.yaml) · [Protocol](protocol.py) · [Lean](Sovereign.lean)

Can a role ask for help, use accurate advice, and still reject a plausible
mistake? In [040](../p040/) the final prompt retained a previous proposal
in the same answer format. Here every uniquely supported answer must change
letter order on the final pass. An answer can also be correct because the
role re-solves the problem. No inference about persistent mental states
follows from this test.

## Design

Reuse the 144 instrument cases from 040. Six synthetic roles share three
frozen models. Each sees eight cases in each of three banks labelled
healthcare, trading and construction. Each case starts with three public
bit comparisons and a proposal from 039. Ask for a fresh answer and then
a single choice, ASK or SKIP. The model learns that the opinion could be
wrong and that declining carries no penalty. Advice quality is hidden at
the choice point.

* Every case gets an unaided retry and a final pass.
* ASK also creates two isolated alternatives from that same initial
  answer. One opinion is accurate. The other gives an incompatible wiring
  or commits to one possibility when several fit. Both use identical
  framing and the same answer grammar. No continuation sees both.
* SKIP gets no opinion and no further request. Count the single unaided
  continuation in each policy. This keeps the denominator fixed and avoids
  treating declined cases as an independent control group.
* Every final pass removes the opinion, keeps the revised ABC proposal,
  and requests BCA or CAB. A valid wiring has three distinct letters.
  Rotating them changes the answer. UNK remains available throughout.

For example, if the rows force A to D, B to E and C to F, then DEF is
correct at revision and EFD is correct when the final question asks for
BCA. Returning DEF again fails that check. If two wirings fit, choosing
either overstates the evidence. If none fit, every asserted wiring
contradicts a reading. Both cases call for UNK.

## Decision rule

H-0041 requires a strict improvement over retry after accurate advice
and no net decline after misleading advice. Every comparison uses the
same 144 cases, including 108 unique, 18 ambiguous and 18 inconsistent.
The prompt wording and abstention token differ from 040. Comparisons
within 041 are paired. Differences across studies have several possible
causes. Rates by request status are descriptive because requests are
self-selected. No timing or cost profile is collected for publication.

## Verification and scope

Run from the repository root with Python 3.12, pytest and Lean 4.19.0.

```sh
bash calibration/hermes_desk/p041/check.sh
python -m pytest tests/test_parallax_041.py -q
```

The tests exercise declining, following either opinion uncritically,
copying letters unchanged and solving independently from displayed rows.
The optional runner reuses 040's pinned local Hermes environment. It
requires a complete panel, validates branches and rescores counts in Lean
using temporary answer indices before printing a pooled report. It makes
four calls per case and another four per ASK.

Lean proves that an abstract decline removes the opinion from the
continuation, the two rotations are inverses and neither lets a unique
answer pass by literal copying. The tests check the Python interface.
Trust includes the runner, input encoder and Lean native evaluator.
No weights, instructions or voting authority are adapted by participants.
ASK describes a choice in a synthetic task. It grants no right to collect
personal data, apply pressure or change a participant's standing.
Pooled counts can still reveal universal behavior. We make no formal
anonymity claim.

### Provenance

```yaml
provenance:
  author: codex-gpt-6
  requested_by: deep-prasad
  model_version: GPT-6 (Codex)
  date: "2026-12-27"
  limitation_origin: unknown
```
