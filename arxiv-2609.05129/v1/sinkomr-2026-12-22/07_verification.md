# Verification log

Done in a fresh context: yes (a separate agent that had the phase files and the review folder, not the reasoning behind them)
Web access: yes

## 1. Sources

Records for all 12 entries matched (`verify_citations.py`: 12 matches). Abstracts of all 12 were fetched again from OpenAlex; Watson et al. [C-005] was checked in full text (arXiv:2210.00447). Refs 2 and 36, whose year discrepancies the review reports, were looked up again in OpenAlex and agree with the review.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Loudon 1964 | abstract | error | unsupported | abstract does not say that frequency and self-energy are polarization independent; C-02, C-03, D-04, F-03, P-8 and I-2 reworded to rest on the paper's SI Sec. IV; status corrected |
| C-002 | Balkanski et al. 1983 | abstract | could not open (the formula) | — | removed from E-05's basis; formula marked as reviewer knowledge; status unverified |
| C-006 | Fleming et al. 1990 | abstract | error | unsupported | G-02 named defects as a source of incommensurability; the abstract says they inhibit the transition; reworded, status corrected |

Valid: C-003, C-004, C-005, C-007, C-008, C-009, C-010, C-011, C-012 (9 sources). C-012's quotation was extended to include the value the review quotes. The full text of ref. [39] is closed access, so what F-02 says of it rests on its abstract.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| F-01, N3 | 4.2 ± 0.6 | 4.21 ± 0.60 | 10.44/2.48; relative errors 0.515/10.44 and 0.33/2.48 in quadrature | yes |
| F-01, N6 | 2.9 ± 0.7 | 2.85 ± 0.69 | 5.25/1.84; 0.648/5.25 and 0.385/1.84 | yes |
| F-04, N3 | 3.0 ± 1.4 | 2.96 ± 1.42 | 0.29/0.098; 0.046/0.098 and 0.03/0.29 | yes |
| F-04, other modes | 0.64, 1.32, 1.21, 1.31 | 0.64, 1.32, 1.21, 1.31 | 0.54/0.839, 1.83/1.388, 1.74/1.440, 6.72/5.137 | yes |
| A-06 | 15.6; 2.3 | 15.6; 2.27 | 82/(0.08617×61); 41/(0.08617×210) | yes |
| E-05, N3 at 300 K | 56.35; printed form 57.1 | 56.35; 57.10 | n = 6.64, tanh(ħω0/4kT) = 0.070 | yes |
| E-05, N6 at 300 K | 75.9; printed form 80.5 | 75.92; 80.48 | n = 4.44, tanh term 0.53 | yes |
| E-05, N14 width | 3.8 | 3.81 | 1.594 + 1.241×1.79 | yes |
| F-03, 4 K (Figs. 7a, S4d) | 48.0, 57.9 | 47.9, 58.0 | read from the images; fit formula gives 47.94 (HO), 58.09 (VO) | yes |
| F-03, 300 K | "near 56.5 in both" | 56.4 HO, 57.1 VO | read from the images | no; corrected |
| F-03, range of disagreement | "below about 100 K" | 3.6 cm^-1 at 100 K, about 2 at 150 K | read from the images | no; corrected |

## 3. Quotations

All 36 claim texts were matched by `build_claims.py` against the paper's flowed text: 30 exact, 1 as words only (B-03), 5 not found (A-01, A-06, B-01, E-02, E-05). The five and B-03 were compared by hand; the differences are a line-break hyphen (A-01), equation and symbol layout (A-06, B-01, E-05) and interleaved reference superscripts (E-02). The short paper quotations in the Major and Critical blocks were checked against the text.

## 4. Consistency

After the changes below, `claims.json` was rebuilt from the registry and blocks, and the synthesis table carries the same verdicts, severities and confidences (`validate_review.py`). Counts: 8 Supported, 10 Partially Supported, 11 Unsupported, 7 Contradicted; 6 Critical, 10 Major, 12 Minor.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| F-01 (Critical) | N3 is only 1.3 standard errors below five; "about three to four times" survives | partly | answered with evidence: N6 is about 3 standard errors below five, and neither mode's HO and VO traces agree | — |
| F-03 (Critical) | N6 gives an independent HO/VO comparison; the N3 difference may be a lineshape choice | no | answered with evidence: N6 traces differ by about 2 cm^-1 at 100 K; a model difference makes the two λ unlike | — |
| F-04 (Critical) | the threefold value refers to N3; other modes are modestly larger in VO | yes (N3 is compromised, N6 goes the other way, the rest within errors) | none | — |
| B-05 (Critical) | Ta–Se states lie at the Fermi level and Ta2–Se carries the unstable weight | yes: neither is a coupling calculation | none | — |
| G-01 (Critical) | ARPES finds no nesting at q and phonons respond to the CDW, so a lattice role survives | yes: a lattice role is not shown to be primary | none | — |
| G-02 (Critical) | the claim is hedged ("suggests", "possible role") | no | answered: the Conclusion and end of Sec. 2.6 drop the hedge | — |
| C-02 (was Critical) | the needle axis fixes b, so the spectra's axes do not depend on the intensity marker | no | severity lowered to Major; verdict unchanged | Sec. 2.1 (needle growth along b) and Fig. 4 insets: the headline statements about b and c have an independent axis reference, so none falls with the marker; the marker claim still needs correction |
| F-05 (was Major) | the HO N3 rise is mostly complete below 60 K, VO turns over, and the λ fit does not use T_CDW | no | severity lowered to Minor; verdict unchanged | Fig. 7a (48 to 55 of 56.5 cm^-1 by 60 K), Fig. S4d and the fit equation of Sec. 2.6: correcting the description and dashed lines leaves every conclusion as it was |
| F-08 (Major) | Fano fits follow the data from 4 to 300 K | partly | answered with evidence: the HO 3.5 K fit itself has a second component (labelled N2, about 45 cm^-1) under N3 | — |
| F-02 (Major) | ref. [39] may report comparable λ in the same units | partly | wording limited to the abstracts; the paper quotes no benchmark | — |
| A-05 (Major) | the sentence says "plausible origin" | yes: the Conclusion states the channels as identified | none | — |
| A-07 (Major) | the same paragraph already cites ARPES, which finds no nesting at q | yes: possible nesting at 2q means "insufficient" does not follow | none | — |
| B-02 (Major) | the zone-boundary instability at 0.5 is close to 0.483 | yes: Γ is as unstable and the grid cannot resolve 0.48 | none | — |
| B-03 (Major) | the instability is stated within the harmonic approximation | yes | none | — |
| D-04 (Major) | 14 against 5 new modes is a measured anisotropy | yes: tensor elements also set it | none | — |
| E-02 (Major) | the departures set in at the transition | yes: lattice distortion and folding also do | none | — |
| E-04 (Major) | the three signatures together go beyond any one | yes: all follow from a CDW of any origin | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-02 rated Critical although no headline claim rests on the marker | Major; reply added; issue moved to 3.2, issues renumbered, settling tests reordered | group_C, group_D, synthesis | C-02, D-04 | no (severity) |
| 2 | F-05 rated Major | Minor; moved to minor points | group_F, synthesis | F-05 | no (severity) |
| 3 | C-001 cited for more than its abstract says | reworded; status corrected | group_C, group_D, group_F, checklist, synthesis, citations | C-02, C-03, D-04, F-03 | no |
| 4 | E-05 listed an unverified source in its basis | removed; formula marked unverified | group_E, synthesis, citations | E-05 | no |
| 5 | C-006 wording on defects | corrected | group_G, citations, synthesis table | G-02 | no |
| 6 | 300 K values and temperature range of the N3 disagreement | corrected | group_F, synthesis | F-03 | no |
| 7 | N6 and lineshape replies unanswered | added | group_F, synthesis | F-01, F-03, F-08 | no |

Final sweep: after corrections, a search of the phase files for C-001, C-002 and C-006 found no remaining statement that goes beyond what was read, apart from the decay-law form, which is marked unverified.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-002 (Balkanski et al.): the standard form of the three-phonon decay law, used in E-05's literature note, checklist item P-10 and methods Topic 3. No verdict or severity rests on it. The benchmarks for P-12 are reviewer judgement with no source. Ref. [39] was read as an abstract only.
