# Phase 5: Methods deep-dive

## Topic 1: cross-vendor demonstration

**What the paper does.** Fig. 3 and §3.1: four signal types on a JEM-F200 and a ThemIS, both on a MAG*I*CAL standard.

**What standard practice requires.** A software claim of portability is shown by the script that ran on each instrument; cross-vendor libraries already exist [C-001].

**Assessment.** Sound for acquiring data on both vendors; gap for "same workflow": the ThemIS run was notebook-driven, used a different diffraction mode and was recorded afterwards.

**Claims affected.** B-01, D-01.

**What would close it.** One script, two configuration files, both archives written at acquisition.

## Topic 2: acquisition-time records

**What the paper does.** §4.2-4.3, Fig. 5: per-event state, explicit unavailable list, Zarr then HDF5.

**What standard practice requires.** Schema conformance shown by the archive and validator output [C-005].

**Assessment.** The unavailable-field list is a sound practice, shown in Fig. 5e, and declared composition is kept apart from measurement. Gaps: only JEM-F200 records were written this way; instrument_location is unavailable in the example; validator output is not shown; the paper does not discuss why the free-text operation_mode field was not used for the imaging mode.

**Claims affected.** F-01 to F-05, G-01.

**What would close it.** Deposit validator output; re-acquire on the ThemIS.

## Topic 3: guardrails and failure handling

**What the paper does.** §2.2 and §4.3 describe rules, cleanup, locking and resume.

**What standard practice requires.** Tests of each refusal and failure path with outcomes. This is the reviewer's judgement, not tied to a cited standard.

**Assessment.** Gap. No result of any test is reported, although §4 mentions a test suite.

**Claims affected.** C-01 to C-04, F-07, F-10.

**What would close it.** A hazard-by-hazard fault-injection table on the simulator and on hardware.

## Topic 4: figure processing and geometry

**What the paper does.** Fig. 3 composes HAADF, map and diffraction panels.

**What standard practice requires.** Equal scaling of both image axes, scale bars valid in every direction.

**Assessment.** Gap. Panels a, c, d, e, g, h are stretched horizontally by about 14 % (aspect 1.15 for square data). Check on diffraction, using vectors measured in the 4500×2522 embedded raster (px, about ±2 px):

| Panel | Vectors as drawn (x, y) | Lengths | Angle | x divided by 1.145: lengths | Angle |
|---|---|---|---|---|---|
| 3d | (-49.1, 89.7), (81.3, 69.2), (-130.3, 20.5) | 102.2, 106.7, 131.9 | 78.3° | 99.4, 99.1, 115.7 | 71.3° |
| 3h | (-98.3, 43.2), (81.0, 66.9), (-17.6, 109.8) | 107.4, 105.1, 111.2 | 63.3° | 96.1, 97.4, 110.8 | 70.1° |

An independent re-measurement in verification gave 103, 107, 133 px and 78° (d) and 106, 108, 111 px and 65° (h), corrected to 71° and 72°. Si along <110> gives two equal {111} vectors at 70.5° and |002|/|111| = 2/√3 = 1.155. Corrected ratios are 115.7/99.25 = 1.17 and 110.8/96.75 = 1.15. Map geometry gives the same factor (D-07). Fig. 5a is drawn square. Interpolation of the maps is not stated.

**Claims affected.** D-07.

**What would close it.** Replot with equal axis scaling and state any interpolation.

## Topic 5: tomography

**What the paper does.** NIMBUS v1 series, 27 projections used, reconstruction of [44] and segmentation.

**What standard practice requires.** Alignment residuals and a resolution or fidelity check against tilt sampling [C-014, unverified].

**Assessment.** Gap: no settings, segmentation rule or validation; data taken with the earlier release.

**Claims affected.** E-01, E-04.

**What would close it.** A v2.0.0 series with re-projection and held-out-tilt tests.

## Topic 6: acquisition parameters and availability

**What the paper does.** Points to GitHub, Zenodo and NOMAD.

**What standard practice requires.** Accelerating voltage, probe current, dwell and live times stated or retrievable.

**Assessment.** The deposits, if complete, are good practice. The text gives none of these parameters; ThemIS values were operator-supplied. The deposits could not be opened here.

**Claims affected.** B-02, B-03, C-03, C-04, D-08.

**What would close it.** A short table of acquisition parameters in the paper.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code obtainable | not enough detail to tell | Topic 6; deposits named, unreachable here |
| P-2 | Calibration and uncertainty | departs | Topic 4; no uncertainties or calibration check given |
| P-3 | Failure tests of safeguards | departs | C-01; Topic 3 |
| P-4 | Processing stated, non-distorting | departs | D-07; Topic 4 |
| P-5 | Evidence proportional to claim | departs | E-01, F-01, G-01 |
| P-6 | Internal consistency | departs | F-01, F-04, C-02 |
| P-7 | Numbers behind reliability claims | departs | Topic 3 |
| P-8 | Diffraction geometry against Si | departs | Topic 4 |
| P-9 | Peak energies and parameters | departs | D-04 lines agree; parameters not stated, Topic 6 |
| P-10 | Tomographic resolution assessed | departs | E-04; Topic 5 |
| P-11 | Schema conformance shown | not enough detail to tell | Topic 2 |

## Effect on verdicts

No verdict changed.
