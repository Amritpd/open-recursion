# PARALLAX-042 · Epistemic metacognition

[Hypothesis](../../../hypotheses/H-0042.yaml) · [Preregistration](../../../prereg/PRE-0043.yaml) · [Protocol](protocol.py) · [Lean](Routing.lean)

In [041](../p041/) the six roles requested help in every case. Here they
can also run either of two independent experiments, commit their own
provisional answer or abstain. Does practice teach them to choose well
when both the instrument and the price change?

## What the roles can learn

Each role gets eight bench problems. It proposes a bit, then selects an
action. A reference audit reports whether each of three sources would
distinguish the two possible states. These are instrument checks, so
practice does not require contacting an adviser or running an unchosen
experiment. A badge M or N has a stable meaning within each source column
for a role. The meanings can differ across columns and roles.

Every badge triple appears once in practice. A lookup rule can recover the
three conventions from these audits. A test checks that it selects an
optimal route on all 108 contexts with the direct observation missing.
The task concerns learning to apply a small table under different conditions.

Each role then faces eight contexts on each of three synthetic instruments
labelled healthcare, trading and construction. Prices change from 1 and 2
to 1 and 3. Banks vary the bit conventions and which probes work. The
labels are illustrative. These are new combinations of familiar badges,
not new badge alphabets or real decisions in these industries.

The four policies see the same current context and the same provisional
answer. Each sees that role's own practice proposals, direct checks and
choices. Only the following conditions change.

| Condition | Practice source audits | Available actions |
| --- | --- | --- |
| Masked | Hidden | All five |
| Feedback | Accurate | All five |
| Reversed | Every audit bit inverted | All five |
| No ask | Accurate | Everything except ASK |

The 24 possible policy orders occur once per role. The model receives no
evaluation feedback or peer history. Responses are isolated calls with
fixed weights. This measures the use of supplied examples within a prompt.
It does not establish persistent learning or access to internal confidence.

## A price reversal

Suppose the direct bit is missing. ASK and RIGHT can both distinguish the
two states, while LEFT returns the same bit in both. When ASK costs 1 and
the probes cost 3, asking can earn 5 points and RIGHT can earn 3. Swap the
prices and those values reverse. The badges and underlying device are
unchanged. We count a successful switch only if both decisions pick the
cheaper informative source. There are 18 such pairs across the panel.

## Separating evidence choice from interpretation

A right answer earns 6, a wrong answer loses 10, and abstaining earns 0.
Fees apply even if the role subsequently abstains. The direct bit, when
present, is the hidden state XOR a visible offset. A missing direct bit
leaves two equally likely states. A role has these options.

* **SELF** commits its provisional answer. A blind guess averages −2.
* **ASK** buys a synthetic adviser signal. **LEFT** or **RIGHT** performs
  one physical comparison in the simulator. Each paid choice reveals the
  source's response to each possible state and its observed bit. A constant
  response carries no information. The role may answer 0, 1 or UNK.
* **WAIT** abstains immediately and spends nothing.

**Routing value** uses the best attainable response after a purchase.
If the direct evidence or the new signal identifies the state, that value
is 6 minus the fee. Otherwise it is minus the fee because abstention
dominates guessing. A second look at decisive direct evidence can correct
a bad provisional answer even if the purchase itself was uninformative.
**Realized value** instead uses the role's actual follow-up. The gap
measures losses in using available evidence. SELF and WAIT need no follow-up.

Enumerate every reachable reading and share one response between identical
histories. Each context has weight one. To retain integer counts the
published outcome masses use half units, duplicating a uniquely determined
world and counting each possible world once otherwise. The three masses
sum to 288 per policy. The 816 scheduled calls include 96 practice calls,
144 provisional answers and 576 routing choices. Only distinct purchases
and readings require extra calls. No fixed baseline triggers a model call.

H-0042 requires a strict routing win for Feedback over all three other
conditions and every constant action. Fixed paid actions also get optimal
decoding. The full-menu oracle takes the best value separately per context.
A policy's optimal-choice count uses its own menu. Purchasing an
uninformative source counts as wasted even if direct evidence was enough.
The no-ASK policy cannot complete a switch involving ASK by design.

## Verification

Run from the repository root with Python 3.12, pytest and Lean 4.19.0.

```sh
bash calibration/hermes_desk/p042/check.sh
python -m pytest tests/test_parallax_042.py -q
```

Lean proves the two-world abstention and signal bounds and compares fees.
During collection it recomputes the routing, outcome, fee and action counts
from temporary inputs before release. Python checks the case bindings,
matched price pairs, shared readings and actual call count. The trust
boundary includes the input encoder, native evaluator and hosted runner.
No timestamps, individual costs, choices, prompts or transcripts are
published. Pooled totals do not guarantee anonymity in every possible panel.

### Provenance

```yaml
provenance:
  author: codex-gpt-6
  requested_by: deep-prasad
  model_version: GPT-6 (Codex)
  date: "2026-12-27"
  limitation_origin: unknown
```
