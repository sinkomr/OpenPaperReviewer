# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Lee et al. 2024 | metadata | could not open | | kept as unverified; no verdict or severity rests on it |
| C-006 | Yu et al. 2005 | metadata | could not open | | kept as unverified; no verdict or severity rests on it |
| C-008 | Dubs et al. 2020 | none | could not open (not opened; no identifier in the table) | | kept as unverified; no verdict or severity rests on it |

Valid: C-001, C-002, C-003, C-004, C-007 (5 sources; recorded quotations found in the copies read). Record lookup: 7 matches, 1 without identifier (C-008). C-003 carries a correction notice that was not read.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-03, Snell direction | n_SC/n_YIG rises 0.70→0.87 | same | n_SC/n_YIG = sinθ_YIG/sinθ_SC = 1/1.42 = 0.70; 1/1.16 = 0.86 | yes |
| C-01, 10° device | \|k\| ratio 1.14 vs sine ratio 1.42 | 1.141 vs 1.41 | Fig. S3B at 450 dpi: (1.100, 0.002) and (0.962, −0.068); angles 9.9° and 14.0° | yes |
| C-01, other devices | agree | 1.34, 1.25, 1.21 vs 1.28, 1.29, 1.20 | 1.135/0.850; 1.12/0.896; 1.158/0.960 | yes |
| C-05, residuals in Fig. S3B | 40° −0.07; 10° +0.10 | same | 0.865 − 0.935; 0.962 − 0.866 | yes |
| C-05, residuals in Fig. 3B | not stated | ≤0.03 except 10° (0.09) | panel at 300 dpi | added |
| B-07, NV lines | 2.424 and 2.811 GHz | 2.4237, 2.8106 | diagonalisation, B = 13/cos 35.26° = 15.92 mT | yes |
| B-07, "misalignment near 8°" gives 2.75 GHz | 8° | no | aligned axis at 8° gives 2.430 GHz; the second-orientation axis needs about 63° instead of 70.5° (about 10° in-plane rotation) | no, corrected |
| Fig. S19 | 2.427 GHz | 2.4271 | B = 12.9/cos 35.26° | yes |
| D-03, Fig. 4D vs 4E (new) | (not in review) | model k⊥ ≈ −0.08; measured ≈ −0.72 | Fig. 4D, 4E at 600 dpi; Fig. S9J (−0.75, 0.42) at 300 dpi | added |
| D-01, above-Tc fringes | same sense | same sense | Fig. S7E,F and S8J,K at 600 dpi: ridges rise to the upper right in all four. FFT of the colour-to-contrast converted covered region: peaks 0.033-0.049 (S7) against 0.12-0.27 (S8J-L), arbitrary units; S8 peaks reproduce Fig. S9 | yes |
| B-04, 0.8 µm vs literature top | twice | 2.1 | 0.8/0.38 | yes |
| B-06 | about 4 standard uncertainties | 3.7 | 8.2/√(1² + 2²) | yes |
| B-03 | offsets 22 and 9 mT | 21.7, 9.0 | 15 + 6.7; 10.5 − 1.5 | yes |

## 3. Quotations

All 39 claim texts were compared mechanically with the paper's text: 35 exact, 2 matched as words only (E-06, E-07; checked by hand, verbatim), 2 not found. C-04 is a label inside Fig. 3B and was checked on the panel. D-06 is split by a figure in the extraction and was checked by hand on p. 5. All are verbatim.

## 4. Consistency

`claims.json` was rebuilt from the registry and the blocks after the changes. The synthesis table was updated to match; the validator was then run.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-03 | "Effective index" means the plotted ratio, which falls | no | severity lowered to Minor; verdict kept because Snell's law in the preceding sentences defines the index | Abstract and Sec. VII use no direction of the index change; correcting the sentence leaves Fig. 3, its curve and every conclusion as they are |
| C-01 | The index is measured over six orientations; three devices agree with their own \|k\| | partly | verdict lowered to Supported; 10° device kept as a note | Fig. 3A-B (angles and ratios with error bars) and Fig. S3B (5°, 40°, 45° agree): "characterize" holds as written; the wrong wording of the trend is C-03 |
| C-04 (Contradicted, Cosmetic) | The label states the condition for the line, not the value of the ordinate | no | verdict lowered to Supported | Fig. 3B: by k∥ conservation a constant k ratio and a constant sine ratio are the same condition |
| B-07 (Contradicted, Minor) | The hand-placed membrane is rotated; the aligned-axis captions would barely move | partly | verdict lowered to Cannot Evaluate | Fig. 1 caption gives only the nominal alignment; no passage gives the orientation, so the pair can be neither confirmed nor excluded |
| B-04 | λ_L depends on temperature and is extracted for one data set with a stated fixed B_u | partly | answered with evidence; confidence lowered to Medium | none that closes it: 0.27 and 0.4 µm are both for the 45° device near 4.2-4.4 K |
| C-05 | One fitted number sets the level; the fall with angle is predicted and the ratios match to about 0.03 | partly | answered in the block; confidence lowered to Medium; Major kept | SS 4 states the fit, but Sec. VII does not, and the fitted value conflicts with C-06 and B-04 |
| C-06 | An effective value for another set of devices and temperatures | yes | none | — |
| D-01 | Single dominant below-Tc peaks with matching k∥ at three fields; above-Tc fringes are weak | partly | answered with evidence; Major kept | none: SS 7 does not analyse Fig. S7, and D-03 removes the quantitative model check |
| D-03 | Negative refraction means a negative k⊥, which the model gives | no | basis replaced by the Fig. 4D/4E size mismatch; Major kept; confidence raised to High | none: no quantitative comparison is shown |
| E-08 | Group-velocity direction follows from the dispersion; Fig. 5C caption says the element excites the fronts | partly | severity lowered to Minor | Abstract and Sec. VII claim wavefront shaping (E-07), not intensity divergence; rewording the sentence as a model expectation leaves them standing |
| F-01 | Temperature, angle and sign trends follow from one mechanism | partly | answered in the block; confidence lowered to Medium; Major kept | SS 4 explains how each value was obtained but not why they differ |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-04 treated a true label as inverted | Supported | group_C, synthesis, methods, claims.json | C-04, C-01 | yes |
| 2 | B-07 gave "misalignment near 8°" for the wrong axis and excluded a rotated membrane | Recomputed; Cannot Evaluate | group_B, synthesis, methods, claims.json | B-07, B-04, B-06 | yes |
| 3 | D-03 missed that the model's k⊥ is about nine times smaller than measured | Added; also in F-01, D-01, synthesis | group_D, group_F, synthesis, methods | D-03, F-01, D-01 | no |
| 4 | C-01 severity rested partly on C-03 and C-04 | Supported with note | group_C, synthesis | C-01 | yes |
| 5 | C-03 rated Major for a wording inversion | Minor | group_C, synthesis | C-03 | severity only |
| 6 | E-08 rated Major for a sentence no conclusion uses | Minor | group_E, synthesis | E-08 | severity only |
| 7 | Old synthesis issues I-2 (index trend) and I-4 (lens) no longer Major | Moved to Minor points; issues renumbered | synthesis | C-01, C-03, E-08 | — |
| 8 | C-06 literature line overstated Borst et al. ("consistent λ_L across fields") | Reworded to the collapse onto one curve that the source reports | group_C | C-06 | no |

Final sweep: no source was marked as an error. The phase files were searched for the withdrawn statements about the label and the 8° misalignment; the Phase 0 open questions keep them as questions, not findings.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-005 and C-006 (the 0.20-0.38 µm literature range for λ_L, B-04); C-008 (room-temperature B_u, B-06). No Critical or Major severity rests on them.

Not checked: the dispersion model was not re-implemented; the correction to Serha et al. and reference [43] were not read; the Fourier check of Fig. S7 used rendered images, not data.
