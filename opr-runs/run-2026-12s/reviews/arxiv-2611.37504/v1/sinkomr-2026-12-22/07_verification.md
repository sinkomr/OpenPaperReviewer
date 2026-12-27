# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source had the result error or could not open. The record lookup matched C-001 to C-003 and C-005 to C-008; for C-004 it returned HTTP 429, and the record was confirmed by hand on Crossref (title, first author, volume, pages, year). Recorded quotations were compared with abstracts from Europe PMC (C-001, C-002, C-006, C-008) and OpenAlex (C-003, C-004), and with saved full text (C-007, C-005: design quotation, etching currents and transfer-matrix method). Phase 4 quotations and URLs exist for C-003 and C-005.

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008 (8 sources).

## 2. Numbers

Values were recomputed with new scripts; Fig. S1a was digitised again from a 600 dpi render.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| Extraction, Fig. S1a points | nine pairs | same to 0.04 | marker centroids scaled by axis ticks; 0.6 mW point hidden under the curve, partial marker only | yes |
| A-01 resonances | 589.9, 506.5, 570.5 nm | 589.9, 506.45, 570.5 | transfer matrix, stated indices and thicknesses | yes |
| A-03, A-06 linewidth | 6–10 nm | 6.1–9.85 nm | air exit; water entry with Si exit | yes |
| A-06, I-3 band positions | 554.1, 582.7 nm; 570 nm = 1253 cm-1 | 554.1, 582.7; 1253 | 1e7/(1e7/532 − shift) | yes |
| I-3 cavity mean of squared field | 4; 0.4; 0.6; 0.19; R = 0.86 | 4.05; 0.38; 0.59; 0.19; 0.86 | field integrated over the 126 nm layer | yes |
| I-3, Topic 5 band ratio | 0.64; 0.2 to 1.7 | 0.64; 0.23 to 1.72 | wavelength-scaled resonance 575 to 566 nm | yes |
| A-04 field | 0.17 centre, 2.7 at 50 nm | 0.17, 2.70–2.72 | same model at 570.5 nm | yes |
| I-2 residual sums of squares | 154, 221; 13, 31 | 153.5, 221.0; 13.3, 31.5 | hyperbola with offset against straight line | yes |
| C-04 half-saturation | 6.7 ± 12 mW | 6.7 ± 11.5 | linearised standard error | yes |
| D-02 offset | −1.3 ± 6 | −1.35 ± 6.0; without 14 mW +0.09 ± 1.6 | same fit | yes, but not significant |
| D-02 2β/α | 6.7, 8.6 mW | 6.70, 8.59 | from printed α, β | yes |
| D-06 linear-fit β | 5.0e-5, 1.7e-4 | 5.0e-5, 1.7e-4 | slope/intercept; intercept 0.0289 ± 0.028 in S3b | yes, within large uncertainty |
| D-03 | about 3.5e-4 | −3.5e-4, +3.3e-4 | read from Fig. S1b | yes |
| D-04 | 1.0e-4 | −1.0e-4, +4.8e-5 | read from Fig. S2b | yes |
| D-08 | αP = 1 near 40–50 W | 38 and 51 W | 1/α | yes |

## 3. Quotations

All 26 claim texts were found exactly in the paper text with the abstract (build_claims.py). The quoted phrase "exhibiting greater scatter" and "to ensure physical consistency" were checked on SI pp. 6–7.

## 4. Consistency

No verdict, severity or confidence differed between blocks, synthesis table and claims.json before the changes below. claims.json was rebuilt from the blocks afterwards.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-02 | The measured spectrum is in the main article | yes, I-1 | none | — |
| A-03 | The claim says "wavelength range", not the two analysed bands; 570 nm is in it | no | verdict lowered (to no finding: Supported) | Abstract sentence 3 and Fig. S5c (p. 12): resonance inside 538–585 nm; band mismatch stays under A-06 |
| A-06 | Enhancement may concern bands near 1127 or 1313 cm-1; angle collection shifts the mode | no | answered with evidence; verdict and severity kept, since the file names 750 and 1635 cm-1 and no others | — |
| B-01, C-02, C-05 | Data are in the main article | yes, I-1 | none | — |
| B-02 | "Central cavity region" means the cavity layer | yes, B-02 | none | — |
| C-01 | "Consistent with" is modest; spectra and controls are in the main text; this is the scattered dataset | partly | answered with the p. 6 statement; kept, since only one ratio is shown | — |
| C-03 | The abstract's 15.4 is exactly the value at the highest power; a missing error bar is a caveat | no | verdict lowered (Supported) | Fig. S1a (p. 7), 24 mW point: the value claimed is the value plotted |
| C-04 | Points from 10 to 24 mW flatten clearly apart from one outlier | yes, C-04 gives the fit without it | none: unreplicated shape still needs evidence | — |
| D-01 | The claim says only that a model describes the dependence; p. 4 states that aim | yes | none | — |
| D-02 | The paper imposes a zero offset (p. 7) and fits again | no | answered: offset argument dropped as a ground; degeneracy remains | — |
| D-06 | The linear plot shows internal consistency, as p. 9 says | partly | answered; kept, the claim says "additional support" | — |
| D-07 | Parameters have these meanings by construction of the model | yes, D-07 | none (Medium confidence stands) | — |
| D-10 | Prose outlines the scheme | yes | none | — |
| E-01 | The text claims only consistency with a mechanism | partly | severity lowered (Major to Minor) | SI pp. 9–10, "is consistent with": the sentence needs a note that other mechanisms also fit, and then stands |
| E-02 | Only "potential" is claimed | yes | none: enhanced readout and controls are not shown | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-03 judged on the analysed bands, which the claim does not name | Supported, severity none; band mismatch kept under A-06 | group_A, 05_methods, 06_synthesis, claims.json, citations.json | A-03, A-06 | yes: Partially Supported to Supported, Major to none |
| 2 | C-03 lowered for a missing uncertainty although the value matches | Supported with the caveat stated | group_C, 06_synthesis, claims.json | C-03 | yes: Partially Supported to Supported, Major to none |
| 3 | E-01 rated Major although the claim is already hedged | Minor | group_E, 06_synthesis, claims.json | E-01 | severity only: Major to Minor |
| 4 | Synthesis omitted that the SI calls the shown series a more scattered dataset | Stated in summary, I-2, C-01, Topic 2 | group_C, 05_methods, 06_synthesis | C-01, C-04 | no |
| 5 | Negative offset used against D-02 without saying it is insignificant, rests on one point, and that the paper refits with zero offset | Restated; summary line changed | group_D, 05_methods, 06_synthesis, claims.json | D-02 | no |
| 6 | Linear against nonlinear β gap presented without its uncertainty | Uncertainty added | group_D, 06_synthesis | D-06 | no |
| 7 | Cytochrome bands near the resonance (1127, 1313 cm-1) not mentioned | Added with C-007 | group_A, 06_synthesis, citations.json | A-03, A-06 | see 1 |
| 8 | Citation verification marked partial although all eight sources were opened and confirmed | all | 06_synthesis, run.json | — | no |

Final sweep: no source was marked as an error, so none remains in use.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Six sources (C-001 to C-004, C-006, C-008) were read as abstracts only.
