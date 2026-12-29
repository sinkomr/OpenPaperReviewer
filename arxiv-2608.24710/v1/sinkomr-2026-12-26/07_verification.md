# Verification log

Done in a fresh context: yes (a separate agent that had the phase files and the paper, not the reasoning that produced them)
Web access: yes

## 1. Sources

List of every outside source in phases 1 to 6 against `citations.json`: C-001 to C-012 cover all sources the review relies on. Other paper references named in the phase files ([42]-[44], [49]-[55], [57]-[62], [64]) appear only as the paper's own citations or in the triage record check; no finding rests on them. Two places described an unopened reference in the review's own voice ([49] in B-05, [54] in C-03) and were reworded.

Records: `verify_citations.py` reports 12 matches of 12. Sources were re-read from the copies of the earlier phases; quotations match the source text for C-001 to C-008, C-010 and C-012 by text match, and C-011 by eye.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Hilse et al. 2024 | metadata | could not open | — | stays unverified; D-01 and D-02 stay Cannot Evaluate |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-010, C-011, C-012 (11 sources). Three statements attached to valid sources were wrong and are corrected in section 6 (C-005, C-008, C-012).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| F-02, 40 K, sample 1 (a, b) | 15±1, 30±1 Ω/□ | 14.6, 29.3 | 600 dpi crop, pixel position against the axis | yes |
| F-02, 40 K, sample 2 (a, c) | 12±1, 25±1 Ω/□ | 11.5, 24.5 | same | yes |
| F-02 ratios | 2.0 | 2.0, 2.1 | 29.3/14.6; 24.5/11.5 | yes |
| F-03, 300 K | 33, 30 Ω/□; about 1/30 of 929 | 33, 30; 1/28 to 1/31 | 929/33, 929/30 | yes |
| Zero resistance, sample 2 (F-01, F-04, F-09) | 22±1 K | about 23-24 K | departure from zero in panels a and c, log axis | corrected to 23±1 K |
| F-09, [46] | 21 K zero (3.5 GPa), 37 K onset (4.15 GPa) | same | abstract of arXiv:0903.2594v2 (body: 3.60 GPa) | yes |
| F-10, PLD preprint | 7-25 nm, zero 13-19 K, no post-anneal | same | Table 1 of arXiv:2203.04534v3 | yes |
| A-02, SI preparation | 980 °C air; 120 °C 1 h; 600 °C 2 h UHV | same | SI text | yes; page numbers corrected to p. 21-22 |
| C-03 | K ≈ 0.92 for 7.63 nm | 0.920 | 7.63 / (0.15406/(0.018762 × 0.99011)) | yes |
| B-06 slopes | 1.86, 0.36, 0.70; 0.32, 0.89 | same | differences in Table 1 | yes |
| E-01 | 9.7×10^21 cm^-3; 0.9 cm²/Vs | 9.7×10^21; 0.90 | n_s/7.7 nm; 1/(q n_s Rs) | yes |
| D-03 | Fe:Se 1.08 to 0.92 | 1.083 to 0.923 | (2-x)/x at x = 0.96, 1.04 | yes |

## 3. Quotations

All 42 claim texts were matched against the paper's text: 38 exact, 2 as words only (D-01, F-09), 2 not found (E-01, F-01). The four were checked by hand and agree with the paper; the differences are superscripts, symbols and line breaks. The "(390, 24)" legend entry of Fig. 2b was confirmed on a 300 dpi crop.

## 4. Consistency

`claims.json` was built from the registry and the blocks with `build_claims.py`; the synthesis appendix was updated for the six claims changed below. The validator's result is the check on the remaining agreement.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-02 (Contradicted, Major) | "Preparation" means chemical termination treatment | partly | none | — (p. 4 lists in situ thermal preparation as part of requirement (a), and it was done) |
| G-01 (Major) | Thermal anneals are routine, not "careful" pre-treatment | yes, in I-1 | none | — (SI calls the clean terraced surface crucial; only the etch is removed) |
| G-03 (Major) | The specific-termination requirement was circumvented | yes | none | — (the in situ thermal step of requirement (a) was performed) |
| G-06 (Major) | The claim is that fine-tuning is not required, which success without it shows | no | verdict raised to Supported, severity removed | p. 5 and Fig. S2 (mixed termination, no etch), p. 11 (nothing done after growth); the claim is one of non-necessity and two films superconducted |
| B-08 (Major) | Optimum is by morphology and stoichiometry, with a stated need for more work | no | severity lowered to Minor | p. 14 (optimisation "solely in terms of surface morphology and stoichiometry"), p. 10 hedge; "best of those tested" leaves conclusions standing |
| D-01 (Major) | The method is published in [56]; the film's superconductivity is measured directly | no | severity lowered to Minor | p. 12, Fig. 4 and the abstract (guides named are morphology and structure); no conclusion depends on the value of x |
| D-03 (Contradicted, Major) | x = 1.00±0.04 includes Fe-rich values | no | verdict changed to Unsupported; severity lowered to Minor | p. 10 gives the range itself; p. 12-14 conclusions rest on measured transport |
| F-02 (Contradicted, Major) | A scale factor does not move Tc | yes | severity lowered to Minor | p. 12-13 (Tc and field results), p. 14 (no conclusion uses a resistance value); verdict unchanged |
| F-03 (Major) | Metallic behaviour and transition are what is used | yes | severity lowered to Minor | p. 12 and p. 14, as above |
| F-09 (Contradicted, Major) | The plot shows 23 K, above the 21 K maximum; not repeated in the abstract | no | answered with evidence | — (2 K is not "well above"; onset about 30 K is below 37 K) |
| F-10 (Contradicted, Major) | PLD and a different substrate recipe are not "growth conditions" of MBE | partly | answered with evidence | — (the sentence is not limited to MBE; the PLD films were not post-annealed) |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | G-06 lowered for an untested tolerance the claim does not assert | Supported | group_G, synthesis | G-06 | yes |
| 2 | D-03 called Contradicted although the range allows Fe-rich | Unsupported, Minor | group_D, synthesis | D-03 | yes |
| 3 | Severity above what the rubric's test gives | B-08, D-01, F-02, F-03 to Minor; old issues I-2, I-4, I-5 moved to section 4 | group_B, group_D, group_F, synthesis | B-08, D-01, F-02, F-03 | severity only |
| 4 | [45] said to contradict the comparison, but its zero resistance is 13.5 K and onset 27 K | Supports in part; F-09 basis is [46] | ref_45, group_F, synthesis, citations | F-09 | no |
| 5 | Zero resistance of sample 2 read as 22±1 K | 23±1 K | extraction, group_F, synthesis | F-01, F-04, F-09 | no |
| 6 | PLD preparation described as a "short" vacuum anneal; water rinse omitted | 2 h at 500 °C, water rinse | group_A, synthesis | A-02 | no |
| 7 | Implied that [C-012] shows FeTe superconducting at values "below 20 K" without saying what it shows | Downturn near 3 K in air-exposed FeTe | methods, synthesis, citations | F-01 | no |
| 8 | SI pages given as p. 22-23 (and 23-24) | p. 21-22 (and 22-23) | extraction, scrutiny, methods, synthesis | several | no |
| 9 | [49] and [54] described without being opened | Attributed to the paper's citation | group_B, group_C | B-05, C-03 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error. No source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-009 (Hilse et al. 2024, the paper's [56]): the composition method and ratio window behind D-01, D-02, D-03 and B-08. No Contradicted verdict and no Major finding rests on it.
