# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| — | none | — | — | — | — |

Valid: C-001 to C-009 (9 sources). The record lookup matched all nine (for C-007 the title differs only in markup). C-002 (abstract) and C-009 (arXiv v1 full text) were reopened; C-003 to C-006 abstracts were reread through OpenAlex. For C-005 the recorded quotation did not cover the statement in C-01 (the 1070 cm-1 relaxed state); the abstract does, and the quotation was replaced.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-05 pressures from quoted set | 0.04 and 10.1 GPa | 0.04 and 10.11 GPa | third-order Birch-Murnaghan at 318.65 and 230.6 Å³ | yes |
| A-05 refit | V0 344, K0 13, K′ 7.0 | 344.2, 12.9, 6.97; r.m.s. 0.25 | least squares, eight points | yes |
| A-05, quoted K0 and K′ with free V0 | not considered | V0 355.5, r.m.s. 0.27 | least squares in V0 only | changes severity |
| D-04 ratios of squared moments | about 600, 70, 130 | 603, 70, 131 | (39.3/1.6)², (39.3/4.7)², (30.9/2.7)² | yes |
| D-05 ratio | about 6 | 6.2 | (19.2/7.72)² | yes |
| Fig. 4f readings | 1.3, 1.25, 0.9, 0.5, 0.76, 0.51, 0.62 | same within 0.03 | 400 dpi crop | yes |
| Fig. 4e against Fig. 4f | not considered | area 10.0/7.2 ≈ 1.16; Fig. 4f 0.56 | thick-line trace of embedded image, 1.1 baseline subtracted | new discrepancy |
| Fig. 5 values | NICS, ΔG, moments | as stated | 400 dpi render | yes |
| Methods topic 6 moment jumps | factors 2-8 | about 2 to 25 | adjacent ratios in Fig. 5f | no, corrected |
| A-04 compressions | 7.5, 16.3, 6.5 % | 7.5, 16.3, 6.5 % | from the Fig. 2 table with b = 3.0898 | yes |
| Methods topic 1 overlap | 69.8 % | 69.8 % | 25.14/36.0 | yes |
| Methods topic 4 photon rate | 3 × 10⁻³ per s | 3.3 × 10⁻³ | 1.3 × 10⁻²¹ W / 4.0 × 10⁻¹⁹ J | yes |
| D-02 bond-error estimate | 4 and 9 kcal/mol | 4.2 and 9.5 | 30 × 0.5 × 700 × δ² | yes |

## 3. Quotations

All 47 claim texts were matched against the paper's text: 44 exactly, A-03 and D-05 as words only, F-06 not matched because of a line-break hyphen in "excimer-related". All three were checked by hand and are verbatim.

## 4. Consistency

claims.json was rebuilt from the blocks after the corrections; no differences remain. Appendix A of the synthesis was updated to match.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| F-06 (was Critical) | Vibronic structure is lost and a broad red-shifted band appears at short d; the body only claims possible excimer-like states | no | verdict lowered to Partially Supported; severity to Major | Fig. 4e right panel; Sec. 2.3, p. 13: a narrower form stands |
| A-05 | The same K0 and K′ fit the data if V0 is about 355 Å³ | no | severity lowered to Minor | Fig. 2b and inset table; p. 4: "relatively soft" and the 27.6 % volume drop hold without the fit |
| C-06 | The 475 nm peak visibly disappears and the CIE coordinates shift | yes | none | — |
| C-09 | Fig. 4e shows stronger emission at 10.0 than at 7.2 GPa | no | answered with evidence: the panels disagree | — |
| D-01 | Values are flat from 1 to 19.5 GPa, as stated | partly | verdict lowered to Partially Supported; severity to Minor | Fig. 5c; only the ambient step is in doubt and no emission conclusion rests on it alone |
| D-02 | The values are reported as computed | yes | none | — |
| D-04 | Emission at 1.0 GPa is strong, as stated | no | verdict lowered from Contradicted to Unsupported | Fig. 4e, 4f: the literal statement holds, the correspondence does not |
| D-05 | The interval overlaps the second enhancement, and Fig. 4e rises | no | verdict lowered to Unsupported | p. 13 "Above 8.0 GPa, a second PIEE"; Fig. 4e |
| D-06 | Moments above 5 GPa are lower than at 4.1 GPa | partly | verdict lowered to Partially Supported | Fig. 5f |
| D-07 | The paper says only "help rationalize" | yes | none | — |
| F-01 | A correlation is a relationship | yes | none | — |
| F-02 | The FE peak weakens at the transition | yes | none | — |
| F-03 | "Associated with" claims only co-occurrence | yes | none | — |
| F-04 | The attribution is tentative, and a Raman band hints at distortion below diffraction resolution | no | verdict lowered to Unsupported | p. 6 "within the resolution"; absence of resolved distortion does not contradict |
| F-05 | Raman is more sensitive than diffraction | no | verdict lowered to Unsupported | p. 6-7 |
| F-08 | Planar molecules with large optical changes show deformation is not alone | yes | none | — |
| F-09 | Transition and bending are separated in pressure | partly | severity lowered to Minor | Sec. 3, p. 14, second sentence, and Fig. 5a: the distinction it states holds |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | EoS finding did not test whether V0 alone is wrong | V0 identified as inconsistent; Minor | group_A, synthesis, methods | A-05, A-06, E-04 | A-06 Unsupported to Partially Supported |
| 2 | Fig. 4e and 4f disagreement missed | added | group_C, group_D, synthesis, methods | C-09, D-05 | no for C-09 |
| 3 | F-06 rated Critical; described as one band moving from 4.7 GPa | loss of vibronic structure recorded; Major | group_F, synthesis | F-06 | Unsupported to Partially Supported |
| 4 | Contradicted used where the data do not oppose the literal claim | relowered as in the defence table | group_D, group_F, synthesis | D-04, D-05, D-06, F-04, F-05 | yes |
| 5 | D-01 ignored the flat values above 1 GPa | narrowed | group_D, synthesis | D-01 | Unsupported to Partially Supported |
| 6 | F-09 severity duplicated F-01 | Minor | group_F, synthesis | F-09 | no |
| 7 | Moment jumps given as factors 2-8 | about 2-25 | methods | D-04 | no |
| 8 | C-005 quotation did not cover the statement | replaced | citations.json | C-01 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: all (every entry in citations.json is confirmed; several only at abstract level).
Sources still unverified: none among the cited entries. Limits that remain: the THF quantum yield in ref. 34 (C-006, abstract only) and the recollected solution yield near 0.2 (C-02, Minor, Low confidence); whether ref. 33 (C-004, abstract only) mentions the 850 cm-1 band (B-03, context only). No Critical finding and no Contradicted verdict rests on an unverified source.
