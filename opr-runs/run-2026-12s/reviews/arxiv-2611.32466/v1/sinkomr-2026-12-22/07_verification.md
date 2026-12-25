# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source was found in error or could not be opened.

Valid: C-001 to C-010 (10 sources). C-001 was checked against the arXiv full text held in the work folder; the others against OpenAlex abstracts, none marked retracted. C-007, C-008 and C-009 had been unverified and were opened here; C-010 was added because the [28] deep-dive names [27] as the graphene source. The record lookup matched C-001 to C-009 (C-003 on a second try after HTTP 429), and C-010 in the final run, where all ten match. Phase 1 also records identifier look-ups for some of the paper's references; no statement in the review relies on those records, and they are not in the table.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-04, I-1 | 14 of 24 sums above 0.15; 9 above 0.2 | 12 to 14; 10 | Fig. 4d re-read at 900 dpi: CW+CCW for six modes, four energies; two pairs sit at 0.14-0.15 | No, corrected |
| C-04 | rms about 0.2; largest 0.37 | 0.20; 0.37 | sqrt(0.918/24) = 0.196; C4,1 at 2.33 eV: 0.00 + (-0.37) | Yes |
| C-04 examples | +0.13/+0.12; +0.90/-0.62; -0.56/+0.22 | same | Fig. 4d1-d3 | Yes |
| E-04 | -0.6 at 2.28; +0.3 at 2.81; peak 0.9 | about -0.65 (curve starts 2.29); +0.25; 1.0 | Fig. 5b2 at 600 dpi | Small differences, corrected |
| F-03 | about 1e13 cm^-2 at 40 V | 9.6e12 cm^-2 | 3.9 x 8.854e-12 x 40 / (90e-9 x 1.602e-19) = 9.6e16 m^-2 | Yes |
| F-02 | -0.9 to +0.5 | -0.95 to +0.5 | Fig. 5f1 | Yes |
| D-02 | 0.13, 0.70 | 0.13, 0.70 | Fig. 4d1 | Yes |
| D-03 | C4,3 0.96, about 0.7 | -0.96, -0.67 | Fig. 4d6 | Yes |
| E-01 | -0.90, +0.54 | about -0.89, +0.53 | Fig. 5a and 5b1 | Yes |
| E-02 | about 0.1 eV per step | 0.10, 0.13 | maxima 2.18, 2.28, 2.41 eV | Yes |
| E-05 | -1.0 to +0.9 | -1.00, +0.90 | Fig. 4d4 and 4d2 | Yes |
| A-04 (tensor forms of Eq. 2) | match C3 and D3 E forms | match | invariance equations solved numerically (in-plane block symmetric and traceless; e = 0 under D3) | Yes |

## 3. Quotations

All 36 claim texts were matched mechanically: 31 exactly, 5 as words only (A-02, A-04, B-06, D-01, E-04), none missing. E-04 (Major at the time) and A-04 were compared by hand and agree. A-02, B-06 and D-01 differ only in symbol extraction and belong to no Critical or Major finding.

## 4. Consistency

No difference found between blocks, synthesis table and claims.json before the changes below; claims.json was rebuilt afterwards.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-04 | "Nearly opposite" refers to sign; large signals oppose, and equal size holds at 2.33 eV (Fig. 3d) | yes, sign is credited in C-01 | none: several strong pairs differ by 0.2-0.37 and one has equal signs, and the reproducibility of the values needs evidence | - |
| E-04 | Agreement is in shape over the resonance window; the angle dependence is measured directly | partly | severity lowered Major to Minor | Fig. 5b1, p.8 shows the blueshift from data alone, and Fig. 5b2 reproduces the main maximum and the 2.71 eV minimum; a stated energy range is enough for the conclusion to stand |
| F-03 | The paper discloses the unmatched angle and energy and says why (p.9) | yes | none: abstract and conclusion assert the mechanism without that caveat, and doping is not separated | - |
| F-04 | Electrostatic gating is expected to be reversible | yes | none: no return sweep is shown | - |
| B-08 | Fig. 2e shows nearly unchanged in-plane motion of G, an intralayer mode | yes, Topic I-3 and B-07 | none: displacement maps do not give tensor elements | - |
| G-01 | Cross-circular Stokes scattering creates a phonon of definite chirality, so unequal intensity is selective generation; technology is offered only as implication | no | verdict raised to Supported, severity removed (was Partially Supported, Major) | p.3 and Fig. 2a (selection rule, A-01); Figs. 3-5 (tuning); reproducibility is carried by C-04 |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Count of non-cancelling pairs overstated at the 0.15 level | Re-read values | group_C.md, 06 | C-04 | no |
| 2 | Calculated values read slightly wrongly | -0.65, +0.25, peak 1.0 | group_E.md, 06 | E-04 | no |
| 3 | E-04 rated Major although the conclusion stands with a caveat | Minor; issue moved to section 4 | group_E.md, 05, 06 | E-04 | severity |
| 4 | G-01 demanded a population measurement that conservation makes unnecessary for the claim | Supported | group_G.md, 05, 06 | G-01 | yes |
| 5 | A-04 cited "tabulated" tensor forms that had not been opened | Checked numerically and wording recorded | group_A.md, 05 | A-04 | no |
| 6 | Three sources unverified | Opened; marked confirmed | 01, 05, group_F.md, citations.json, 06 | F-01, methods | no |
| 7 | [27] named as graphene source without a record | Opened and added as C-010 | ref_28.md, citations.json, 06 | G-03 | no |
| 8 | Run record and synthesis said partial | all | run.json, 06 | - | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (none was).

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none among the sources cited. The remark in F-04 that graphene devices on SiO2 often show gate hysteresis is marked there as recollection; no verdict rests on it.
