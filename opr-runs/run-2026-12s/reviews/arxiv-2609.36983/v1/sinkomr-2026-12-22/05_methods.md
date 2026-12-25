# Methods deep-dive

## Topic 1: Optical design and film preparation

**What the paper does.** Transfer-matrix design with Drude HDSi and fitted VO2 indices; sputtering, PECVD, furnace oxidation (p. 10). Measured spectra in both phases.

**What standard practice requires.** State the optical constants and verify film thickness and phase (judgement).

**Assessment.** Sound for the purpose: design, fabrication and measured switching agree in the main features. Gaps: indices and Drude parameters not tabulated, no thickness or XRD/Raman data, one Fig. 2D curve is measured data under a "calculated" label.

**Claims affected.** A-01 to A-07, B-01.

**What would close it.** Tabulate inputs; correct Fig. 2D.

## Topic 2: Outdoor comparison design

**What the paper does.** Coating and black are run on different days on one stack (Figs. 4, 5). One run each.

**What standard practice requires.** A matched or repeated comparison (judgement; P-3, P-4).

**Assessment.** Gap. Weather, stack remounting and contact resistance are confounded with the coating. The daytime vacuum margin (about 30%, matched sunlight and base temperature) is large enough to carry the claim; the ambient margin and the night margin are not. No ambient night black run.

**Claims affected.** C-04, C-08, D-03, F-03, F-04.

**What would close it.** Two stacks side by side, swapped, several days.

## Topic 3: Thermometry against TEG voltage

**What the paper does.** Thermistors by day, infrared camera by night for the sample temperature (p. 11); water-block base.

**What standard practice requires.** A single TEG stack has a nearly fixed Seebeck coefficient, so Voc/Delta T should be roughly constant, varying only weakly with mean temperature (judgement; typical module behaviour, not checked against a datasheet here). Stack thermal analysis as in [C-001].

**Assessment.** Gap. From the plots (values read; Delta T +/-0.5 to 1 K, so night ratios carry about +/-15%):

| Run (Fig.) | Voc (mV) | Delta T (K) | Voc/Delta T (mV/K) |
|---|---|---|---|
| Day vacuum, coating (4B-C) | 410 | 79 | 5.2 |
| Day vacuum, black (4B-C) | 370 | 63 | 5.9 |
| Day ambient, coating (5A-B) | 293 | 35 | 8.4 |
| Day ambient, black (5A-B) | 260 | 22.4 | 11.6 |
| Night vacuum, coating, 3 am (4D-E) | 42 | 7.3 | 5.8 |
| Night vacuum, black, 3 am (4D-E) | 30 | 7.7 | 3.9 |
| Night vacuum, 2-inch coating (5C-D) | 55 | 10.7 | 5.1 |
| Night ambient, 2-inch coating (5C-D) | 42 | 10 | 4.2 |
| 24 h vacuum, peak day / night (6A) | 433 / 62 | 73 / 10.4 | 5.9 / 6.0 |
| 24 h ambient, peak day / night (6B) | 300 / 51 | 37 / 6 | 8.1 / 8.5 |

The ratio spans about 4 to 12 mV/K, far more than reading error for the daytime rows (a few per cent). Either the plotted temperatures are not the temperatures across the TEG junctions, or the stack changed between runs. Possible causes (hypotheses): sensor placement and contact, camera emissivity, remounting. A constant Voc/Delta T within a few per cent after recalibration would falsify this concern.

**Claims affected.** D-03, D-04, C-08.

**What would close it.** Contact thermometry on both faces of the stack; a bench calibration of Voc against Delta T.

## Topic 4: Power extraction and uncertainty

**What the paper does.** I-V with a Keithley 2400 at selected hours; P = V*I divided by coating area (p. 11).

**What standard practice requires.** Stated uncertainties and repeat sweeps.

**Assessment.** Method sound: the plotted day and night curves are consistent with their own I-V lines. Gap: no uncertainties; text values differ from the plots (black ambient day 0.42 against 0.40; night vacuum 26 and 16 against 23 and 13.4; 2-inch night ambient 14 against 12; black vacuum day 1.28 against 1.25); 2-inch area ratio misstated (B-12). How time was kept steady during a sweep is not stated.

**Claims affected.** C-08, D-02, D-03, D-07, B-12.

**What would close it.** Deposit raw sweeps.

## Topic 5: Availability

**What the paper does.** Data "upon reasonable request"; no code; supplementary file not posted with the preprint.

**What standard practice requires.** Deposit data and include the supplement (core card C-AVAILABILITY).

**Assessment.** Gap. Figs. S1-S5 and Table S1 could not be checked.

**Claims affected.** B-07, B-09, C-10, D-05, F-02, F-05.

**What would close it.** Post the supplement and data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Text against plotted values | departs | D-02, D-03, D-07, C-08 |
| P-2 | Uncertainties stated and propagated | departs | Topic 4 |
| P-3 | Matched controls in all conditions | departs | F-04; Topic 2 |
| P-4 | Independent runs per value | departs | Topic 2 |
| P-5 | Raw-to-plot path described | not enough detail to tell | Topic 4 |
| P-6 | Calibrations described | departs | Topic 3 |
| P-7 | Full-band AM1.5 absorptance | departs | B-02 |
| P-8 | Different labels, different data | departs | A-06 |
| P-9 | Model inputs reproducible | not enough detail to tell | Topic 1 |
| P-10 | VO2 film characterised | not enough detail to tell | Topic 1 |
| P-11 | Records on one definition | not enough detail to tell | F-02, B-07 |
| P-12 | Voltage, temperature consistency | departs | Topic 3 |
| P-13 | Data in repository | departs | Topic 5 |
| P-14 | Code or full description | not enough detail to tell | Topic 5 |
| P-15 | Alternatives tested | departs | D-04 |

## Effect on verdicts

No verdict changed.
