# Phase 5: Methods

## Topic 1: Composition and geometry
**What the paper does.** EDS values of x (p.7) without data; TEM dimensions of 30 wires per x with 10 plotted (S1-S3); FIB sections of devices for dimensions.
**What standard practice requires.** Quantified composition with uncertainty; mean and spread of dimensions (unverified judgement, P-15).
**Assessment.** Sound: per-wire dimensions are plotted and devices were sectioned, which is more than usual. Gap: no Sb data; Fig. 3a scale differs from the EDS maps by about 10%, and the line-scan axis is inconsistent with both.
**Claims affected.** A-02, A-04, A-05, A-06, B-07.
**What would close it.** Sb quantification; recalibrated line scan.

## Topic 2: Defect counting
**What the paper does.** Plan-view HRTEM along whole wires; all defect regions of one wire per composition shown (S5, S6).
**What standard practice requires.** Per-wire counts with spread and a counting rule (P-12, unverified judgement).
**Assessment.** Sound: showing every defect region of a wire is transparent. Gap: no spread for the 30-wire means; no misfit dislocation count; interface ring in Figs. 3a, S7b, S8b not analysed.
**Claims affected.** B-02, B-04, B-06, B-08, E-03.
**What would close it.** Count table; GPA or two-beam imaging of the interface.

## Topic 3: Mobility extraction and capacitance
**What the paper does.** Fit of G(VBG) with contact resistance; finite-element C with 20% reduction; both sweep directions and four devices in Table S1.
**What standard practice requires.** A stated capacitance model including leads and dielectric environment (C-001, C-002).
**Assessment.** Sound: Table S1 gives L, R, C and both sweeps. Gap: model not described. Estimate made in this review: C' = 2 pi e0 e_eff / acosh((t+R*)/R*), with e_eff = 2.25 and equal-area radius R* = 0.909 R [C-001], gives 49.9 pF/m for device A. Sensitivity: mobility scales as 1/C; L^2/C error from leads is the largest unknown.
**Claims affected.** C-03, C-11.
**What would close it.** Publish the model; add peak-transconductance mobility as a cross-check.

## Topic 4: Device statistics and confounders
**What the paper does.** Two devices per composition at one temperature; only x = 0.15 and 0.35 measured.
**What standard practice requires.** Enough devices to show spread; comparison at matched density and geometry (logic).
**Assessment.** Sound: the two groups do not overlap. Gap: n = 2, different thresholds (densities), core sizes of devices B-D not reported (outer radii are similar), no x = 0.
**Claims affected.** C-05, C-09, E-02, E-04, E-05.
**What would close it.** More devices, x = 0 control, density-matched comparison.

## Topic 5: Magnetoconductance processing
**What the paper does.** Subtracts a 0.4 T (0.5 T for device C) smoothed background, FFT with 3-point smoothing, averages over gate. Raw traces given in Fig. S10a.
**What standard practice requires.** Robustness to background choice and a field-angle test (C-004).
**Assessment.** Sound: raw traces are provided, which made reanalysis possible. Gap: the prominence of the 2.5 per tesla peak depends on the filter; no axial-to-perpendicular angle series; method of smoothing not stated.
**Claims affected.** D-02, D-03, D-04, D-05, D-08.
**What would close it.** Unfiltered spectra, angle series, dense gate map.

## Topic 6: Availability
**What the paper does.** No data or code statement.
**What standard practice requires.** Deposited data for main results.
**Assessment.** Gap.
**Claims affected.** none.
**What would close it.** Deposit conductance data and TEM counts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code available | departs | Topic 6 |
| P-2 | uncertainties on headline values | departs | B-02, C-03 |
| P-3 | calibrations described | not enough detail to tell | Topic 1 |
| P-4 | GaAs-core control | departs | E-02, E-03 |
| P-5 | ordinary alternatives tested | departs | C-05, C-09, D-03 |
| P-6 | processing stated and robust | departs | D-02, Topic 5 |
| P-7 | raw data shown | complies | D-01 |
| P-8 | independent evidence, matched conclusions | departs | E group |
| P-9 | independent units and selection | departs | C-03, B-02 |
| P-10 | consistency and recomputation | departs | A-04, A-05, D-08 |
| P-11 | separate panels, separate data | complies | B-03 (no duplication noticed; no pixel-level search made) |
| P-12 | defect counting with spread | departs | Topic 2 |
| P-13 | capacitance model specified | departs | Topic 3 |
| P-14 | AB separated from fluctuations | departs | D-03 |
| P-15 | composition shown by EDS | departs | A-02 |

## Effect on verdicts

No verdict changed.
