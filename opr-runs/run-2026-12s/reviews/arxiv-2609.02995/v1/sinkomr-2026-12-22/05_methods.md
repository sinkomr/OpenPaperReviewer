# Phase 5: Methods deep-dive

## Topic 1: Zero-field OPM readout

**What the paper does.** QuSpin QZFM Gen-3 in a shield, one field axis, step sizes read from time traces (p. 6-12).

**What standard practice requires.** Offset handling for any absolute reading, and signals kept in the linear range [C-001], [C-002].

**Assessment.** Sound for detecting steps of tens to hundreds of pT: background (Fig. 2a), a blank insertion (Fig. 2b) and a known coil (Fig. 2c) are shown. Gaps: zeroing, bandwidth and filtering are not described; 5.6 nT exceeds the quoted range; the coil reads 25% low; baselines are arbitrary.

**Claims affected.** A-02, A-04, D-01.

**What would close it.** State settings; calibrate with a coil of known field at several amplitudes, including 6 nT.

## Topic 2: Field cooling, transfer and warm-up

**What the paper does.** Manual cooling above a NdFeB magnet, manual transfer, uncontrolled warm-up (p. 6, 8).

**What standard practice requires.** A measured temperature and controlled protocols when a disappearance is assigned to Tc [C-004].

**Assessment.** Gap: no thermometry, applied-field measurement method not stated, timing of the step varies from about 1 s to 20 s. The simplicity is real and the step is visible by eye in every trace.

**Claims affected.** B-02, B-06, B-07.

**What would close it.** A thermometer on the holder and a controlled warm-up.

## Topic 3: Controls, blanks and the offset left after the step

**What the paper does.** A dry stick insertion as blank and a polarity reversal at 0.2 and 0.1 mT (p. 7, 10).

**What standard practice requires.** A blank under identical cooling and a test that separates trapped flux from magnetism [C-004], [C-005].

**Assessment.** Gap, and the most consequential one. No cooled blank, no non-superconducting control, no zero-field run on YBCO. In Figs. 3b and 4 the level after the step stays well away from the level before insertion, by an amount that grows with cooling field. The reversal is a real and useful test but does not exclude remanence.

**Claims affected.** B-01, B-02, B-03, B-04, B-05, D-03.

**What would close it.** Field-cooled blank (stick, tape, foam, liquid nitrogen), a magnetic control, withdrawal of the sample after the step.

## Topic 4: Ambient-field measurement

**What the paper does.** Cooling with no applied magnet; three 20 pT steps (Fig. 5d).

**What standard practice requires.** The cooling field is measured, then nulled or reversed [C-003].

**Assessment.** Gap: cooling field not measured or varied. The three repeats agree well, and the size is of the expected order.

**Claims affected.** D-03, D-04.

**What would close it.** Cooling in a nulled and in a reversed field; a fluxgate reading at the cooling position.

## Topic 5: Sample description and distance geometry

**What the paper does.** Optical images with scale bars; sensor-face distances in diagrams (Figs. 2-6).

**What standard practice requires.** Dimensions stated and distances consistent.

**Assessment.** Distances from the cell centre are well documented in the diagrams. Gaps: chip sizes are not stated and exceed 100 µm by the scale bars; text (6 mm) and caption (10 mm) disagree; Fig. 1c caption says Tc < 77 K where the text means above 77 K; the Fig. 5a piece is an irregular polygon about 1.4 × 1.6 mm, not a 1.3 mm square.

**Claims affected.** E-01, F-01, F-02.

**What would close it.** A sample table with dimensions.

## Topic 6: Statistics, processing and availability

**What the paper does.** Two or three traces per condition; Fig. 4f means with error bars; data on request.

**What standard practice requires.** Stated repeats, defined error bars, described extraction, deposited data.

**Assessment.** Gap: error bars and the step-extraction rule are undefined; number of attempts and selection are not stated; data only on request; no code. Showing repeated raw traces together is good practice.

**Claims affected.** C-01, C-03.

**What would close it.** Deposit raw time series and define the step measurement.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 6 |
| P-2 | Analysis repeatable | not enough detail to tell | Topic 6 |
| P-3 | Uncertainties stated | departs | A-02, E-01; Topic 6 |
| P-4 | Uncertainty in comparisons | departs | A-02, E-01 |
| P-5 | Calibration described | departs | Topic 1 |
| P-6 | Step-absent control | departs | Topic 3 |
| P-7 | Selection and blinding | not enough detail to tell | Topic 6 |
| P-8 | Alternatives measured | departs | B-04, B-05, D-03 |
| P-9 | Processing described | not enough detail to tell | Topic 1 |
| P-10 | Unprocessed traces shown | complies | Figs. 3-6 |
| P-11 | Robustness to processing | not enough detail to tell | Topic 6 |
| P-12 | Novelty evidence | departs | D-04, G-08 |
| P-13 | Independent measurement | departs | B-01, G-07 |
| P-14 | Conclusions match results | departs | F-01, G-02, G-03 |
| P-15 | Values within limits | departs | D-01 |
| P-16 | Consistent samples and values | departs | Topic 5 |
| P-17 | Numbers recompute | departs | D-02, E-01 |
| P-18 | Figures match text | departs | B-03 |
| P-19 | Separate data distinct | complies | Figs. 3-6 traces differ in noise and timing |
| P-20 | Repeats stated | departs | C-03, G-02 |
| P-21 | Effect sizes with uncertainty | departs | C-01; Fig. 4f |
| P-22 | Selection of traces | not enough detail to tell | Topic 6 |
| P-23 | Scatter fits method | complies | Fig. 4f scatter attributed to manual handling |
| P-24 | Temperature followed | departs | B-07 |
| P-25 | Protocols against magnetism | departs | Topic 3 |
| P-26 | Offset removed | departs | A-04 |
| P-27 | Within sensor range | departs | D-01 |
| P-28 | Guide remanence | not enough detail to tell | E-02 |

## Effect on verdicts

No verdict changed.
