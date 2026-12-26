# Project PARALLAX · Open NHI

How many accounts lead back to the same statement? Trace four selected
U.S. retrieval claims across testimony, reporting, administrative files
and a laboratory examination. This first [Open NHI](../../docs/ECOSYSTEM_ARCHITECTURE.md#functional-atlas)
atlas covers a small selection of public records through November 2024.
It is an editorial reading aid. It does not estimate the number of
independent witnesses or decide the origin of any phenomenon.

## PARALLAX-002 · Predict links

Open [index.html](index.html) locally. The default view is a historical
replay. Use **Evidence atlas** to inspect the original graph. Existing
case fragments still work. **Pause stars** freezes the decorative background.
Reduced-motion preferences start with a static sky.

- **Predict links** presents three specific questions per case. Enter
  probabilities before revealing the annotations. A no concerns an explicit
  proposition about the selected passage. Silence about an upstream fact
  leaves it open. For example, a question can cite older testimony without
  exposing the evidence behind the response. Each resolved answer contributes
  (probability − binary outcome)² to the mean Brier score. Unknowns contribute
  to neither numerator nor denominator. An empty resolved set gets no score.
- **Can the graph predict its own links?** ranks candidate inputs to a
  selected target. It ignores the edges of the selected case. In each other
  case, count each earlier entry paired with a target of the chosen type,
  excluding gaps. For each source type use (recorded pairs + 1) / (eligible
  pairs + 2). Candidates with equal values tie. This is a tiny, uncalibrated
  comparison using editorial ordering. Unlisted links are unverified.
  It cannot estimate hidden informants or real-world independence.
- **Make a forward prediction** exports a separate proposition, local UTC
  timestamp, 365-day window and your probability. Retain the file and later
  check for the specified dated public evidence. The app neither monitors
  releases nor authenticates the timestamp. Inaccessible or missing evidence
  stays unresolved. No prospective score is claimed.

The answers and complete atlas ship together. Prior knowledge, case selection
and editorial decisions can make the exercise easier. These examples cannot
establish out-of-sample predictive performance. For a genuine evaluation,
freeze candidate links, dates, observability and resolution rules before
opening new records. Record missing outcomes and disputed labels.

## Physics and asymmetric intelligence

**Physics** compares measured clock shifts, source requirements for a proposed
metric, apparent superluminal motion and a prospective discriminating test.
The idealized calculations use a weak, uniform field near Earth and the
difference in light arrival times for a distant moving emitter. Each example
links to the relevant literature. None attributes a mechanism to a UAP.

**Future AI** explores an asymmetry between what an agent can observe and
what its reviewer can inspect. Two positive reports may reuse a single
measurement. The synthetic likelihood model assumes exact relays, a sharing
decision independent of the signal, and conditionally independent readings
when separate. Changing that prior changes the posterior even though both
reports stay positive. These inputs are illustrative.

## Open the graph

Open [index.html](index.html) from a checkout with the other files in this
directory beside it. GitHub shows HTML source. To serve locally from the
repository root, run the following command and visit
<http://127.0.0.1:8000/parallax/>.

```sh
python3 -m http.server 8000 --bind 127.0.0.1 --directory playground
```

No packages, API keys, account or remote requests are needed to use the
graph. Opening a cited document takes you to the publisher's site.

1. Choose **Evidence atlas**, select a case and choose a node. Read the cited passage and its limits.
   Follow the input and downstream links in the inspector. Each selection
   has a fragment such as `#program/elizondo` for sharing on a static host.
2. Use **Upstream only** to isolate inputs to that selection. Switch to
   **List** for a text version. All controls work with a keyboard.
3. **Export case JSON** saves the entire selected case, even in filtered
   mode, with source links, locators and provenance. The broader agency
   assessment travels separately from the witness graph.

## Reading the cases

| Trail | What to compare |
| --- | --- |
| Retrieval program | Grusch's prepared and spoken accounts, Grothman's recap, Burchett's question and Elizondo's answer. The question cites Grusch. The evidence behind the answer is unresolved. |
| Biological material | Two publications report the same hearing answer. Neither passage supplies an independent specimen analysis. |
| KONA BLUE | The DHS proposal, termination decision and later cover letter address program status. AARO separately addresses whether materials were transferred. |
| Metal specimen | Oak Ridge measured a supplied sample. The lab could not verify its full custody history. AARO's agreement draws on the lab report. |

The source catalog, passage locators and case annotations live in
[records.js](records.js). Each node describes a claim, document, check,
reference or gap. The date on a card belongs to its **source**. Earlier
events can be described in later documents. A directed edge is
`[input, discussion, relation]`. Its endpoints carry the passages for
checking the relationship. An arrow can mark a question and answer, a
recap, two versions of a statement, or an input to an assessment. It
cannot by itself establish causal influence. Dashed edges touch an
unresolved detail. Unknown inputs can overlap, even across cases.

A source counter deduplicates document IDs among visible nodes. Multiple
passages in one transcript can describe different claims and two
publications can share a single underlying statement. Never use the
counter as a vote. These records lack complete, comparable verifier graphs
for the [topology diagnostic](../../skills/independent-review/TOPOLOGY.md).

## Contribute a correction or case

Supply the public URL, date, named passage, narrow claim and a limitation.
Describe which statement or artifact an edge refers to and why. Keep
counterevidence and distinguish an ordinary explanation from the event
being alleged. Do not infer a link from a shared employer, familiarity,
similar language or omission. Omit private details and do not identify
unnamed sources. No restricted material or uploads are needed.

Keep the payload strict JSON after the declaration in `records.js`.
Order inputs before their consumers for narrow screens. The desktop grid
uses columns 0–2 and rows 0–2 with fractional row positions. Check for
overlapping cards or arrows at desktop and phone widths.

```sh
python -m pytest tests/test_parallax.py tests/test_parallax_prediction.py -q
```

These tests check structure and selected relationships. They do not
authenticate the documents, verify testimony or establish completeness.
For a browser check, follow Burchett to Elizondo and enable the upstream
filter. Grothman's parallel recap should disappear while the gap about
Elizondo's basis stays visible. Switch views and export. All seven program
entries should be present in the export.

With Python Playwright and Chromium installed, run the optional
`python playground/parallax/check_browser.py` from the repository root.
Use `--chromium /path/to/chromium` for an existing browser executable.
The check exercises both layouts, keyboard selection, filters, exports,
local requests and fragment navigation.


The check for the new calculations uses Node.js. The optional browser
check also covers all replay rounds, reduced motion, the dated export
and the interactive physics and AI controls.

```yaml
provenance:
  author: codex-gpt-6
  requested_by: deep-prasad
  model_version: GPT-6 (Codex)
  date: "2026-12-26"
  limitation_origin: unknown
  notes: PARALLAX-002 is an educational tool with illustrative models. No study result or governance change.
```
