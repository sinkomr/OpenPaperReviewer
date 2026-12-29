# Phase 5: Methods deep-dive

## Topic 1: Inputs to the linear stability predictions

**What the paper does.** Fig. 2 compares measured plume wavelengths with LSA curves; inputs are in the caption; SI Sec. 3.

**What standard practice requires.** One set of dimensional inputs, stated once, from which S, Pe_cell and Lz follow for every panel (logic; item P-24).

**Assessment.** Gap. This review reproduced the curves (Eqs. S17–S20, Chebyshev N = 64; N = 128 checks). They use a 76 mm length to convert wavelengths although Methods give the chambers a height of 51 mm (the 1/8 chamber in Fig. 2B measures about 6 mm). Panels A and B use S = 1, Pe_cell = 50 at b = 3 mm; panel C's inputs amount to S = 1.8×10⁻³, Pe_cell = 3.3 at b = 3 mm, and its Pe_cell implies Lz = 10 mm; Lz/b is 17. Predictions in mm:

| Gap b (mm) | Measured (read ±5 %) | Paper's curve, reproduced | S = 1 at 3 mm, Pe = 50 at 3 mm, ×76 mm | S at 3 mm = 1, Pe = 51/b, ×51 mm | same, S = 0.3 | same, S = 0.1 |
|---|---|---|---|---|---|---|
| 0.6 | 3.3 | 4.7 | 2.6 | 19.1 | 4.6 | 2.2 |
| 1.5 | 26 | 7.8 | 3.3 | 14.6 | 6.1 | 3.2 |
| 3 | 15 | 11.3 | 4.4 | 16.9 | 8.0 | 4.5 |
| 6 | 17.5 | 15.7 | 6.0 | 21.6 | 11.2 | 6.5 |

With geometry-based Pe_cell the rising trend therefore survives for S at 3 mm of 0.3 or less, not at 1. The density of the gap-scan culture is not stated. The exact b of the second narrowest gap is given only as about 0.75 mm in the movie legend; 0.6 mm is read from Fig. 2C.

**Claims affected.** B-01, B-05, B-06.

**What would close it.** A table of b, Lz, Lx, n0 and Vc per chamber and curves recomputed from it, with the stability code archived.

## Topic 2: Front depth and front density

**What the paper does.** H against n_b (Fig. 4C); n_b by pipette, fixation and hemocytometer (Methods C).

**What standard practice requires.** A stated method and resolution for a 0.1–0.25 mm length, a density sampled from the structure it describes, and a consistency check against the bulk density and the oxygen flux.

**Assessment.** Gap. Methods for H are absent. n_b is 5 to 600 times below the quoted bulk density (the paper states pipette dilution, not its size). The uptake bound (item P-26, a textbook diffusion-limit judgement not verified against a source here) requires a band of centimetres. The paper does report the scatter and each chamber's point, and states the dilution problem.

**Claims affected.** C-06, C-08, C-09.

**What would close it.** Calibrated close-up imaging of the meniscus; in-situ density by optical calibration.

## Topic 3: Simulations and the depth formula

**What the paper does.** Dedalus simulations (Methods A, SI 2.3), code on Zenodo.

**What standard practice requires.** Analytic estimates checked against the simulations; a resolution check.

**Assessment.** Partly sound: code is archived, parameters are stated, and the anoxic and oxic starts reach one depth, which this review confirms in 1D. Gap: Eq. (11) is not compared with the simulations and overestimates their depth about threefold; no resolution study is reported.

**Claims affected.** C-07, C-10.

**What would close it.** Simulated H against Λ beside Eq. (S16).

## Topic 4: Resazurin light-sheet imaging

**What the paper does.** Fig. 6A, S5; quantile-regression removal of cell scattering; identical enhancement, disclosed.

**What standard practice requires.** Treat resazurin as a redox indicator: resorufin is pink above about −51 mV [C-005]. An oxygen claim needs a calibrated oxygen measurement.

**Assessment.** Processing is well disclosed, with unprocessed and processed images side by side. Gap: no calibration, no cell-free control, no oxygen reference.

**Claims affected.** E-02, E-03, E-04.

**What would close it.** Optode or microsensor profiles; a dye-only tank stirred the same way.

## Topic 5: Controls for the mechanism

**What the paper does.** Tilt and horizontal chambers; model switches for gravitaxis and repulsion.

**What standard practice requires.** A test that removes each claimed ingredient, and a non-motile control for particle-depleted cores [C-003].

**Assessment.** Sound for buoyancy (the flat chamber). Gap for gravitaxis and aerotactic repulsion, which are removed only in the model; no non-motile control; evaporation is unlikely to act within the minutes involved.

**Claims affected.** A-04, D-03, D-04, D-05.

**What would close it.** Uniform-oxygen tracking, a covered-surface run, a non-motile control.

## Topic 6: Replication, counting and availability

**What the paper does.** One or two runs per sweep point (three at three gaps); plume counts with ±1 bars; movies and simulation code.

**What standard practice requires.** Stated counting rule, run spread shown.

**Assessment.** Individual runs are plotted, which is good. ±1-count bars understate run spread (tilt). No counting rule or τ criterion; the stability code and Fig. 4C data are not archived; movies are not in the arXiv files.

**Claims affected.** B-07, B-08, E-01.

**What would close it.** Archive raw frames, counts, H values and the LSA script.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 6 |
| P-2 | Analysis code | departs | Topics 1, 6 |
| P-3 | Same values everywhere | departs | B-01, C-08; Topic 1 |
| P-4 | Recomputable numbers | departs | C-07; Topic 3 |
| P-5 | Figures match text | departs | B-05, E-06 |
| P-6 | Distinct data in panels | complies | Figs. 2, 6 show distinct images |
| P-7 | Controls | departs | Topic 5 |
| P-8 | Blinding of counts | not enough detail to tell | Topic 6 |
| P-9 | Alternatives tested | departs | D-04, D-05, E-02 |
| P-10 | Evidence in proportion | departs | D-03, E-03 |
| P-11 | Independent evidence | departs | E-02; Topic 4 |
| P-12 | Conclusions match results | departs | B-05, D-03 |
| P-13 | Established limits | departs | C-08 |
| P-14 | Processing described | complies | Topic 4 |
| P-15 | Unprocessed data | complies | Fig. 6A, S5 |
| P-16 | Robust to processing | not enough detail to tell | Topic 4 |
| P-17 | Sample sizes | not enough detail to tell | Topic 6 |
| P-18 | Effect sizes with uncertainty | departs | B-08 |
| P-19 | Choices disclosed | departs | Topic 1 |
| P-20 | Scatter vs method | departs | B-08 |
| P-21 | Uncertainties stated | departs | Topics 2, 6 |
| P-22 | Uncertainty propagated | departs | C-08 |
| P-23 | Calibration | departs | Topic 2 |
| P-24 | LSA inputs consistent | departs | Topic 1 |
| P-25 | Dye calibration | departs | Topic 4 |
| P-26 | n_b consistency | departs | Topic 2 |

## Effect on verdicts

No verdict changed in Phase 5. Phase 7 changed B-05, C-08 and D-05 (see 07_verification.md).
