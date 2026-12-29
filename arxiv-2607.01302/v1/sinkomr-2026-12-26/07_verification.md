# Verification log

Done in a fresh context: yes (a separate agent that had the phase files and the paper, not the reasoning that produced them; same model as the earlier phases)
Web access: yes

## 1. Sources

No source was found in error or could not be opened. `citations.json` holds all entries.

Valid (opened and confirmed): C-001 to C-011 (11 sources). The arXiv copies of C-001 to C-007, C-009 and C-010 were fetched again and matched the Phase 4 copies (C-003 differs only in file bytes). C-008 was read as an abstract (OSTI). C-011 was read as an abstract (OpenAlex; the publisher page refused access).

Not opened (metadata only, unverified): C-012 to C-027, references of the paper that the review mentions. Phase 7 added them to the table.

Record check: `verify_citations.py` gave 27 matches of 27. C-027 carries a correction notice. Two reference titles were changed to the arXiv titles (C-001, C-004).

Unsupported wording fixed although the source stands: C-006 (C-11 said the upturn is absent in the monolayer; the preprint says bulk and few-layer flakes, with J = 0 in a monolayer); D-07 (said unopened refs. 32 to 36 "report metallic states"); C-01 and A-06 (statements about unopened refs.).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-04 | 1.3e3 cm2/Vs | 1.3e3 | sqrt(0.0042)/0.50 T = 0.130 m2/Vs | yes |
| B-04, Ba | 9e2 cm2/Vs | 9.4e2 | sqrt(0.0072)/0.90 T | yes |
| B-04 | n = 4.5e21 cm-3; 50 cm2/Vs | 4.5e21; 50 | 0.5/(9.72 A2 x 11.4 A); 1/(n e x 2.8e-7 ohm m) | yes |
| B-05 | 246 ohm; sum kF l = 105; l = 7 to 18 nm | 246; 105; 7 to 17.5 nm | rho/c; (h/e2)/246; 105/(0.6 to 1.5 A-1) | yes |
| B-05 carrier-count sensitivity | (not stated) | l about 3 times longer if n were 10 times lower | l scales as 1/sqrt(n) at fixed rho | still below xi |
| C-01 | 10.4 T and 3.8 T; factor 2.7 | 10.4; 3.8; 2.74 | read from Figs. 2c and S10a | yes |
| C-01 | margin 1.3 to 6 | 1.3; 6.0 | 3.8/(1.86 x 1.54); 10.65/(1.86 x 0.95) | yes |
| C-03 | 60 nm; 48 nm | 59.8; 48.5 | sqrt(Phi0/(2 pi Bc2)), Bc2 = 0.052 x 1.86 Tc | yes |
| C-05 | 2.1 to 4.9 meV; 8 to 19 times | 2.06 to 4.86; 7.9 to 18.5 | HSO x muB; 660/84 and 660/35.7 | yes (half-splitting; wording clarified) |
| C-07 | 74 and 76 | 74; 75.8 | 3.85/0.052; 4.55/0.060 | yes |
| C-07 | 40 to 60 from "S10b and S10d" | 57 from S10a,c at 0.2 K; 74 from S10b,d points at t = 0.34; 37 from their fits | 3.8/0.067; 1.56/0.021; 1.16/0.031 | no: attribution corrected, block now gives all three |
| C-04 | 1.2 (0.8) and 4.1 (2.8) nm | 1.17 (0.81); 4.06 (2.8) | Phi0/(2 pi xi 6.8 T), and x sqrt(12) | yes |
| D-06 | 0.041 and 0.080 T at 0.4 K | same | read from Fig. 3e | yes |
| B-01 | 0.8, 0.38, 0.18 at 1.4 K | same within reading error | Figs. 2a, 2c, 2b | yes |

Figures looked at again: 2, 3, S8, S9, S10. Fig. 3a,b: the Rxy trace is even in field, confirmed.

## 3. Quotations

All 41 claim texts were matched against the paper text by `build_claims.py`: 39 exact; A-04 and E-01 not matched because of a line break and interleaved symbols, checked by hand on pp.6 and 12 and verbatim. Other quoted strings in the scrutiny, synthesis and methods files were matched the same way; the only misses were the E-01 sentence, a figure label and a phrase of the review's own. Source quotations in `citations.json` were compared with the extracted source text (C-005 symbols restored).

## 4. Consistency

Before the changes below, the synthesis table and the blocks agreed. `claims.json` was rebuilt from the registry and blocks after the changes. Group counts in the B, D and E files were updated.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-02 (Critical) | Rxy is normalized, so a ratio of Hall values is even; it differs from Rxx | partly | answered with evidence (0/0 at B = 0; trace differs but no processing given); synthesis wording tightened | — |
| B-05 (Critical) | Resistivity of a bulk crystal may be overestimated; carrier count is nominal | yes; carrier sensitivity checked above | none | — |
| D-04 | Saturation below the Arrhenius line is the usual evidence for an anomalous metal | partly | verdict Unsupported to Partially Supported; severity Critical to Major | Fig. 3c,d and p.11 show field-induced saturation (D-01), so a candidate anomalous metal stands; the quantum origin does not |
| E-06 | Splitting follows from broken inversion symmetry; the abstract offers it as a consequence, and p.12 leaves valley ARPES to the future | partly | verdict Unsupported to Partially Supported; severity Critical to Major; confidence High to Medium | Abstract p.1 ("As a result"), Fig. 1c, p.12: an expected, unmeasured splitting stands |
| B-02 | The SM itself attributes the Ba suppression to vacancies; the Ba study read does not state its stacking | partly | verdict Contradicted to Unsupported; severity Major to Minor | SM p.28 gives the caveat; the Conclusion (pp.13-14) does not use the comparison, so it stands without this inference |
| B-01 | Different figures may be different crystals; Fig. 2a gives the quoted values | yes | severity Major to Minor | p.7 and Fig. 2a; no conclusion depends on the exact Tc (Pauli excess holds for 0.95 or 1.54 K, C-01). Crystal identity is a clarification |
| D-06 | "Close to B2" is a parenthesis; BAM is defined from R-T data | yes | severity Major to Minor | p.11 defines BAM by the Arrhenius departure; Fig. 3e stands without the comparison |
| B-04 | Value is called an effective mobility | yes | none | — |
| B-06 | Zero resistance in a bulk crystal; the family superconducts in bulk | yes | none | — |
| C-01, C-09 | Pauli excess is present in both data sets | yes | none | — |
| C-07 | The value is the usual T = 0 extrapolation | yes | none (headline claim, narrowed: T, criterion, data set) | — |
| C-05, C-06, C-10 | Fig. S9 curves fit at each criterion | yes | none | — |
| C-11 | p.9 reports weak residual coupling; the Conclusion says "likely suggestive" | no | answered in block and synthesis; severity unchanged | — |
| A-01, A-05 | The paper cites a refined model and SXRD | partly | "refined structural model" added to A-01; unchanged | — |
| D-03 | Follows from D-02 | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-04 rated Critical although a narrower statement stands | Partially Supported, Major | group_D, synthesis, claims.json | D-04 | yes |
| 2 | E-06 rated Critical although a narrower statement stands | Partially Supported, Major, Medium | group_E, synthesis, claims.json | E-06 | yes |
| 3 | B-02 Contradicted rested on a source whose stacking is not stated | Unsupported, Minor | group_B, ref_U1, synthesis, claims.json | B-02 | yes |
| 4 | B-01 and D-06 over-rated | Minor | group_B, group_D, synthesis, claims.json | B-01, D-06 | severity only |
| 5 | "A Hall signal cannot be even" ignored normalization; "exactly this shape" overstated pickup | reworded; differences from Rxx noted | group_D, synthesis | D-02 | no |
| 6 | Wan preprint misdescribed; p.9 residual coupling not addressed | reworded | group_C, ref_38, synthesis | C-11 | no |
| 7 | Anisotropy range attributed to the wrong panels | three values with their panels | group_C | C-07 | no |
| 8 | Statements about unopened refs. | marked as not opened | group_A, group_C, group_D | A-06, C-01, D-07 | no |
| 9 | Varma wording; HSO half versus total splitting | clarified | group_B, group_C, synthesis | B-03, C-05 | no |
| 10 | Citations table and Appendix B incomplete | citations.json written; Appendix B and C updated | citations.json, synthesis, 05_methods | — | no |

Final sweep: no source is marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.

Sources still unverified and the statements that rest on them: C-012, C-013 (refs. 2, 3: named as the paper's Pauli-limit citations, C-01); C-014, C-015 (refs. 23, 24: subject taken from titles, A-06); C-016 to C-020 (refs. 32 to 36: named as the paper's citations, D-07); C-021 to C-025 (reading-list triage only); C-026 (year of ref. 9, from the record); C-027 (correction notice, from the record). No verdict or severity rests on any of them.
