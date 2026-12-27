# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source was found in error. Could not open:

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-011 | Schlottmann, Z. Phys. B 51, 223 (1983) | none | could not open | none | stays unverified; only its title is used (E-09) |

Valid: C-001 to C-009 and C-012 (10 sources). Records matched by identifier (verify_citations.py; MathML titles compared by hand); no notice reported. C-001 (pages also viewed), C-002 and C-007 read in the fetched text; abstracts of C-003, C-005, C-006, C-008, C-009 and C-012 re-read; the C-004 quotation found in its text. citations.json did not exist before this phase and was created here.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-1, D-02 | gamma follows dM/dH; A_up and rho follow M | same | C-002: Wilson ratio 2 at all fields, gamma proportional to chi_d(0,H); C-001 Eq. 5 and delta_up = (pi/2)(1-2M) | yes |
| D-02 | at g mu_B H = 2 k T: 0.21 and 0.41 | 0.212, 0.410 | chi(H)/chi(0), cos^2(pi M) | yes |
| D-02, E-05 | Bethe-ansatz M | consistent | small-field slope h/4 analytic; matches Costi's four low-T plateaus with one scale ratio 2.01-2.06 | yes |
| I-1, E-05 | field unit 2.2, 2.3, 3.0 T; ratio 1.06-1.36 | 2.18, 2.32, 2.96 T | fit.py rerun | yes |
| D-04 | rms 0.08; 7-8 T about 1.45 times | 0.08; 1.44, 1.48 | residuals +0.098 at 0.32, +0.086 at 0.265 | yes |
| D-03 | curve 0.181 against source 0.159; 11-14% | yes; 14% at 0, 12% at 0.42 and 0.84 | 1/(2 pi) = 0.1592; axis ticks of Fig. 3a viewed | yes |
| D-03 (added) | not stated before | rms 0.070 for both curves | free-scale fit of the source's curve: g0 = 2.39, field unit 1.16 T (alpha 15.0, H* 2.4 T) | added |
| E-02 | 0.902 against 0.877 at 2 T; Fig. 3b matches 0.82 K (rms 0.0025 against 0.012) | same | iso.py; Fig. 3b marker and Fig. 3c R0(1 T)/R0(0) = 0.944 checked by eye | yes |
| E-04 | largest residual 0.032 against 0.09 | 0.032; 0.664 - 0.573 = 0.091 | fit.py | yes |
| C-07 | A/gamma^2 387 to 684; gamma^1.6 | 387-684; 2 x 0.801 | Fig. 2c values checked on the image | yes |
| D-05 | 3.96, 6.2, 12.8 K | 3.96, 6.22, 12.7 | pi R/(3 x 2.2); pi^2 R/(6 x 2.2); 6.22/0.49 | yes |
| D-06 | g about 4.2 | 4.24 | 6.22/(0.672 x 2.18) | yes |
| E-10 | 0.544 mu_B from b | 0.547 | 1/(0.6717 x 2.72) | yes |
| E-06 | 0 T missed by 0.37 mOhm | 0.375 | 12.45 - 12.075 | yes |
| I-6 | static part 57-61% | 57, 61 | paper pp. 6-7 | yes |

## 3. Quotations

All 44 claim texts were matched by build_claims.py: 40 exact, 1 as words only (A-01), 3 not found (A-02, A-06, B-05; line-break hyphens and subscripts, none Critical or Major). Those three were not checked further against the page images.

## 4. Consistency

claims.json was built from the blocks. After the changes below, blocks, synthesis table and claims.json agree (validate_review.py).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-05 (Critical) | With the source's own curve the ratio is still about 1.8; high-field data widen it | yes: that curve is not the model's gamma; 1.06-1.36 with correct functions | none | — |
| F-01 (Critical) | The high-field excess and failed T-H scaling remain | yes: E-04, E-11; the dilute alloy shows the excess too | none | — |
| D-02 | A rescaled A_up describes gamma phenomenologically | yes, in D-02 and D-04 | none | — |
| D-03 | alpha and H* are free; the cited curve can be refitted | no | severity lowered | p5 and Fig. 3a: both scales are fitted; the refit gives rms 0.070, as the plotted curve does, so the agreement stands |
| D-04, E-04, F-03 | Qualitative wording already | yes | none | — |
| D-05 | The paper notes that T_K values differ between properties | partly | severity lowered | p8: "smaller field scale than expected from TK" holds, more strongly, with one definition |
| D-06 | The claim is qualitative | partly | severity lowered | pp. 5-6 and p8: the conclusion as worded stands; only its numbers change |
| E-02 | The comparisons hold with low-temperature data | no | severity lowered | Fig. S5 and Fig. 3c: the 0.02 K data give a field unit of 2.3 T up to 8 T and a still faster fall above 8 T |
| E-07 | Offered cautiously, not used in the conclusions | no | severity lowered | p6 "might be taken as evidence"; abstract and summary (pp. 1, 8) do not use it |
| E-09, E-10, E-11 | Isotherms do change shape; scales differ by three fits | yes | none | — |
| C-07 | A and gamma^2 "scale nicely" on the plot | yes: the ratio changes 1.8 times, with an intercept | none | — |
| B-08 | Only the field-dependent part is meant | yes: the claim as written says the zero-field value | none | — |
| B-04 | chi' slope change is characteristic of antiferromagnetism | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-03 rated Major although a refit of the two free scales restores agreement | Minor; refit added; moved to minor points | group_D, synthesis | D-03 | no |
| 2 | D-05, D-06 rated Major though the paper's conclusion survives | Minor; main issue rebuilt on E-10 | group_D, synthesis | D-05, D-06 | no |
| 3 | E-02 rated Major though no conclusion depends on the figure error | Minor; high-field issue kept on E-04 | group_E, synthesis | E-02 | no |
| 4 | E-07 rated Major for a cautious side argument | Minor; its separate issue removed | group_E, synthesis | E-07 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-011 (Schlottmann), the description of that curve as a ground-state result (E-09, issue I-2), inferred from its title. The Critical severities of E-05 and F-01 do not rest on it.

Not confirmed: no specialist check of the Kondo refits, which use values read from figures without uncertainties.
