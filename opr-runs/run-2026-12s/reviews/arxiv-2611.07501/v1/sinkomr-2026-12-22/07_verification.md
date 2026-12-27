# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-010 | Erratum to reference 33 (doi:10.1103/lf4k-zt7n) | metadata | could not open (not read) | none | added to the table as unverified; no claim rests on it |

Valid: C-001 to C-009 (9 sources). Record lookups matched for eight; C-006 failed once (HTTP 429) and was found by a second identifier lookup. C-002 and C-005 passages were re-read in the downloaded full text; C-003, C-004, C-006, C-007 and C-009 abstracts were re-read. C-008's recorded quotation was accepted without reopening. C-004's abstract does not define "n-type"; the LaO/IrO2 reading follows the convention stated in C-005. C-005's depletion comes from superlattices with both interface types (and a 10/10 bilayer), so it is not specific to one interface.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-01, D-02 (Fig. 2d LS plateau) | 2.90, 2.82, 2.79 S/cm | 3.09, 3.02, 2.99 | pixel positions in the native figure against the 0, 1, 2, 3 ticks | no, corrected |
| D-02, I-3 exponent | -0.7 | -0.6 | ln(2.99/3.09)/ln(350/331) | no, corrected |
| D-02 exponent error | ±1.3 | ±1.3 | 1.41 x 0.05/0.056 | yes |
| D-03 R-SL exponent | -2.4 | -2.3 to -2.4; error about ±1.8 | ln(0.490/0.540)/ln(586/563); 1.41 x 0.05/0.040 | yes; error added |
| D-03 R-SL to LS ratio | about 5 | about 6 | 3.0/0.54 | no, corrected |
| B-04 densities | 2.9e20, 3.0e21 cm^-3 | 2.9e20, 3.0e21 | 1/(e R_H), R_H = 2.17 and 0.21 uOhm cm/T | yes |
| B-04 formal 0.5 e | 8e20 cm^-3 | 8.4e20 | 0.5/((3.905 A)^2 x 3.9 nm) | yes |
| B-03 | +0.118, -0.083 | +0.118, -0.082 | 4 pi (kF^2 - kF0^2)/(2 pi/a)^2 | yes |
| D-04 | 324-513, 404-826 S/cm | same | 1/rho from Fig. 4i | yes |
| A-04 | about 320 uOhm cm | 320 | 1/((826-513) x 10) | yes |
| I-4 | about 30 and 85 meV | 32, about 80 | 0.016 A^-1 x 2 eV A; fitted maxima 0.09 and 0.01 eV | yes |

## 3. Quotations

All 24 claim texts were matched by script: 21 exactly, 2 ignoring numbers and symbols (A-01, B-02), 1 not found (C-01). The three were checked by hand against the paper text and are verbatim (C-01 is split by a line-break hyphen). Quotations inside blocks were not all re-matched.

## 4. Consistency

No difference between blocks, synthesis table and `claims.json` after `claims.json` was rebuilt by script.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-04 (Critical) | Outside data are other films grown differently; Fig. 3 shows termination sets the sign | partly | answered with evidence; kept Contradicted, Critical | — |
| D-02 (Critical) | The paper says only "strongly suggests"; theory predicts intrinsic AHE; a plateau is seen | partly | answered with evidence; kept (abstract says "establish"; no narrower origin claim is shown by the data) | — |
| E-01 (Critical) | ARPES shows polarity-dependent shifts; gating tunes this AHE (C-009) | partly | answered with evidence; kept | — |
| B-01 | Fig. 3 measures both signs | yes | none | — |
| B-02 | Shifts are opposite | yes | none | — |
| B-04 | S3L10 (SrO/CoO2) is hole doped as labelled | no | answered with evidence (SL side only); kept | — |
| C-05 | Same stacking gives AHE or not by termination | yes | none | — |
| D-03 | Fig. 4g points level off | partly | verdict Contradicted to Unsupported, confidence High to Medium; Major kept | Fig. 4g shaded region, p.10: with 4% range the 9% change cannot exclude a plateau |
| D-04 | The mismatch touches no conclusion | no | severity Major to Minor | Sec. 2, p.7 and Fig. 2d (plateau at low T), Figs. 2a-c and 4c,f,h (on/off): conclusions do not use the mismatched abscissae |
| E-02 | The theory does predict double Weyl points and AHE, which is what the sentence says | partly | verdict Contradicted to Partially Supported; Major kept (selectivity not supported) | Sec. 2, p.9: the sentence's own statement matches C-003 |
| A-04 | Figure S2 shows it is negligible | yes | none | — |
| E-05 | The switch works whatever the cause | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Fig. 2d LS values misread | corrected values, exponent, ratio | group_D, synthesis | D-01, D-02, D-03 | no (from this) |
| 2 | R-SL "Contradicted" without error estimate | Unsupported, Medium | group_D, synthesis, claims.json | D-03 | yes |
| 3 | D-04 rated Major | Minor; moved to Section 4; problem items renumbered | group_D, synthesis, claims.json | D-04 | severity only |
| 4 | E-02 "Contradicted" although the quoted prediction exists | Partially Supported | group_E, ref_28, synthesis, claims.json | E-02 | yes |
| 5 | Theory's p-type direction and C-005's scope not stated; convention for n-type | added | group_B, group_C, ref_22, ref_29, synthesis, citations.json | B-01, B-04, C-04 | no |
| 6 | Authors' replies not addressed | added | group_B, group_C, group_D, group_E, synthesis | B-04, C-04, D-02, E-01 | no |
| 7 | C-007 and C-009 described more loosely than their abstracts | reworded | group_A, group_E, citations.json | A-04, E-01 | no |
| 8 | LS loop described only to ±6 T | added closure near ±9 T | group_C, synthesis | C-06 | no |
| 9 | Erratum source missing from table | C-010 added | citations.json, synthesis | none | no |

Final sweep: no source was marked as an error; a search found no remaining use of the old plateau values.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-010 (the erratum to reference 33 exists and was not read; no claim rests on it). The SrRuO3 metallic-resistivity benchmark in A-04 is from recall. Some of the paper's background reference records were not checked.
