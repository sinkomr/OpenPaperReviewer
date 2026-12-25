# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

Record lookup (`verify_citations.py`): 18 of 18 records match. Recorded quotations were compared with the saved source texts and abstracts; C-003 (two-column text) was checked on the page image of Fig. 1.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-007 | ref. 27, Yang et al., Symmetry 2022 | abstract | error (reference text also held ref. 28) | other | merged text removed from C-007 and ref_27.md; source stays unverified |
| C-008 | ref. 39, Patel et al. | abstract | could not open (full text) | — | E-09 stays Cannot Evaluate |
| C-009 | ref. 38, Hu et al. | abstract | could not open (plotted values) | — | stays unverified |
| C-010 | ref. 8, Baeumer et al. | metadata | could not open | — | stays unverified |
| C-013 | McCrory et al. 2013 | abstract | error | unsupported | statements narrowed to surface area, activity, stability |
| C-014 | Wei et al. 2019 | abstract | error (in part) | unsupported | "reference calibration" narrowed |

Valid: C-001 (supporting quotation replaced with one bearing on Table I), C-002, C-003, C-004, C-005, C-006, C-011, C-012, C-015, C-016, C-017, C-018 (12 sources).

C-011: the source states 5 nm NdNiO3 films for the study it cites as its ref. 44, with a tensile limit of +2.49 % that matches the plotted ref. 24 point.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-02, strains with 3.814 Å | -0.63/+1.42/+2.39 % | same | (3.79, 3.868, 3.905 − 3.814)/3.814 | yes |
| A-02, "-0.39/+1.75/+2.72 correspond to 3.80 Å" | all three | tensile only | (3.79−3.8015)/3.8015 = −0.30 %; −0.39 needs LAO ≈ 3.787 Å | partly; wording corrected |
| A-02, Table I means | 3.814, 3.801 | same | 19.070/5; 19.007/5 | yes |
| D-02, pre-edge area 527.7-531 eV (LSAT, STO; LAO = 1) | 1.08, 1.05 | 1.10-1.15, 1.04-1.09 | colour digitisation of pg. 22, three baselines | no; corrected |
| D-02, intensity 527.7-529 eV | not given | 1.31-1.43 | same digitisation | added |
| E-03 | 7 %, 23 % | 6.6 %, 22.7 % | (487−457)/457; (630−487)/630 | yes |
| E-01 | 5-7×; 3.5× at cycle 5 | 5.2-7.0; 3.4-3.6 | 470/90, 630/90; 457/135, 487/135 | yes |
| F-02, fringe-spacing ratios | 0.88, 0.71 | 0.88, 0.73 | 0.80/0.91; 0.80/1.1 (±0.08° covers 0.65) | no; corrected |
| E-05, Ni2+ fractions | 6, 12, 20 % | same | 1 − (valence − 2) for 2.94, 2.88, 2.80 | yes |
| B-03/E-04, resistivity ratios | about 8, 7 | 8.1, 6.8 | 8.5/1.05; 8.5/1.25 | yes |

## 3. Quotations

All 38 claim texts were matched by script: 31 exact, 2 as words only (A-05, B-03), 5 not found (A-06, B-04, D-03, D-04, D-05). The five were compared by hand with the text; the differences are line-break hyphens and the vacancy symbol. The p. 12 wording quoted under I-4 and E-06 matches.

## 4. Consistency

`claims.json` was rebuilt from the blocks after all changes; the script reports no problems. The synthesis table was updated to match.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-05 (was Critical) | The sentence is hedged ("suggest"); the 4f shift is shown; the RP model brings f and p/d energies together; the body says the states "may modify" Ni-O interactions; no conclusion on activity or stability rests on hybridization alone | no (RP model not addressed) | verdict Unsupported → Partially Supported; severity Critical → Major | Fig. 3b,c (shift and, in 3c, approach in energy); p. 8 ("may modify Ni–O electronic interactions"); p. 12 (activity "cannot be attributed to the RE 4f-state shifts alone"). The sentence survives as a calculated shift that may change coupling; enhanced hybridization remains unshown |
| D-02 | A shift of the pre-edge to lower energy is itself an increase in low-energy unoccupied states | no | verdict lowered to Supported; severity Major → none | Fig. 3a, O K panel, and p. 7: intensity below 529 eV is about 1.3-1.4 times LAO. The claim makes no statement about total integrated weight |
| D-04 | The claim is only that calculations suggest a shift; the paper says it is modest and at low U | partly | verdict lowered to Supported; severity Major → none | Fig. 3b, S7 (shift); p. 12 ("relatively modest"); Fig. S9 caption (U below typical). Under the rubric a limitation the paper states is at most Minor; no size is claimed |
| E-03 | The claim reports what was measured on these films, and LSAT is highest at cycles 1 and 5 | partly | verdict lowered to Supported; severity Major → none | Fig. 4b, S10, p. 9. The inference to a best strain is a separate claim (E-04), which keeps the finding |
| E-04 | First-cycle gap is 34 %; STO is far more resistive | partly | none; reply added to block | — |
| A-07 | DFT (Fig. 2d), valence trend and LaNiO3 literature agree | partly | none; reply added | — |
| A-08 | STEM shows more pronounced defects on STO; valence agrees | yes (block, I-2) | none | — |
| E-06 | Substrate is the variable; paper states that individual contributions are not separated (pp. 9, 12) | partly | severity kept (abstract includes the unshown hybridization); confidence High → Medium; conductivity point added | — |
| E-07 | Every plotted literature point is lower; abstract says "representative" | yes (I-6) | none | — |
| E-08 | LaNiO3 control plus literature comparison | yes (I-5) | none | — |
| G-04 | "suggest … can"; EuNiO3 panel differs in 4f states | yes (block) | none | — |

Contradicted verdicts: A-02 stands for the tensile values (rounding cannot give the offset). D-06 stands (Fig. 3b shows about 0.3 eV for the same calculation). D-07 stands (La guide lines coincide in Fig. S8, checked on the page image).

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-05 rated Critical although the sentence survives in narrower form; RP-model p/d movement omitted | Partially Supported, Major | group_D, synthesis, claims.json | D-05 | yes |
| 2 | D-02 treated a small total gain as contradicting "increased low-energy states"; area ratios understated | Supported; figures corrected | group_D, synthesis, methods close-out | D-02 | yes |
| 3 | D-04 penalised for limits the paper states | Supported | group_D, synthesis | D-04 | yes |
| 4 | E-03 carried the weakness that belongs to E-04 | Supported | group_E, synthesis | E-03 | yes |
| 5 | "-0.39 %" said to follow from 3.80 Å | wording corrected | group_A, synthesis | A-02 | no |
| 6 | Fringe ratio 0.71 | 0.73 | group_F | F-02 | no |
| 7 | Protocol statements beyond the abstracts of C-013, C-014 | narrowed; status corrected | citations, checklist, methods, synthesis | E-07 (methods) | no |
| 8 | C-007 reference text held two references | removed | citations, ref_27 | G-03 | no |
| 9 | E-06 did not weigh conductivity | added; confidence Medium | group_E, synthesis | E-06 | no |
| 10 | G-01 block attributed Sm persistence to the abstract | reworded | group_G | G-01 | no |

Final sweep: after corrections, a search of the phase files found no remaining use of the statements marked as unsupported for C-013 and C-014, and no remaining Critical rating outside this log.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-007 (strain comparison for NdNiO3, G-03); C-008 (the ~100 µA/cm² value, E-09); C-009 and C-010 (plotted NdNiO3 and LaNiO3 values of refs. 38 and 8, E-07). The plotted values of refs. 24 and 25 (C-005, C-006) were also not checked; those sources are confirmed only for the statements their abstracts carry.
