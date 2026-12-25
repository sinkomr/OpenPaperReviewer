# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source had a citation error and none was unreachable.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| (none) | | | | | |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008 (8 sources). Records matched by DOI or arXiv id with `verify_citations.py`; the C-005 title differs only in markup. C-007 has a corrigendum (doi:10.1038/srep42831), opened: thermal-expansion legends only. C-005 and C-008 were read as abstracts. The E-08 verdict built on C-006 was too strong (see section 6); the citation itself is correct.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-04, I-5 | ΔVoc ≈ 3 mV max, ≈ 1 mV step | 3.2 mV; 1.0 mV | 28.4 mV × ln 1.12; 28.4 × [ln(0.676/0.63) − ln(0.735/0.71)] | yes |
| I-1 | curves differ by 5 % at 320 K | 5.3 % | 0.897/0.852 | yes |
| E-01 | slow run 20 times longer; 140 and 7 min | 20; 140, 7 | 2/0.1; 14 K / rate | yes |
| D-05, I-3 | 0.0017 mW/mg expected at 0.05 K/min | 0.0017 | 0.10 × 0.05/3 | yes |
| D-05 (old) | such a signal is comparable to the baseline, so absence is expected | no | 0.0017 mW/mg ≈ 9 image pixels (5130 px per mW/mg); 0.05 K/min trace departs from a quadratic by 0.35 px rms, 1.3 px max; with a scaled 3 K/min peak injected, max 4.6–7 px | **no** |
| D-08, I-4 | 5.4, 3.1 and ≤0.07 J/g | 5.3, 3.0, ≤0.06 J/g | trapezoidal integration of the digitised Fig. 4f traces | yes |
| D-08 | ratio about 77 (Fig. 4f) against 3.4 (Fig. 4h) | 77; 3.4 | 5.4/0.07; 0.62/0.18 | yes |
| D-09 | 1.2 K at 0.05 K/s ≈ 25 s | 24 s | 1.2 K / (3 K per 60 s) | yes |
| C-01, A-03 | fitted ratio 5.4; MD 2.71 | 5.4 | 35.1/6.5 | yes |
| I-7 | ξ∥/ξ⊥ 1.1–1.4 | 1.13–1.40 | 23.7/21; 40.2/28.7 (Fig. 3f) | yes |

## 3. Quotations

All 45 claim texts were matched against `paper.txt` with `build_claims.py`: 33 exact, 7 as words only (B-03, B-04, B-06, C-05, D-02, D-03, E-01) and 5 not found (A-07, C-01, C-03, C-04, D-09). The five not found, and the Major and Critical ones among the rest, were compared by hand: they are verbatim apart from symbols, line breaks and marked omissions. Source quotations were matched against the opened texts.

## 4. Consistency

`claims.json` was built from the registry and the blocks; `build_claims.py` reports no problem. The synthesis appendix was updated for every changed row. Source access in Appendix B was behind what was reached for C-001 and C-004 (abstract; now full text). Three blocks (B-08, C-06, D-07) had no Basis line; one was added to each.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-01 (Critical) | Stable signal, no laser damage at 1 kHz, field-integrated, focus corrected; the step is larger in the slow run | in part | answered with evidence: those controls act within a run, and each run had a freshly cleaved surface | — |
| A-03 | MD gives all compositions; [14] gives bromide lengths | yes | none | — |
| B-01 | MD independently verifies the QEDS-strength trend (p. 5) | yes | none | — |
| B-05 | Single-crystal maps show one average phase (Fig. 3a–d) | in part | answered in the block; the powder explanation stays unshown | — |
| D-01 | Quench and FAPbI3 results show history dependence | yes | none (Major, a narrower form stands) | — |
| D-02 | The labels are a typo | yes: temperatures still differ | none; Methods point added on which compound the panels show | — |
| D-03 | Slow cooling changes the transition itself | yes: DSC at 0.01 K/min still peaks at 329.8 K | none | — |
| D-05 | A rate-scaled peak would be visible in so smooth a trace | no; the review argued the opposite | verdict raised to Partially Supported; severity kept, as suppression still needs evidence | Fig. 4c: no departure from a smooth line in the 0.05 K/min trace, so "no peak seen" stands |
| D-08 | Both panels show ΔH rising with rate | no | verdict changed to Unsupported: direction not contradicted | Fig. 4f, 4h |
| D-09 | Rate dependence of Tpeak and ΔH | yes (lag, baseline, tail) | none | — |
| E-03 | The step is visibly larger in the slow run | yes: one run each | none | — |
| E-04 | Films or faster ramps may give more | yes: not shown | confidence lowered to Medium ("highly" is a judgement) | — |
| E-05 | Abstract hedges with "may" | yes: "establishes" is unhedged | none | — |
| E-06 | IEC rates lie inside the studied range (p. 13) | yes | none | — |
| F-01 | History-dependent lattice is a new instability | yes | none | — |
| A-06 (was Major) | An aside, not used in conclusions | no | severity lowered to Minor | p. 3; abstract and Conclusions do not rest on it |
| B-03 (was Major) | A side sentence; B-02 does not need it | no | severity lowered to Minor | p. 8; Conclusions (p. 12) state only that the halide sets dynamic disorder, so nothing else changes |
| B-04 (was Major) | "All compositions" is the Br–I series; R-point rods show planar correlations | no: the review used MAPbBr1.5Cl1.5, outside the series | verdict raised to Supported | Fig. 1b (elongated R spots and streaks, including both mixtures), Fig. 3a; p. 8 |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-05 and I-3 said rate scaling alone predicts an invisible peak | rewritten; the peak should have been visible; remaining gaps listed | group_D, 06 | D-05 | Unsupported → Partially Supported (Major; confidence High → Medium) |
| 2 | B-04 tested a composition outside the series and ignored the rods in Fig. 1b | block rewritten; I-7 narrowed | group_B, 06 | B-04 | Partially Supported Major → Supported |
| 3 | B-03 severity did not meet the Major test | Minor; moved to section 4 | group_B, 06 | B-03 | severity only |
| 4 | A-06 severity did not meet the Major test | Minor; moved to section 4 | group_A, 06 | A-06 | severity only |
| 5 | D-08 "Contradicted" although both panels show growth | Unsupported | group_D, 06 | D-08 | yes |
| 6 | E-08 "Contradicted" on absence from a source; supplement not read | Unsupported, Medium; limit stated | group_E, ref_49, 06 | E-08 | yes |
| 7 | F-02 "Contradicted" although the text refers the curvature to Supp. Sec. 11 | Partially Supported, Medium | group_F, 06 | F-02 | yes |
| 8 | A-04 confidence High for marginal band placements; E-04 High for a judgement | Medium | group_A, group_E, 06 | A-04, E-04 | no |
| 9 | E-01 omitted the stated cleaving before each measurement and the stability statement | added | group_E, 06 | E-01 | no |
| 10 | D-02 missed that Methods assign the 102 K data to FAPbI3 (as does [37]) | added as something to confirm; no duplication is asserted | group_D, ref_37, 06 | D-02 | no |

Final sweep: no source is marked as an error, so none remains in use in that state.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none of the eight cited sources. C-005 and C-008 were read as abstracts only; references of the paper that the review does not cite (for example [4], [42], [48]) were not opened and no finding rests on them.
