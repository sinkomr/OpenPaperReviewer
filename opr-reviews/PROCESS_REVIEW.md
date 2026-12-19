# OpenPaperReviewer process review after 131 batch reviews

Date: 2026-12-14. Scope: the method (skill v0.1.0), not the papers. Every number below comes from the 132 paper-agent transcripts (131 reviews plus one paper skipped as non-experimental) and the 131 review folders in `opr-reviews/`, unless it is marked as an estimate.

Labels: **[data]** measured from transcripts or files; **[calc]** derived from data; **[est]** estimate or hypothesis, with its assumptions.

## 1. Cost per paper

**Answer: about $7.40 API-equivalent per review (median $7.32, 10–90% range $5.70–9.20), or about $7.80 including orchestration.** [calc]

Prices for Claude Opus 5.5: $4/MTok input, $20/MTok output, $0.20/MTok cache read (from the bundled Claude API reference, cached 2026-11-03). The cache-write price of $5/MTok assumes the standard 1.25x multiplier on input for 5-minute writes; it is not listed in that table. These runs were billed to a subscription with a 5-hour usage limit, not per token, so the figures are what the same work would cost on the API.

| Component (per paper) | Tokens | Cost | Share |
|---|---|---|---|
| Cache reads | 15.7M | $3.15 | 43% |
| Output (files, thinking, tool inputs) | 134k | $2.68 | 36% |
| Cache writes (5 min) | 316k | $1.58 | 21% |
| Uncached input | ~0 | ~$0 | 0% |
| **Total, paper agent** | | **$7.41** | |
| Orchestrator, amortised ($52 / 132) | | $0.40 | |

[data] Total for the batch: $978 for the paper agents plus $52 for the orchestrator, about $1,030. Median 78 model turns and 23 minutes per paper; average context per turn about 204k tokens. All 131 reviews ran on Opus 5.5 at effort `medium`, as recorded in `run.json`.

**Correction.** My earlier progress reports put each review at "about 260–360k tokens". That was the size of each agent's context at the end of the run, not the tokens billed. The billed volume is about 16M tokens per paper, nearly all of it cache reads. The dollar figure above is the one to use.

**Cost model.** [calc] Fitting cost against claim count over 131 reviews gives cost ≈ $3.37 + $0.093 × (number of claims), r = 0.51. Number of citations in the review does not predict cost (r = 0.06). So about $3.40 is fixed overhead per paper (reading the method, the paper and its figures, the checklist, citation checks, validation), and the rest grows with the number of claims.

**Cost by phase.** [calc] Turns are attributed to the next phase file the agent wrote. Phase 4 files were mostly written with shell commands, so their cost lands in Phase 5.

| Phase | $/paper | Share |
|---|---|---|
| 0 Intake and extraction (includes reading the paper and figures) | 1.95 | 26% |
| 1 Checklist and reference triage | 0.71 | 10% |
| 2 Claims registry | 0.63 | 8% |
| 3 Per-claim scrutiny | 1.50 | 20% |
| 4 + 5 Reference and methods deep-dives | 0.48 | 6% |
| 6 Synthesis | 0.27 | 4% |
| 7 Verification, `claims.json`, `citations.json`, validator fixes | 1.87 | 25% |

## 2. Where the work produces findings and where it does not

[data] Across 5,733 claims:

| Tier | Share of claims | Supported | Major or Critical |
|---|---|---|---|
| 1 | 49% | 68% | 58 of 2,815 (2%) |
| 2 | 48% | 30% | 1,044 of 2,774 (38%) |
| 3 | 3% | 3% | 131 of 144 (91%) |

Half the claims (tier 1: methods, plain observations) produce 5% of the serious findings, yet each gets a full scrutiny block. By claim type, interpretation and significance claims are 35% of claims and 63% of the Major and Critical findings.

[data] Phase 7 made 592 logged corrections (median 5 per review) but changed a verdict only 25 times in 131 reviews. Most corrections are bookkeeping: severity or headline flags (82), how citations are used (79), counts (42), numbers (41), quotes (41), reference details (28). Phase 7 ran in the same context that wrote the review, never in a fresh one, because the paper agents had no sub-agent tool.

[data] 131 of 132 runs failed the validator at least once; the median run called it 3 times. About 11% of each run's cost (median) came after the first validator call. Most failures came from the headline-severity rule: a headline claim that doesn't stand must be Critical, a Partially Supported one must be Major. Agents then adjusted the severity, the verdict or the headline flag after the fact, in both directions.

[calc] A crude script that normalises text (lowercase, letters and digits only) finds 69% of the 5,733 quoted claim texts verbatim in the arXiv text. The rest are mostly maths, ligatures and quotes that cross a line break. A script can therefore clear most quote checks and pass only the remainder to the model.

## 3. Were the technique cards and their index useful?

**Answer: keep the cards, cut the index overhead. They are cheap and they shape the checklist, but they are not where most serious findings come from, and I cannot show that they change verdicts without an ablation run.**

[data]
- Cost: agents read about 50k characters of cards and indexes per review (about 12k tokens). Kept in context for the rest of the run, that is roughly $0.15–0.20 per paper, about 2–3%. [calc]
- Use: median 6 technique cards and 45 checklist items per review (about 23 of them from the 7 core cards, the same in every review). 51 distinct technique cards were used. The most used were reproducibility-across-samples (82 reviews), model-fitting (73), transport (49), XRD (35) and thin-film growth (34).
- Gaps: 29 of 131 reviews said the paper's headline technique had no card (for example spin-charge interconversion devices, THz emission, muon studies of polymers).
- The indexes: the top-level `INDEX.md` was read about 96 times, `README.md` 37 times (it is written for card authors, not reviewers) and the 1,700-word condensed-matter `INDEX.md` 24 times. Those three files total about 3,700 words.
- Tracing findings back: of the 1,233 Major and Critical findings whose scrutiny block I could locate, 47% cite no checklist item at all. 33% cite an item from a technique card, and 12% cite only technique-card items. For Critical findings: 88 of 141 cite no item, 29 cite a technique-card item and 6 cite only technique-card items.

[est] Reading: most Critical findings come from the agent reasoning about the gap between a claim and its evidence (tier-2 and tier-3 interpretations), not from a technique checklist. The cards look most useful for Major findings on measurement practice: Hall offsets, thermometry, sample-to-sample reproducibility, fitting. The 12% that cite only card items is an upper bound on what the cards found that the agent would have missed. It is a bound, not a measurement, because the agent might have found the same issue without the card.

**Recommendations**
1. Replace the reviewer's path through `INDEX.md`, `README.md` and the field index with one compact table: card id, one line of `applies_when`, path. Keep `README.md` for card authors only.
2. Pre-print the 23 core-card items into Phase 1 with a script instead of having the model rewrite them each time.
3. Add cards for the techniques that came up without one in this batch (the list is in the 29 checklist files under "Techniques without a card").
4. To settle whether the cards earn their place, run an ablation: about 10 papers with and without technique cards, and compare Major and Critical findings.

## 4. What to cut or change to lower cost without losing quality

Ranked by estimated saving per paper. All savings are estimates [est], based on the phase costs and the cost model above, assuming the cut work doesn't need to be redone elsewhere.

| # | Change | Est. saving | Risk to quality |
|---|---|---|---|
| 1 | **Light track for tier-1 claims:** register them, give a verdict and one line, no four-way scrutiny unless a check fails. About 21 claims per paper × $0.093 × about 60% of that work removed | $1.0–1.5 (15–20%) | Low: tier 1 gave 2% of serious findings. Escalate any tier-1 claim that fails a check. |
| 2 | **Script the mechanical parts of Phase 7:** quote matching against the paper text, verdict counts, citation-id consistency, building `claims.json` from the scrutiny blocks. Keep the model for number re-checks and the defence pass | $0.8–1.2 | Low, and quote checks become more reliable |
| 3 | **Move the headline-severity rule upstream:** set severity when the verdict is given in Phase 3, and run the validator after each phase. This ends the late fix-up loop | $0.4–0.6 | Removes a source of post-hoc severity edits, which is a quality gain |
| 4 | **Shrink `00_extraction.md` to a page and figure map.** It is never posted and is 7% of what each review writes | $0.2–0.4 | Low |
| 5 | **Index and core-card overhead** (section 3) | $0.1–0.2 | None |
| 6 | **Model and effort:** Sonnet 5.5 costs half as much per token ($2/$10 per MTok, $0.10 cache read) | up to ~50% | **Unknown. Do not switch without an A/B run** on about 10 of these papers against the existing reviews |
| 7 | **Context hygiene:** read the paper by section rather than whole, and keep large outputs out of the main context | uncertain | Fresh-context sub-agents are not clearly cheaper: a cache write costs 25 times a cache read, and each fresh agent re-reads the paper. Measure before adopting |

Items 1–5 together: roughly $2.5–4 per paper, or 35–50%, which would bring a review to about $4–5. [est] The biggest uncertainty is item 1: whether light-tracking tier 1 also cuts the model's thinking, which can't be separated out in the output tokens.

**Keep:** the citation-record script and the claim-level structure. (The experimental-only check that skipped one paper for $0.27 was part of this batch's agent brief, not the skill, and should stay out of it.)

## 5. Other changes to the standard

- **Phase 7 independence.** The method assumes a fresh sub-agent. In this batch it never had one. Either make it a required, separate run (a second session with only the files), or say in the standard that a same-context check is allowed and is weaker.
- **Supplementary Information.** It was missing from arXiv for many papers, leaving 145+ claims as Cannot Evaluate in rounds 1–3 alone. Add a step that fetches the published version's SI when a DOI exists, and a flag for "decisive evidence is in the SI".
- **Figure reading.** Values read by eye from rendered pages carry no recorded uncertainty. Require a reading uncertainty on every value read off a figure, and allow a digitiser.
- **Retraction checks** should run on the review's own sources in Phase 4, not only on the paper's references.
- **Run record.** Take the date from the system clock. Record batch context properly (`prompt.md` said "batch of 10" in later rounds).
- **`--posting` check** fails by design on `00_extraction.md`. Exclude that file explicitly, or don't write it to the review folder at all.
- **Length.** A review is about 200k characters, about 55k tokens. Decide who reads what: the synthesis is the product, and the rest is the audit trail.

## 6. Questions worth asking next

1. **Reproducibility.** If the same paper is run twice, how often do the headline verdicts agree? This is the most important unknown, and it can be measured with about 10 repeat runs (about $75).
2. **Precision.** What fraction of Critical findings would a qualified person agree with? Checking 20 Critical findings by hand would calibrate the severity scale.
3. **Recall.** What do real referees find that this misses? Compare against papers with public referee reports (for example Nature Communications peer-review files, or SciPost).
4. **Model dependence.** Does the verdict distribution shift with the model or effort? This is the same A/B run as item 6 in section 4.
5. **Granularity.** Is 43 claims per paper the right number? Does tier 1 belong in the registry at all?
6. **"Partially Supported" as a catch-all.** It is 27% of all verdicts. Is it one category or several, such as overstated, untested alternative, or missing data?
7. **Severity drift.** How much of the Critical count exists because of the headline rule rather than the evidence?
8. **Audience and format.** Who is the review for (authors, referees, readers), and what is the shortest form that serves them?
9. **Selection.** These 131 papers were recent arXiv cond-mat listings, filtered by keyword and skewed toward superconductivity. Are the conclusions about the method specific to that mix?
10. **Cost ceiling.** What cost per paper would make routine use realistic, and which of the changes above get there?

## Method of this analysis

Token usage was read from each sub-agent transcript's per-message `usage` fields, de-duplicated by message id. Phase attribution assigns each turn's cost to the next phase file written. The card-to-finding trace matches `P-` item ids in each claim's scrutiny block against the item table in `01_checklist_and_references.md`. 577 of the 1,233 blocks cite no item, and blocks that couldn't be located were excluded. The quote check used crude normalisation, so 69% is a lower bound on how many claims a better script could clear.
