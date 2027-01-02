# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002 | Dietl & Ohno, Rev. Mod. Phys. 86, 187 | full_text | error | unsupported | The quoted "4 K for 4-nm (In,Mn)As" is hidden text in an embedded figure, not on the visible page. Quotation replaced by the visible "about 20 K in (Ga,Mn)As"; 4 K and 1.3 K/(MV/cm) removed from C-11, F-01 and the Phase 4 note |

Valid: C-001, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-011, C-012, C-013, C-014 (13 sources). All 14 records match. Quotations of full-text sources were matched against the copies; abstract quotations of C-001, C-003, C-007, C-012, C-013 and C-014 were read again on the publisher page or OpenAlex.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-10, I-2 | 2 and 4 MV/cm | 2 and 4 | 6 V / 30 nm; 12 V / 30 nm | yes |
| C-11, I-2 | steepest interval about 5 K/(MV/cm) | 9 for the steepest step | (12-9) K / (1 V / 30 nm = 0.33 MV/cm) = 9; 7 K / 1.33 = 5.3 is the largest change, not the steepest | no, corrected |
| C-11 | 3.8-6.8; 1.8; 2.1 | same | 5/1.33, 9/1.33; 7/4; 7/3.33 | yes |
| B-07, I-6 | about 8 and 5 times | 7.8 and 4.6 | 27/576² ÷ 250/4900²; 6/342² ÷ 47/2050² | yes |
| E-03, I-4 | 1.5-fold against 4.5-fold | 1.55, 4.6 | 1.35/0.87; 20.5/4.5 | yes |
| E-03 | S5-F remanence ratio 0.5 to 0.96 | consistent | branches at H = 0 in Fig. 4(c) | yes |
| C-02 | 1.3-1.7e12 cm^-2/V | same | ε0 εr / (30 nm e), εr = 7-9 | yes |
| B-04 | ratio 80 to 290 | 78 to 286 | 1.86e14 / (2.4e12, 6.5e11) | yes |
| C-01 | 440 and 260 cm²/Vs | 442 and 263 | 1/(n e ρxx); one written factor tidied | yes |
| C-08 | eight of nine values 9 or 11 K | nine of nine | Fig. 4(f): seven at 9, two at 11 | no, corrected |
| D-02 | 0.07 nm^-3 measured, 0.36 Mn | same | 1.75e14 cm^-2 / 25 nm; 0.02 x 4/0.606³ | yes |

## 3. Quotations

All 40 claim texts were matched against the paper's text: 39 exactly, E-04 as words only (split by a page number) and checked by hand. No mislocation found in the Critical and Major claims checked.

## 4. Consistency

claims.json was rebuilt from the registry and blocks after the corrections; the synthesis table was updated to match. Appendix B listed authors as "et al. et al." for three sources; fixed.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-05 | 25 nm is above the 2D range of [31]; "DSM" is meant loosely | yes | none | — |
| B-07 | The sentence follows the statement that the AHE disappears in S6, so concerns S4 and S5 | partly | severity lowered to Minor | p. 8, "until it eventually disappears in S6"; the excess holds for S4 and S5 from Fig. 3, and its interpretation is judged in E-05 |
| C-02 | A resistance maximum is the usual marker of neutrality | yes (no sign change; density) | caveat on the S5-F density added | — |
| C-04 | The Hall resistance falls 4.5-fold, so "almost quenched" is fair | partly | severity lowered to Minor | p. 9 and Fig. 4(d): the sentence is about the AHE; quenched order is judged in C-09, so no conclusion changes |
| C-05 | A different fit window gives the plotted TC | no | answered: steep-part fits give negative intercepts at 4-6 K | — |
| C-06 | S6-F TC changes by far more than the error bars | yes, I-1 | none | — |
| C-07, C-12 | Saturation of ρxx and AHE below -4 V supports a plateau | yes | none | — |
| C-09 | "Quenched" means TC below the range used | yes (loops open at 6 K) | none | — |
| C-10 | The field is that inside the semiconductor | partly | confidence Medium; reply stated | — |
| C-11 | The slope near the CNP in Fig. 4(f) is about 10 | no | verdict Contradicted to Unsupported; severity stays Critical | p. 9, Fig. 4(f): 12 to 9 K over 1 V is 9 K/(MV/cm); the paper's data do not contradict the figure, but do not establish it |
| C-13 | Higher density screens the gate | yes | none | — |
| D-02 | The model curves are non-monotonic as stated | partly | severity lowered to Minor | pp. 10-11: no conclusion rests on the model ("we currently do not have a model Hamiltonian description") |
| E-02 | The peak exceeds the temperature step | yes | none | — |
| E-03 | Loop width and shape change with Vg, which resistance scaling cannot do | no | verdict Unsupported to Partially Supported; Critical to Major | p. 9, "both the magnitude and width of the hysteresis loop vary with Vg", and Fig. 4(c): the gate acts on the magnetic signal; only its size and mechanism stay open |
| E-04 | The AHE is enhanced relative to positive gate | yes (no maximum in S5-F) | S6-F wording made exact | — |
| E-05, E-06, F-04 | Offered as support or hypothesis, with further work called for | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Quotation from hidden text in C-002 | replaced; dependent numbers removed | citations.json, ref_19.md, group_C, group_F, synthesis | C-11, F-01 | no |
| 2 | 7 K over 4 V called the steepest slope | 9 K/(MV/cm) single step added; verdict re-judged | group_C, synthesis | C-11 | Contradicted to Unsupported |
| 3 | S5-F loop-shape change omitted | added | group_E, synthesis | E-03 | Unsupported to Partially Supported; Critical to Major |
| 4 | Severity above the rubric's test | lowered | groups B, C, D; synthesis | B-07, C-04, D-02 | severity to Minor |
| 5 | Field confidence High despite an alternative definition | Medium | group_C, synthesis | C-10 | no |
| 6 | C-08 count; "no visible curve"; preprint's two-component fit described as its result; S6-F "no maximum" overstated; typo in C-01 | reworded | group_C, group_E, 05_methods, synthesis | C-01, C-05, C-08, E-04 | no |
| 7 | Citation verification "partial" with no unverified source | all | synthesis, run.json | — | no |

Final sweep: after corrections, a search of every phase file found no remaining use of the removed statement.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Several sources were read as abstracts or preprints, as listed in Appendix C of the synthesis.
