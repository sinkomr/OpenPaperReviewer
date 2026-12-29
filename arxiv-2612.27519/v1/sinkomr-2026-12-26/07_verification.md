# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

Records of all nine entries matched the registries (`verify_citations.py`). Abstracts of C-001, C-002, C-003, C-005 and C-009 were fetched again from OpenAlex and C-004's full text from arXiv. C-010 rests on the recorded quotation.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | Stolze et al. 2002 | metadata | could not open | | stays unverified; D-08 is Cannot Evaluate |
| C-007 | Leftheriotis et al. 2001 | metadata | could not open | | stays unverified; used only for D-08 and the record's author list |
| C-010 (one use) | JCGM 100:2008 | abstract | error | unsupported | the GUM does not cover valence standards; that part of methods Topic 2 is now marked unverified judgement |

Valid: C-001, C-002, C-003, C-004, C-005, C-009, and C-010 for uncertainty statements (7 sources).

No text addressed to a reviewer or an AI system was seen in the paper.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-03, D-06, I-1: valences with V-650 = 4.73 | 5.32, 5.42, 5.51, 5.62, 5.77; differences up to 0.48 | same | 6 − 1.27·ΔE/1.3 with ΔE = 0.70, 0.59, 0.50, 0.39, 0.23; minus v_RIXS = −0.36, −0.48, −0.36, −0.02 | yes |
| D-07 | Δv 0.60, 0.73 | same | 6.00 − 5.40; 4.73 − 4.00 | yes |
| D-07, C-02 to C-04: low-loss fractions | 0.184 to 0.015; WO2 0.239 | same, with the 5.00 eV point included | re-run on the recovered maps | yes (C-03 wording changed to ≤5 eV) |
| D-02: re-fit R2 and weights | 0.9968–0.9973; within 0.005 | R2 same; weights within 0.006 | `redo.py` | yes, to rounding |
| I-3: pair products | table | same | e.g. 0.075×0.89 = 0.067; 0.85×0.15 = 0.128; 0.125×0.875 = 0.109 | yes |
| I-3: one-coefficient prediction | 8.9, 9.1, 7.3, 2.1; rms 1.0 | same (rms 0.99; pair model 0.29) | `dig.py` | yes |
| E-04: coefficients at 1.2 eV | 135, 51, 26 | same | `dig.py` | yes |
| E-06: A-300 re-fit weight and c46 | 9%; 26 to 34 | 9.3%; 26.3, 33.8 | 2.87/0.109; `sens.py` | yes |
| E-07: model deviations | about 5–10% | As-dep −7%, V-400 +5% at 1.24 eV; As-dep +11% at 0.52 eV | read from Fig. 2a | yes |
| E-10 | 6.1 against 14.1 | same | (0.636×0.364)/0.109 × 2.87 = 6.1 | yes |
| Topic 3: admixture bound | about 0.09 | 0.091 | `redo.py` | yes |

The A-03 reflection near 23.1° was checked again on Fig. 1; it is about a quarter of the height of the 25.7° peak.

## 3. Quotations

All 37 claim texts were matched against the paper's text: 23 exact, 11 as words only, 3 not matched (A-02, B-03, D-06). The three, and the words-only texts of Major claims (B-02, D-05) and of E-06 and C-05, were compared by hand; the differences come from page and column breaks and symbols. The other words-only matches (A-01, D-03, D-04, E-05, E-07, E-09, G-01) were not all checked by hand. A quotation from C-004 in `04_references/ref_C004.md` was not verbatim and was replaced.

## 4. Consistency

`claims.json` was rebuilt from the registry and the blocks with `build_claims.py`. The synthesis table was updated to match; `validate_review.py` checks the three.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-03 | The strong lines are WO2; the paper itself reports 36% W6+-like weight for this film | no | severity lowered Major to Minor | Fig. 1; §IV B, p. 7. Vacuum annealing still forms WO2; the anchor problem is carried by B-03 and D-06 |
| B-02 | The separation of the reference powders is stated numerically | yes (the spectra are not shown) | none | — |
| B-03 | Anchors are declared as nominal and supported by the 1.3 eV reference separation | no | answered with evidence; confidence High to Medium | — |
| D-05 | Assumptions are stated, weights called approximate, W5+ tentative | no | answered: severity rests on the unstated metallic proxy and A-300 mixture | — |
| D-06 | Same as B-03 | no | answered with evidence; confidence High to Medium | — |
| D-07 | Offered only as a possible explanation; V-650 has less d-d weight than WO2 | no | answered; wording corrected | — |
| E-04 | Phenomenological; weights independent of optics; applied to polycrystalline films | partly | answered; confidence High to Medium | — |
| E-06 | Claimed only "Within this model" | no | verdict raised to Supported (was Partially Supported, Major) | Abstract; §V "applies to the present phenomenological model". As a statement about Eq. 11 with A-300's weights it holds |
| F-01 | N-650 sits 0.39 eV below A-400, both polycrystalline | no | answered; severity kept | — |
| F-02 | Claims only an association, consistent with the usual IVCT assignment | no | verdict raised to Supported (was Partially Supported, Major) | §V "supporting an association"; §I on IVCT. The alternative is a caveat and the further test optional |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-03 rated Major | Minor; removed from issue I-1 | group_A, synthesis, claims.json | A-03 | severity only |
| 2 | E-06 faulted a claim for limits it states | Supported; caveats kept as a minor point | group_E, synthesis, claims.json | E-06 | yes |
| 3 | F-02 faulted a hedged claim for an optional test | Supported; caveat kept as a minor point; issue I-4 now covers F-01 only | group_F, synthesis, claims.json | F-02 | yes |
| 4 | F-01 and I-4 said N-650's extra XRD lines are what re-oxidation would give, and offered a crystalline-structure shift without noting that A-400 is also crystalline | Both corrected | group_F, synthesis | F-01 | no |
| 5 | D-07 and I-2 called V-650's d-d signal the opposite of the delocalization signature without comparing it with WO2 | Narrowed | group_D, synthesis | D-07 | no |
| 6 | The paper's main support for the anchor (equal reference separation) was not answered | Added; the 4.73 anchor is labelled a sensitivity test | group_B, group_D, synthesis | B-03, D-06 | no |
| 7 | The stated cross-section assumption was not credited | Credited | group_D, synthesis | D-05 | no |
| 8 | C-010 cited for valence standards | Removed from that statement | 05_methods | none | no |
| 9 | Non-verbatim source quotation; unchecked source energies worded as checked | Fixed | ref_C004, ref_20 | none | no |
| 10 | "<5 eV" and "0.75 eV" slightly off | "≤5 eV", "0.8 eV" | group_C, group_E | C-03, E-11 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error for the statement it did not support.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-006 and C-007 (the XPS comparison, D-08, which is Cannot Evaluate). The energies the paper quotes from [20] (G-02) could not be checked beyond the abstract of C-001.
