# Comparison report: Opus 5.5 vs Sonnet 5.5, and Sonnet without technique cards

Ten papers from the batch were reviewed again by Sonnet 5.5 twice: once with the full OpenPaperReviewer v0.1.0 method (commit e9d91da), and once with every technique and claim card removed. A blinded judge then matched every Major and Critical finding across the three reviews of each paper. All three are AI reviews; none of the findings has been checked by a person.

Labels: **[data]** counted from the review files or transcripts; **[calc]** computed from those counts; **[est]** an estimate with stated assumptions; **[spec]** interpretation.

## 1. Answer first

- **[data] Sonnet with the full method caught more, at half the cost.** Of 170 distinct Major or Critical issues across the 10 papers, Opus raised 114 (67%), Sonnet full 139 (82%) and Sonnet without cards 132 (78%) at Major or Critical. 92 issues were raised by all three. Opus raised only one issue that neither Sonnet run mentioned at all. Mean cost per paper: Opus $7.87, Sonnet full $3.90, Sonnet without cards $3.10.
- **[spec] "Caught more" is not yet "better".** Sonnet rates more claims Major or Critical (148 against Opus's 117 over the same papers). A reviewer that inflates severity gains "raised" issues in this union-based count. Where the arms disagreed on a fact, the judge's check against the paper text favoured Sonnet's reading more often than Opus's (section 6), which points to real catches rather than inflation, but precision can only be settled by a person checking a sample of findings.
- **[data] Critical calls agree poorly.** 53 issues were rated Critical by at least one arm, and all three agreed on Critical for only 20 of them. Opus rated 16 issues Critical that both Sonnet runs held at Major or lower. Five issues were Critical in one or two arms and missing entirely from another.
- **[data] Removing the technique cards cost a little and saved 20%.** Sonnet without cards raised 7 fewer issues (132 against 139): it lost 25 and gained 18. Most losses were downgrades to Minor rather than complete misses (20 of 25). 12 of the 25 trace to a technique-card item in the full run.
- **[spec] The card effect may be within run-to-run noise.** Losing 25 and gaining 18 is close to symmetric, which is what two runs of the same method might also look like. Without repeat runs of the same arm, the card effect cannot be separated from that noise.

## 2. Selection

Papers ranked by the Opus review's score, 3 × Critical + 2 × Contradicted + Unsupported, with the five non-experimental papers excluded.

| Group | arXiv | Paper | Opus rank | Opus Crit / Major |
|---|---|---|---|---|
| 5 worst | 2612.16445 | Rashba splitting at the SrTaO₃/SrTiO₃ interface | 1 | 9 / 5 |
| | 2610.36482 | Nano-Nb Josephson arrays in a Cu matrix | 2 | 5 / 7 |
| | 2609.13568 | Disorder-driven transport in ZrN films | 3 | 5 / 10 |
| | 2611.28395 | Magneto-structural criticality (XPCS) | 4 | 6 / 13 |
| | 2612.07675 | Anisotropic magnetotransport and optics | 5 | 6 / 7 |
| In between | 2612.06949 | Light-induced Tc changes in YBCO films | 12 | 4 / 9 |
| | 2611.17882 | Moiré flat-band superconductor | 22 | 4 / 7 |
| | 2610.38966 | Superconductivity and magnetism under pressure | 40 | 2 / 8 |
| | 2612.13087 | Anomalous-Nernst THz emission from Mn₃Ga | 69 | 0 / 9 |
| Cleanest | 2611.04815 | Josephson STM of a cuprate | 131 of 131 | 0 / 1 |

The selection is weighted toward papers Opus found badly flawed, as asked. Any conclusion about how the arms behave on clean papers rests on one or two papers.

## 3. Method and isolation

- **Sandboxes.** Each Sonnet arm had its own folder holding a copy of the skill taken from commit e9d91da, fresh copies of the PDFs, and separate work and output folders. No earlier review, note or summary was in either sandbox.
- **Fresh agents.** Each paper agent was a new Sonnet 5.5 agent (model ID confirmed in every transcript), not a copy of the coordinating conversation, so it inherited none of the earlier results.
- **Briefs.** `brief_sonnet_full.md` and `brief_sonnet_nocards.md` forbid reading outside the sandbox, any git command, GitHub, and any search for existing reviews of the paper.
- **Audit.** The shell starts in the repository folder and could not be moved into the sandbox, so every tool call of every agent was scanned afterwards by `audit.py` for paths outside the sandbox, the other arm's folder, git, GitHub, and the names of the earlier result files. **[data] All 20 runs passed with 0 flagged calls.** Minor deviations that did not reach earlier results: one agent wrote and deleted a file in `/tmp`; one listed the parent `out/` and `work/` folders of its own arm (it saw only folder names); one tried to list them and was refused; one kept scripts in its arm's parent `work/` folder; one looked up the journal version's Crossref record without reading it; one recorded its effort level as "none exposed".
- **The ablation.** In the no-cards copy, every technique and claim card and the card authors' `README.md` were removed. `INDEX.md` and Phase 1 step 2 were changed to say that no technique cards are installed. The 7 core cards and the rest of the method were kept, including the rule that a headline technique without a card gets up to five ad hoc checklist items written by the model. So the ablation tests curated cards against the model's own checklist knowledge, not against no technique checks at all.
- **Blinded matching.** One judge agent per paper received the three reviews' claims, verdicts, severities and summaries under random labels X, Y and Z (`judge/keymap.json`, drawn with `SystemRandom`). It listed every distinct issue that any review rated Major or Critical. For each review it recorded whether the review raised the issue at Major or Critical, raised it only at Minor or no severity, or did not raise it. Where reviews disagreed on a fact, it checked the paper's text. Labels were removed only after all 10 matches were frozen (`judge/agg.json`).
- **The Opus baseline** is the original batch review, not a sandboxed rerun. It ran under the batch brief, with access to the repository, and a few brief details changed between rounds. No sign of leakage into it is possible (it came first), but the conditions are not identical.

## 4. Cost

**[calc]** From the per-message token counts in each transcript, at API list prices (Opus $4 / $20 / $0.20 per million input / output / cache-read tokens; Sonnet $2 / $10 / $0.10; cache writes assumed at 1.25 × input).

| Paper | Opus | Sonnet full | Sonnet no-cards |
|---|---|---|---|
| 2612.16445 | $8.79 | $3.64 | $3.44 |
| 2610.36482 | $8.47 | $4.17 | $3.22 |
| 2609.13568 | $6.17 | $2.68 | $3.47 |
| 2611.28395 | $9.84 | $4.76 | $3.33 |
| 2612.07675 | $10.08 | $5.19 | $4.12 |
| 2612.06949 | $6.13 | $2.67 | $2.06 |
| 2611.17882 | $7.42 | $4.02 | $2.27 |
| 2610.38966 | $7.55 | $4.20 | $3.49 |
| 2612.13087 | $8.07 | $4.25 | $3.24 |
| 2611.04815 | $6.16 | $3.42 | $2.37 |
| **Mean** | **$7.87** | **$3.90** | **$3.10** |

- Sonnet costs about half of Opus, which matches the 2:1 price ratio; the token volume per review is similar.
- Removing the cards saved about $0.80 per paper (20%). The Sonnet no-cards runs took about 57 turns on average against about 75 with cards. **[spec]** The saving is more than the cost of reading the cards; most of it seems to come from working through fewer checklist items.
- **Correction to `PROCESS_REVIEW.md`:** I estimated there that the cards cost 2–3% of a review, counting only the tokens spent reading them. That was wrong by an order of magnitude: the measured difference is about 20%.

## 5. What each arm found

### 5.1 Overall

| | Opus | Sonnet full | Sonnet no-cards |
|---|---|---|---|
| Claims registered | 444 | 449 | 417 |
| Claims rated Major or Critical | 117 | 148 | 136 |
| Issues raised at Major or Critical (of 170) | 114 (67%) | 139 (82%) | 132 (78%) |
| Raised only at Minor or no severity | 41 | 24 | 29 |
| Not raised at all | 15 | 7 | 9 |
| Issues rated Critical | 40 | 31 | 30 |

Who raised each of the 170 issues at Major or Critical:

| Raised by | Issues |
|---|---|
| All three | 92 |
| Both Sonnet runs only | 22 |
| Sonnet full only | 21 |
| Sonnet no-cards only | 13 |
| Opus only | 13 |
| Opus and Sonnet no-cards | 5 |
| Opus and Sonnet full | 4 |

An issue raised by only one arm was usually still mentioned by the others at a lower severity. Counting only issues that the other two arms did not mention at all: Opus 1, Sonnet full 1, Sonnet no-cards 3.

Issue kinds: overclaim or interpretation 76, missing control or alternative 32, measurement practice 20, missing data or SI 13, statistics or replication 13, numerical inconsistency 12, citation or prior work 3, other 1. The judge's match confidence was high for 110, medium for 56 and low for 4.

### 5.2 Per paper

| Paper | Issues | Raised: Opus / Sonnet full / no-cards | Absent: Opus / Sonnet full / no-cards |
|---|---|---|---|
| 2612.16445 | 20 | 15 / 17 / 14 | 2 / 1 / 2 |
| 2610.36482 | 18 | 12 / 18 / 13 | 1 / 0 / 3 |
| 2609.13568 | 20 | 15 / 16 / 13 | 1 / 1 / 2 |
| 2611.28395 | 24 | 17 / 17 / 21 | 2 / 1 / 2 |
| 2612.07675 | 16 | 11 / 14 / 13 | 2 / 0 / 0 |
| 2612.06949 | 22 | 15 / 16 / 17 | 4 / 1 / 0 |
| 2611.17882 | 21 | 11 / 19 / 19 | 1 / 0 / 0 |
| 2610.38966 | 12 | 10 / 10 / 9 | 0 / 0 / 0 |
| 2612.13087 | 9 | 7 / 6 / 7 | 1 / 1 / 0 |
| 2611.04815 | 8 | 1 / 6 / 6 | 1 / 2 / 0 |

The cleanest paper by the Opus review (2611.04815, one Major) got six Major findings from each Sonnet run. Section 6 shows that at least two of those rest on what the paper text actually says. The paper-by-paper list of all 170 issues is in `ISSUE_TABLES.md`.

### 5.3 Critical findings

**[data]** 53 issues were rated Critical by at least one arm.

| Rated Critical by | Issues |
|---|---|
| All three | 20 |
| Opus only | 16 |
| Sonnet full only | 5 |
| Sonnet no-cards only | 4 |
| Both Sonnet runs only | 4 |
| Opus and Sonnet full | 2 |
| Opus and Sonnet no-cards | 2 |

- Every arm raised almost all of the 53 at Major or above: Opus 50, Sonnet full 51, Sonnet no-cards 49. The disagreement is mainly about Critical against Major, not about whether the problem exists.
- **[spec]** Opus is the most willing to call something Critical: 16 issues are Critical only in Opus, where both Sonnet runs said Major. Part of this is likely the after-the-fact severity changes driven by the validator's headline rule, which were common in the Opus runs (section 7).
- Five Critical issues were missing entirely from one arm:
  - 2609.13568: the choice between Mott and Efros–Shklovskii hopping made by eye (Sonnet full Critical, no-cards Major, absent from Opus, which rated that claim Supported).
  - 2610.36482: the 24 Oe oscillation period read off the model curve, and the quantum-interference attribution resting on two incompatible pictures (both Critical in Opus and Sonnet full, absent without cards; both trace to technique-card items).
  - 2610.36482: the title's promise of a study of quantum fluctuations with no fluctuation-sensitive measurement (Critical in both Sonnet runs, absent from Opus).
  - 2611.28395: the octahedral distortions "structurally locked" to the canting (Sonnet full Critical, Opus Major, absent without cards).

## 6. Factual disagreements, checked against the paper text

The judge recorded 24 disagreements and checked each against `paper.txt`. Most (about 17) are severity disputes in which all arms read the paper the same way. The ones that turn on a fact:

| Paper | Disagreement | What the text supports |
|---|---|---|
| 2610.36482 | Period of sin(ζH) for the printed ζ ≈ 0.065 | 2π/ζ ≈ 97 Oe, as both Sonnet runs say. Opus's 23 Oe can't be reproduced from the printed ζ. |
| 2612.07675 | Whether the C4 zero crossing is a sign change | Eq. 2 has a free phase φ4, so C4 → −C4 with φ4 → φ4 + π fits equally well. The Sonnet runs' "not robust" reading holds; Opus had accepted it. |
| 2612.16445 | Whether the hole-like sign of the extra Hall channel is measured | It is set as a fit input (Sec. III.B), as both Sonnet runs say. Opus's physical argument against same-sign carriers may still be right but rests on the curve shape, which the text alone can't confirm. |
| 2612.16445 | Whether 100–300 K conduction is film-dominated | The thickness trend and the SI carrier densities are in tension with film-dominated conduction even at 300 K, as Opus says. Sonnet no-cards accepted it. |
| 2609.13568 | Whether Fig. 1 shows sheet resistance rising with nitrogen flow | Fig. 1 plots normalized R_T/R_90K, so it can't show an absolute increase, as Opus says. Both Sonnet runs accepted the claim. |
| 2609.13568 | What "over four orders of magnitude" refers to | T0, not R. Sonnet full's reading was wrong on this point, though its other objections stand. |
| 2611.17882 | The ~6.8 kΩ plateau near h/4e² | The value is shown; the bosonic interpretation in the next clause is asserted without a test. The Sonnet runs' Unsupported holds for the interpretation; Opus's Supported covered only the number. |
| 2611.04815 | Assigned Cu and O positions; d-wave pattern "reproduced" | The text gives no procedure for the assignment and no quantitative comparison or alternative pairing state, as the Sonnet runs say. Opus noted the same and rated it Supported. |

**[spec]** On the facts that could be settled from text, Sonnet's reading held in five cases and Opus's in two, with one case going against Sonnet full alone. That is too few to rank the models, but it argues against the idea that the extra Sonnet findings are mostly noise. Several other disputes turn on figure readings, which the judge couldn't check because it had text only.

## 7. Process observations from the new runs

- **Tier-1 claims.** **[data]** 25 of the 170 issues rest on a tier-1 claim (methods, plain observations) in at least one arm. Issues raised *only* through tier-1 claims: Opus 7, Sonnet full 9, Sonnet no-cards 2, none of them Critical. The issues tied to tier-1 claims are mostly numerical inconsistencies and measurement-practice problems: SEM grain statistics that don't add up, field values quoted to five figures, an uncalibrated micro-Hall sensor, a g2 baseline fixed at 1 when the data don't decay to it.
- **Phase 7.** **[data]** The Phase 7 logs list 64 corrections in the Sonnet full runs and 50 in the no-cards runs (54 in the Opus reviews of the same papers). Verdicts changed in 3 and 2 of them. The corrections are mainly re-read figure values, wrong constants, wrong recalled DOIs and count fixes.
- **Validator.** **[data]** 7 of 10 runs in each Sonnet arm failed the validator at least once before passing, against 131 of 132 Opus runs in the batch. The Phase 7 logs of 2 Sonnet full and 3 no-cards runs mention a change prompted by the validator or the headline rule, fewer than in the Opus runs.
- **`00_extraction.md`.** Later phase files refer to it about nine times across the 20 runs, mostly as the source of figure values read from rendered pages.
- **Technique cards.** 63 of Sonnet full's 139 raised issues cite a technique-card item in their scrutiny (Opus: 74 of 114). That share overstates the cards' value: without cards, the same issue was usually found anyway through the core cards or the ad hoc items.

## 8. Caveats

1. **One run per arm.** Nothing here measures run-to-run variation, which may be as large as the differences reported. The ablation difference in particular (25 lost, 18 gained) is of the size noise could produce.
2. **"Raised" is not "correct".** The count rewards an arm for raising more issues, including ones a person would reject. Precision is unmeasured.
3. **The union of issues favours the arm that rates more things Major.** Sonnet rates more claims Major or Critical than Opus, which inflates its "raised" share relative to its real recall.
4. **The judge had text only.** Disputes that depend on reading a figure were left unresolved.
5. **One judge run per paper**, by a single model. Matching was blinded, but a different judge could split or merge issues differently. 4 of the 170 matches are low confidence.
6. **The Opus baseline** ran earlier, outside a sandbox, under a slightly different brief, and was not designed as a controlled arm.
7. **The selection** is weighted toward papers with many problems and doesn't represent the batch.
8. **No person has checked any finding.**

## 9. What this changes in the recommendations of `PROCESS_REVIEW.md`

| # | Recommendation | Verdict | Why |
|---|---|---|---|
| 1 | Light pass for tier-1 claims | **Change** | 7–9 Major issues per arm rest only on tier-1 claims, about 1 per paper, mostly numerical or measurement problems. The earlier "2% of serious findings" undercounted them. Keep the light pass, but it must still recompute numbers and check units and internal consistency, escalating on any failure. Expected saving falls to about $0.5–1.0 per Opus review. |
| 2 | Script the mechanical parts of Phase 7 | **Stand by** | 3 and 2 verdict changes in 10 runs per Sonnet arm. But many corrections are re-read figure values, which must stay model work; script quotes, counts, ID consistency and `claims.json`. |
| 3 | Headline-severity rule in Phase 3 | **Stand by** | Still cheap. The quality case is weaker than claimed: Sonnet made fewer rule-driven changes, so the after-the-fact problem is partly an Opus habit. It may also explain Opus's 16 Critical-only ratings. |
| 4 | Shrink `00_extraction.md` | **Stand by, modified** | Later phases use it as the record of figure readings. Keep the figure and table values with their page, cut the text transcription. |
| 5a | One compact card index | **Stand by** | Cheap, no quality risk. |
| 5b | Print the core-card items by script | **Stand by** | Same. |
| 5c | Write cards for techniques without one | **Change: hold** | Removing all technique cards lost 7 of 139 raised issues, mostly to Minor, and saved 20%. That is within plausible run-to-run noise. Measure the card effect with repeat runs before writing more cards. |
| new | Sonnet 5.5 as the default model | **Candidate** | Half the cost and at least comparable recall here. Decide after a person checks a sample of findings for precision. |

## 10. Files

- `sonnet-full/`, `sonnet-nocards/`: the 20 Sonnet reviews.
- `ISSUE_TABLES.md`: all 170 matched issues, paper by paper, generated by `make_issue_tables.py`.
- `judge/`: the judge brief, the 10 blinded match files, the label key, and the unblinded `agg.json`.
- `brief_sonnet_full.md`, `brief_sonnet_nocards.md`: the briefs given to the paper agents.
- `audit.py`: the isolation audit.
- `queue.tsv`: the 10 papers.
