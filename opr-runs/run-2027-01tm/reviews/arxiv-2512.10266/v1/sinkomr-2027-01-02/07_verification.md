# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

Record lookup (verify_citations.py): 23 of 23 entries matched. One source mentioned in the review had no entry and was added (C-024). Supporting passages were searched for again in the downloaded arXiv texts behind the Critical and Major findings and the Contradicted verdicts.

No source has the result error or could not open. Valid: C-001 to C-024 (24 sources). C-001 was read as an abstract only and supports the formalism and supercell extrapolation, not the neutrality and phase-bound requirements; the B-02 sentence was narrowed to match.

Use of sources that was adjusted: C-004 (site occupancies now used in C-07), C-012 (no longer counts against A-02 or C-11), C-018 (growth method not stated; ref. [51] now "Supports in part").

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-05, I-2: Δμ_Te | 2.3-3.0 meV | 2.3-3.0 meV | ln[(400/401)/(25/26)] = 0.0368; × 63.2 and 80.4 meV | yes |
| D-05, I-2: Δμ_Zr | -12 to -15 meV | -11.7 to -14.8 meV | -5 × Δμ_Te | yes |
| D-05: Zr_i change | about 20 % | 17 % | 1 - exp(-5 × 0.0368) | corrected |
| D-05: neutral Te vacancy change | about 7 % | 4 % | 1 - exp(-0.0368) | no, corrected |
| D-05: Zr formation-energy span | 2.7 eV | 2.7 eV | 2.45 - (-0.25), Fig. 2d | yes |
| C-07: vacancies per cell | lowest about 0.2 | 0.20, 0.25, 0.33 | density × 813 Å^3 | yes |
| C-07: ratio to STM | roughly 40 (lowest cell, which is WTI) | 48-64 for the STI cells (50-77 over both STM values) | 0.25 and 0.33 / 5.2e-3 (or 4.5e-3) | replaced by "50-65", for the flux value |
| C-07: X-ray vacancies per cell | not in review | CVT 0.31 (Te2), 0.21 (Te3); flux 0.06, 0.04 | (1 - occupancy) × 8 sites | added |
| C-06: gap closure | -0.47 to -0.8 % | -0.47 % and -0.78 % | lines through (-1.0, 0.057), (-0.7, 0.025) and (0, 0.058), (0.5, 0.095) | yes |
| D-03, I-1: ratios | 6.2, 9.7, 15.0, 19.6, 18.4 | 6.1, 9.6, 14.9, 19.6, 18.3 | read from Fig. 4d | yes, within ±0.3 |
| C-06: density-scaled strain | 0.44 %, 0.36 % | 0.45 %, 0.36 % | 0.595 × 3/4, × 3/5 | yes |

## 3. Quotations

All 31 claim texts were matched with build_claims.py against paper.txt: 23 exact, 7 as words only, 1 not found (B-05). Against paper_raw.txt a few more fail (B-03, C-05, D-08). The unmatched ones contain defect symbols or superscripts; those were compared by eye with the layout text. None of the failures belongs to a Critical finding or a Contradicted verdict other than B-06, whose caption text is as printed.

## 4. Consistency

claims.json was rebuilt from the registry and blocks; the synthesis table was updated for C-06, C-08, C-11 and D-01. No other difference.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-04 | The paper predicted a rise in resistance on Te-richer growth (p. 6, Fig. 4b) and saw it | yes: the rise has several untested causes and measures neither defects nor topology | none; "Blocked by D-05" removed, as it fails on its own | — |
| D-10 | The strategy (high flux ratio, then doping or strain) is a recipe others can follow | yes: no sample's state or reproducibility is shown | none | — |
| D-02 | The sentence is about normalized curves, which do rise up to 1:300 | yes | none | — |
| D-03 | A saturating trend within crystal scatter; the guide line shows it | yes: the text says monotonic, and no scatter is given | none | — |
| D-05 | Fig. 4a gives positive formation energies when Te-rich; the ratio may act through growth temperature | yes (I-2) | answered with evidence (saturated-melt argument) | — |
| B-02 | STM work supports Zr donors; full diagram is in the SI | partly | added the STM support; verdict unchanged | — |
| C-04 | HSE is the better functional and gives WTI | yes: no invariants, and PBE differs | none | — |
| C-06 | Fig. 3c computes the densest cell as STI and Fig. 3b the ideal cell as WTI | no | severity lowered, Major to Minor | Fig. 3b,c and p. 5: both end points are computed, so "increasing density drives STI" stands in the model; only the threshold is unlocated |
| C-07 | Bulk deficiencies as large as the calculated densities are reported | no | text corrected; verdict and severity unchanged (headline, Partially Supported) | — |
| C-08 | High total density can come from compressive neutral defects while Zr_i dominates the charge | no | verdict lowered, Contradicted to Unsupported; severity unchanged | pp. 5-6 ("overall defect density dictates the resulting topological phase") with Fig. 3a (Te_i1, Zr_Tez compress a): a single-defect Zr_i cell does not test this |
| C-09 | A qualitative unifying scheme | yes | "Blocked by C-08" removed, as it fails without it | — |
| C-11 (Minor, checked because its basis was weak) | p. 5 speaks of the bulk gap; the 100 meV value is a surface monolayer | no | verdict raised to Supported | p. 5, "the measured bulk gap is substantially smaller than theoretical predictions"; all bulk values opened are below 58 meV |
| D-01 (Contradicted) | The authors grew S74 themselves; the caption discloses the earlier publication | no | verdict raised to Supported | Fig. 4 caption and ref. [55]: the claim says "we synthesized", not "for this study" |

B-06 and D-03 (Contradicted) were rechecked against Figs. 1b, 1d, 2c and 4c,d and stand.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-01 treated reuse of the authors' earlier crystal as contradicting "we synthesized" | Supported | group_D, synthesis, methods checklist, claims | D-01 | yes |
| 2 | C-11 counted a surface-monolayer gap against a bulk-gap claim | Supported | group_C, synthesis, claims, citations | C-11 | yes |
| 3 | C-08 called the claim contradicted by a single-defect cell | Unsupported | group_C, synthesis, claims | C-08, C-09 | yes |
| 4 | C-06 did not use the computed STI cell of Fig. 3c | Severity Minor, block rewritten | group_C, synthesis, claims | C-06 | severity |
| 5 | C-07 compared densities only with a surface STM count of another vacancy site | Added bulk X-ray values and corrected the ratio | group_C, methods, synthesis, citations, ref_44 | C-07 | no |
| 6 | Vacancy and Zr_i percentage changes misstated; initial melt treated as growth melt | Recomputed, caveat added | group_D, synthesis | D-05 | no |
| 7 | D-05 and B-02 omitted parts of the STM paper that bear on them | Added | group_B, group_D, synthesis | B-02, D-05 | no |
| 8 | A-02 counted [43] as not stating its category | Removed that point | group_A, synthesis, citations | A-02 | no |
| 9 | Ref. [36] was said to have a wrong article number, on a record with different co-authors | Now "not found"; C-024 added | 01, synthesis, citations | none | no |
| 10 | [51] listed as fully supporting a flux-sample statement | "Supports in part" | ref_51, group_D, synthesis, citations | D-06 | no |
| 11 | Synthesis named the review's own estimate as the single main reason, ahead of the Critical issue | Summary reordered | synthesis | D-04 | no |
| 12 | Synthesis mentioned a thesis known only from a search summary | Removed | synthesis | none | no |
| 13 | Appendix B grouped C-003 to C-023 in one row | One row per source | synthesis | none | no |
| 14 | B-06 given no stoichiometry check | Added (two orange and one blue Te per Zr) | group_B | B-06 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none among the sources the review relies on. Many of the paper's own background references were only record-checked or not checked; no finding rests on them. Ref. [36] of the paper was not found.
