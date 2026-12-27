# Blind grading: Sonnet 5.5 high vs Sonnet 5.5 medium on OPR 0.2.3, five worst papers

## Answer

High effort was better on 4 of 5 papers, and the fifth was a tie. Every margin was small or modest. Medium effort cost 42% less, $4.48 against $7.76 per paper.

Medium did not lose by missing problems: it flagged every real Major or Critical problem somewhere in its review. It lost on severity. It rated 6 real Major problems as Minor, against 3 for high, and rated 4 of the 8 real Critical problems as Major, while high rated all 8 Critical. Both efforts were accurate: almost none of the Major and Critical issues either raised was invalid.

## Design

- **Reviews compared.** For each of the five papers: the Sonnet 5.5 high-effort review from run-2026-12s and the Sonnet 5.5 medium-effort rerun (`../`). Both used OPR 0.2.3 at commit 1fbbf50.
- **Grader.** One Fable 5.2 sub-agent (`claude-fable-5-2`, medium effort) per paper, given the paper (PDF and text, with figures rendered on request) and both reviews' claim lists as A and B. It was told only that they were "two runs of the same method with different settings". The brief is `grader_brief.md`, unchanged from the v0.1 vs v0.2.3 grading apart from that sentence.
- **Blinding.** The label each effort got was random for each paper; high was A for two papers and B for three. A was always listed first in the bundle, which removes the order cue the earlier grading had. The key is `key.json`.
- **What the grader did.** It matched Major and Critical issues across the two reviews. It judged each issue against the paper (valid, valid but overstated, partly valid, not valid, cannot determine) and gave its own severity. Then it chose the report an editor should rely on. The grades are in `grades/`, and `scripts/score.py` scores them.

## Results [data]

| | High | Medium |
|---|---|---|
| Cost per paper (mean) | $7.76 | $4.48 |
| Issues raised at Major or Critical | 64 | 57 |
| Of those, valid / partly valid / overstated (hold up) | 63 (98%) | 57 (100%) |
| Of those, strictly valid | 57 (89%) | 51 (89%) |
| Raised at Major+ but really Minor or not a problem | 9 | 5 |
| Real Major+ problems raised at Major+ (recall) | 55 of 58 (95%) | 52 of 58 (90%) |
| Real Major+ problems flagged at any severity | 57 of 58 (98%) | 58 of 58 (100%) |
| Real Critical problems rated Critical | 8 of 8 | 4 of 8 |
| Critical ratings given (confirmed by grader) | 11 (8) | 5 (4) |
| Better report | 4 | 0 (1 tie) |

58 problems were judged real at Major or Critical, out of 71 that either review raised at Major or Critical.

### By paper

| Row | Paper | Better | High: raised, hold, recall | Medium: raised, hold, recall | Grader's reason, shortened |
|---|---|---|---|---|---|
| S0083 | TMD hot carriers | High | 17, 17, 15/15 | 16, 16, 14/15 | Same decisive failures; high also catches the Klemens-channel error and rates the title claim Critical |
| S0145 | CoFeAl films | Tie | 12, 11, 9/10 | 9, 9, 9/10 | Same core flaws; medium better calibrated and alone caught the DFT step contradiction; high alone flags the missing U-robustness data, but over-rates 4 Criticals |
| S0048 | CrPS4 | High | 13, 13, 10/11 | 9, 9, 9/11 | Same headline verdicts; high catches two Major flaws medium rated Minor, at the cost of three over-rated minor points |
| S0052 | Magnon/SAW | High | 8, 8, 7/7 | 8, 8, 7/7 | Same 8 issues, no false positives; high correctly rates the failed harmonic test and the energy-transfer claim Critical |
| S0102 | Ba3LnRu2O9 μSR | High | 14, 14, 14/15 | 15, 15, 13/15 | Near-identical issues; high rates the thousand-fold Redfield inconsistency Critical and gets two physics points right |

### Critical ratings [data]

| High | Medium | Grader | Issues |
|---|---|---|---|
| Critical | Critical | Critical | 4 |
| Critical | Major | Critical | 4 |
| Critical | Major | Major | 3 |
| Major | Critical | Major | 1 |

- Of high effort's 11 Critical ratings, 8 were right and 3 should have been Major.
- Medium kept 4 of those 8 real Criticals at Critical and downgraded the other 4 to Major, wrongly. It downgraded 3 to Major correctly.
- My unblinded hand-matching found that medium "downgraded 9 Criticals". The grading splits those 9: 3 downgrades were right, 4 were wrong, and 2 involved issues the grader matched differently.

### What each effort missed [data]

Every miss but one was a problem the review raised and rated Minor ("raised lower"). The exception is one high-effort miss, which never raised the problem at all.

| Missed by | Row | Problem (grader's wording, shortened) | Effort's rating |
|---|---|---|---|
| Medium | S0083 | A ~1 THz acoustic-optical gap does not by itself close the Klemens decay channel | Minor |
| Medium | S0145 | DFT+U robustness to U is asserted with no data, for a magnetic-state transition | Minor |
| Medium | S0048 | Fig. S5 contradicts "only CrS6 modes change at T*" | Minor |
| Medium | S0048 | The Huang–Rhys S compares unlike bands from overlapping fits with no uncertainties | Minor |
| Medium | S0102 | The Gd A1/A2 ≈ 0.5 does not match the 1/3 : 2/3 static-powder split it is read as | Minor |
| Medium | S0102 | A missing ZF oscillation at a pulsed source cannot show a broad field distribution (rated valid but overstated) | Minor |
| High | S0145 | The DFT "inverted strain response" is a step at the zero-strain reference, not a graded dependence | Minor |
| High | S0048 | The heterostructure linewidth "deviation from T*" comes from the anharmonic fit baseline | Minor |
| High | S0102 | Hloc at 50 and 60 K is taken to show short-range correlations above TN | Not raised |

## How much weight this carries [spec]

- **Five papers, chosen as the worst.** They were picked because their high-effort reviews scored worst, so these are papers with many real problems. On papers with fewer real problems, the severity gap may matter less, or it may matter more, since a single wrong Minor rating could hide the only Major problem. Five papers are too few to say which.
- **Not significant.** A two-sided sign test gives p ≈ 0.13 for 4 wins and 0 losses. The direction is consistent, and the gap is modest on every paper.
- **One grader, no person.** One Fable 5.2 grader per paper, with no check by a person. The graders didn't have the supplements, and one issue (S0145, Fig. S9) couldn't be judged.
- **No repeat runs.** An earlier repeat test at one setting showed shifts of a few issues per paper between runs. The recall gap here is 3 issues over 5 papers, which is within that noise. The Critical gap (8 of 8 against 4 of 8) is the clearer difference.

## What it means for cost [spec]

- **Medium effort would meet the $5 target.** Readers who look only at Major and Critical findings would lose about one real Major problem per paper (rated Minor), and would see half the real Critical problems labelled Major. The text of every problem is still in the review.
- **The losses are cheap to aim at.** Every one of medium effort's misses is a severity rating, not a missed problem. Two variants would target that and could be tested on these five papers:
  - **Hybrid:** medium effort for Phases 0–6, high effort for the Phase 7 sub-agent, which already re-rates every Critical and Major finding. On its own this would not catch the Major-to-Minor errors, because Phase 7 re-rates only Major and Critical findings.
  - **A severity re-check of Minor findings on headline claims in Phase 7.** You declined this for the high-effort run. Under medium effort, all of the misses are this kind of error.
