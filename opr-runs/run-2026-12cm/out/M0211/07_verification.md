# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source had a result of error. One was not opened.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-007 | Goldman, Cox, Brenner (1967) | none | could not open (not attempted beyond the record; recalled value) | — | stays unverified; no finding rests on it |

Valid: C-001 to C-006 (6 sources). Records C-001 to C-005 and C-007 match the publisher records (`verify_citations.py`). No Critical or Major finding rests on an outside source. Quotations: C-001 and C-002 matched against the preprint text kept from Phase 4 (C-002 across a line break); C-003 to C-005 rest on the Phase 4 record (quotation and URL), not reopened; C-006 queried again (Zenodo 404 "not registered"; DOI handle responseCode 100).

## 2. Numbers

Inputs r = 1.27 um, chi = 0.8825, mu0 = 1.26e-6, eta = 1.0e-3 Pa s, f = 2.77-2.78. Figure values re-read from 600 dpi renders.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-02: Eq. S11 amplitude at 0.74 kA/m | 0.685 aN m | 0.687 aN m | m = 5.60e-15 A m^2; mu0 m^2 (9+sqrt3)/(96 pi r^3); same from Eq. S10 at 60 deg | yes |
| E-02: dashed curve in Fig. 3c | 0.27 aN m, 0.31 rad/s | 0.270 aN m, 0.317 rad/s | pixel positions against both axes; 0.317 x 8.58e-19 = 2.72e-19 N m | yes |
| E-02: implied H | 0.46 kA/m | 0.464 | 0.74 x sqrt(0.270/0.687) | yes |
| E-02: with sphere rotation; chi +/-20 % | 0.53; 0.39-0.58 | 0.52; 0.39-0.58 | drag x 1.29; H proportional to 1/chi | yes |
| C-03: fc from Eq. S17 | 128 mHz | 127 mHz | 10.73 x 1.26e-6 x 0.7788 x 740^2 / (5184 pi 1e-3 x 2.78) | yes |
| C-02/C-03: Fig. 2c points | 52, 44, 21 mHz at 80, 90, 100 mHz; locked to 70 | 51, 44, 21; on the slope-one line to 71 mHz | log-axis pixel positions | yes |
| E-07: Eq. S19 at 90 deg, alpha = 0 | 0.94 pN | 0.943 pN | P = mu0 m^2/(16 pi r^3) = 3.84e-19 J; 6.235 P/(2r) | yes |
| E-07: tangent force at 60, 90 deg | 0.24, 0.47 pN | 0.242, 0.471 pN | dV/dtheta / (sqrt2 r), derived independently from the particle coordinates | yes |
| E-07: data side at 90 deg | 0.068 pN | 0.068 pN | 6 pi eta r f sqrt2 r x 0.57 rad/s | yes |
| E-06: remaining factor | about 7 | 6.8 | 0.47/0.069 | yes |
| C-10: barrier | 11, 16 kBT | 11.4, 16.2 | Eq. S4, T = 295 K | yes |
| Minor: Figs. 2g, S4b about 10 % low | 10 % | 10 %, 11 % | 10.3/11.4; 151/169 | yes |
| E-04: bins of fastest change | 90 and 103 deg | 90 and 99 deg | seven equal bins over 60-120 deg | no, corrected |

## 3. Quotations

All 35 claim texts were matched against the plain-text extraction (`build_claims.py --paper raw.txt`): 35 exact. Equations S3, S11, S17, S18 and S19 and Figs. 2b, 2c, 3c, 3e and 3f were checked on page renders.

## 4. Consistency

No difference was found between the scrutiny blocks and the synthesis appendix before the changes below. `claims.json` was built from the blocks afterwards.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-02 | The drag or field convention differs from the reviewer's | yes: both axes of Fig. 3c agree with Eq. S7, and Eq. S11 uses their own m; drag and chi variations bounded | none | — |
| E-03 | If the curve and not the number is wrong, 0.74 vs 0.88 is reasonable | yes: the measured rates themselves, not only the fit, imply about 0.46 kA/m | none | — |
| C-03 | fc is a frictionless model value, and the lag starts "near" it | yes: it stays a factor of about 1.7 above the observed breakdown, and the Fig. 3c torque is lower still | none | — |
| C-02 | The text itself shows lost synchrony at 100 mHz; co-rotation is only claimed at low frequencies | no | severity lowered Major to Minor | Abstract ("at low frequencies") and p. 2 with Fig. 2b (100 mHz): the range needs correcting, co-rotation at low frequency stands; the fc error is carried by C-03 |
| E-07 | Eq. S19 is a different normalisation; the correction helps our case | yes: at 90 deg the mode is tangent, so the dipole forces projected on it are -dV/ds under any reading; the data side uses that normalisation | none; stays Major because the model half of the shape-change comparison has to be replaced | — |
| E-05 | With the right projection the shapes are similar, as we said | partly | severity lowered Major to Minor | Eq. S3 with the constraint of Eq. S18 gives a bell-shaped model curve, so the p. 5 sentence stands once Fig. 3f is replotted |
| E-06 | Friction is the natural missing term | yes: no estimate is given and other causes remain | none | — |
| E-08 | The mapping is meant qualitatively | yes: verdict already grants the qualitative mapping | none | p. 2 ("We quantitatively capture") and p. 4 ("reasonable agreement") claim more than that, so Major stands |
| C-11 | Eq. S4 shows bistability and Fig. 2b shows a trapped state | yes: no state occupation under fast rotation | none (wrong statement about Fig. 2b corrected) | — |
| C-12 | Fig. 2b (100 mHz) shows the ring switching; "can occur" asks no more | no: the review said no switching event was shown | review corrected; verdict and severity kept | the frames answer it only near breakdown, with phase lag present; switching between the two states of the fast-field regime, which the abstract describes, is still not shown |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | "No switching event at high frequency is shown"; 200 mHz called the only unlocked image. Fig. 2b (100 mHz) shows a change from green-touching to pink-touching | Facts restated; figure crop added | group_C.md, 06_synthesis.md, 02_claims_registry.md | C-11, C-12 | no |
| 2 | C-02 rated Major although its correction leaves the conclusions standing | Minor | group_C.md, 06_synthesis.md | C-02 | severity only |
| 3 | E-05 rated Major although the statement holds with the corrected curve | Minor | group_E.md, 06_synthesis.md | E-05 | severity only |
| 4 | Fig. 3d bins given as 90 and 103 deg | 90 and 99 deg | 00_extraction.md, group_E.md | E-04 | no |
| 5 | fc line in Fig. 2c read as 1.2e2 mHz; it is at about 115 mHz | Corrected and listed as a minor point | 00_extraction.md, 06_synthesis.md | C-03 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-007, the wall-drag cross-check in methods Topic 1 (from memory; no finding rests on it).
