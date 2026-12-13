# Phase 5: Methods deep-dive

## Topic 1: Sample design and controls

**What the paper does.** One MBE growth per composition (x = 0.15, 0.30, 0.35; pp. 4–5), all with the same shell recipe. Structural comparison across three compositions; transport only at x = 0.15 and x = 0.35 (Fig. 4, Table S1). No GaAs-core (x = 0) sample, although the abstract and summary compare with GaAs/InAs.

**What standard practice requires.** A control in which the claimed effect should be absent or largest, prepared in the same way, and alternatives tested by measurement (core card C-CONTROLS items 1 and 3; P-6, P-8). Replicates from independent preparations (T-REPRODUCIBILITY-ACROSS-SAMPLES item 2).

**Assessment.** Gap. Composition is confounded with growth run, core diameter (Figs. S1–S3: ~81, ~83, ~114 nm), core/shell band alignment and possibly core defect density. Without x = 0 and without replicate growths, neither the comparison with GaAs/InAs nor the attribution to mismatch can be made from the paper's own data. Holding the shell recipe fixed across compositions is sound.

**Claims affected.** A-04, A-08, B-06, B-07, B-10, B-11, D-02, D-03, D-04, D-05.

**What would close it.** An x = 0 control and at least one replicate growth per composition, with bare-core defect counts.

## Topic 2: Stacking-fault counting

**What the paper does.** Side-view HRTEM along each wire from bottom to top, >30 wires per composition, average reported without uncertainty (SI p. 6); example wires in Figs. S5, S6; summary in Fig. 2c.

**What standard practice requires.** Numbers of objects and regions, selection and counting rules, and the spread (T-ELECTRON-MICROSCOPY item 5; T-IMAGE-ANALYSIS item 7; C-UNCERTAINTY item 1).

**Assessment.** Gap, partly. Counting over many wires and the full length is a sound design, better than single-region counts. Missing: the per-wire distribution, counting rules, whether twins and stacking faults are counted together, whether counting was blind to x, and any separation of faults that cross the core from faults confined to the shell. The statement that counted values need no uncertainty is incorrect: Poisson and wire-to-wire variation both apply.

**Claims affected.** A-06, A-07, A-08.

**What would close it.** A histogram of per-wire densities for each x with the counting protocol.

## Topic 3: Composition and interface chemistry

**What the paper does.** x by EDS without spectra or uncertainty (p. 7); Ga and In maps and one line scan (Fig. 3e–h); thermodynamic argument against Sb segregation (pp. 10–11).

**What standard practice requires.** Quantification method and uncertainty; maps of the element the claim is about (T-ANALYTICAL-EM item 3; T-THIN-FILM-GROWTH items 4 and 6).

**Assessment.** Gap. Sb is never mapped. The Fig. 3h line-scan distance axis (Ga plateau ≈ 130 nm) does not match the 82 nm core given in the text and in the Fig. 3e scale bar (measured here at ≈ 83 nm flat-to-flat).

**Claims affected.** A-01, A-11, A-12.

**What would close it.** Sb maps and radial profiles; EDS quantification with uncertainty; the line-scan path on the map.

## Topic 4: Field-effect mobility extraction

**What the paper does.** Two-terminal fits of G⁻¹ = Rs + L²/(µC(VBG − Vpf)) with FEM capacitance reduced by 20% (p. 12, Ref. 25); both sweep directions (Fig. S9); two devices per composition.

**What standard practice requires.** Fit range, Rs and its gate dependence, capacitance uncertainty, sweep conditions, gate leakage (T-FIELD-EFFECT-DEVICES items 1–4; T-MODEL-FITTING items 2 and 6). Ref. 25 [C-005] restricts the fit to G⁻¹ ≤ 100 kΩ and warns that capacitance uncertainty enters the mobility directly.

**Assessment.** Sound in design, with reporting gaps. Showing both sweep directions and tabulating device parameters (Table S1) is good practice. Fit range, Rs, sweep rate and leakage are not given; the 20% correction comes from solid InSb wires; the headline uses only the up-sweep; the bar chart's axis is truncated; the error-bar definition differs between text and caption. Because the model is common to both compositions, the relative comparison is less affected than the absolute values.

**Claims affected.** B-02, B-03, B-04.

**What would close it.** Fit range and Rs per device; a capacitance calculation for the tubular shell; both sweep directions in the abstract.

## Topic 5: Statistics and replication

**What the paper does.** Means of two devices per composition; error bars of half the difference; no tests; one cross-section shown per composition; an x = 0.30 device cross-sectioned (Fig. S8) but no x = 0.30 transport reported.

**What standard practice requires.** Unit of replication stated, effect size with uncertainty, disclosure of which devices are shown (C-STATISTICS items 1–3; T-REPRODUCIBILITY items 1–3).

**Assessment.** Gap. Computed here, a Welch test on two devices per group gives p ≈ 0.03 for the up-sweep and p ≈ 0.16 for the down-sweep; with df ≈ 1–2 neither is robust. The device yield (how many were fabricated and measured) is not stated, and the unreported x = 0.30 device leaves open whether all measured devices are shown.

**Claims affected.** B-03, B-04, D-02, D-04, D-05, A-14.

**What would close it.** All measured devices reported, at all three compositions, with the number fabricated.

## Topic 6: Magnetoconductance processing

**What the paper does.** Background from smoothing over 0.4 T (device A) or 0.5 T (device C), method unstated; FFT over ±1.8 T (±2.2 T); 3-point smoothing of the FFT; gate-averaged FFT amplitudes (Fig. 5, Figs. S10, S11).

**What standard practice requires.** Every processing step with parameters, raw data alongside, robustness to processing choices (C-PROCESSING items 1–3); h/e and h/2e distinguished and periodic oscillations separated from aperiodic fluctuations (T-QUANTUM-TRANSPORT item 3); Ref. 15 [C-006] shows the fuller analysis normally done for this geometry.

**Assessment.** Gap. Raw traces are shown, which is sound. But in both devices the reported period equals the smoothing window, and a moving-average background subtraction shapes the spectrum around 1/W; no alternative window is shown. Averaging FFT amplitudes does not cancel aperiodic fluctuations. No temperature dependence, phase-rigidity analysis or field-angle calibration ("nearly parallel" for device C). Lock-in excitation, frequency and output are not stated (P-41); electron temperature is not measured (P-42), which matters only for amplitudes.

**Claims affected.** C-03, C-06, C-07.

**What would close it.** Spectra with several background windows and a polynomial background; temperature dependence of the h/e component.

## Topic 7: Consistency of dimensions across techniques

**What the paper does.** Core and shell dimensions from SI statistics (Figs. S1–S3), the Fig. 3 cross-section (82/22 nm), device A schematic (39.5/65.2 nm), and Table S1 radii.

**What standard practice requires.** One value per quantity, or an explanation (C-CONSISTENCY item 1).

**Assessment.** Gap. The x = 0.35 cores of Fig. S3 (101.9–122.8 nm) are wider than both the Fig. 3 core (82 nm) and device A's core (79 nm), and device A's implied shell (25.7 nm) exceeds the x = 0.35 shell range (15.6–22.8 nm). The SI says dimensions of every device were taken from post-transport cross-sections, but these are shown only for an x = 0.15 and an x = 0.30 device, and core radii for B, C, D are not given. This matters because the capacitance, the AB area comparison and the mismatch-strain argument all use these dimensions.

**Claims affected.** A-13, A-14, C-02, B-02.

**What would close it.** A table of core radius and shell thickness for each device from its own cross-section.

## Topic 8: Data availability

**What the paper does.** No data or code statement.

**What standard practice requires.** Data for the main results in a repository (C-AVAILABILITY items 1–2).

**Assessment.** Gap. Raw G(VBG), magnetoconductance traces and per-wire defect counts would allow the checks above to be done by readers.

**Claims affected.** none directly.

**What would close it.** Deposit of raw transport data and defect counts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data in a repository | departs | Topic 8 |
| P-2 | Analysis repeatable from description | departs | Topics 4, 6 |
| P-3 | Uncertainties on reported quantities | departs | A-06, B-03, C-02; Topics 2, 4 |
| P-4 | Capacitance uncertainty propagated | departs | B-02; Topic 4 |
| P-5 | EDS calibration for x | departs | A-01; Topic 3 |
| P-6 | x = 0 control | departs | B-06, B-07, D-02, D-03; Topic 1 |
| P-7 | Blinding of counting/selection | not enough detail to tell | A-06; Topic 2 |
| P-8 | Alternatives tested by measurement | departs | A-04, A-08, B-10, D-04, D-05; Topic 1 |
| P-9 | Processing steps with parameters | departs | C-01, C-03; Topic 6 |
| P-10 | Raw data for AB claim | complies | C-01; Topic 6 |
| P-11 | Robustness to smoothing window | departs | C-03, C-07; Topic 6 |
| P-12 | Evidence matched to causal claims | departs | D-04, D-05 |
| P-13 | Independent lines of evidence | complies | A-07, D-05; note: TEM and transport both trend with x |
| P-14 | Abstract no stronger than body | departs | D-02, D-06, B-11 |
| P-15 | Same value throughout | departs | A-13, B-03 (error bars), Topic 7 |
| P-16 | Derived numbers recomputable | complies | B-03, B-05, C-02, C-05 |
| P-17 | Figures show what text says | departs | B-03, A-11; note: truncated axis Fig. 4e; Fig. 3h axis |
| P-18 | Separate panels distinct | complies | C-04; note: traces in Figs. 5d, S10a differ in fine detail |
| P-19 | Sample size and unit stated | complies | A-06, B-03; note: wires and devices stated |
| P-20 | Effect sizes with uncertainties | departs | A-06, B-04; Topic 5 |
| P-21 | Representative and sweep choices disclosed | departs | B-03, A-14; Topic 5 |
| P-22 | Scatter vs claimed difference | not enough detail to tell | B-04; Topic 5; note: n = 2 |
| P-23 | FIB damage considered | not enough detail to tell | A-10, A-14 |
| P-24 | Imaging conditions for contrast claims | not enough detail to tell | A-05, A-09, A-10 |
| P-25 | Counting protocol for defect density | departs | A-06; Topic 2 |
| P-26 | EDS quantification stated | departs | A-01, A-11 |
| P-27 | Projection effects in EDS | not enough detail to tell | A-11 |
| P-28 | Interface composition measured | departs | A-12; Topic 3 |
| P-29 | Strain state / misfit dislocations measured | departs | A-08, D-03 |
| P-30 | Ohmic contacts, contact resistance | complies | B-01, B-02; note: linear I-V; Rs values not given |
| P-31 | Fit range, bias, capacitance stated | departs | B-02; Topic 4; note: fit range missing |
| P-32 | Both sweeps, rate, hysteresis | departs | B-09; Topic 4; note: both sweeps; rate missing |
| P-33 | AB area, h/e vs h/2e, UCF separation | departs | C-02, C-03, C-05; Topic 6 |
| P-34 | Fit-parameter correlations | not enough detail to tell | B-02 |
| P-35 | Image selection and processing for counts | not enough detail to tell | A-06 |
| P-36 | Independent replicates; spread vs properties | departs | B-04, D-04; Topics 1, 5 |
| P-37 | Literature comparison like for like | not enough detail to tell | B-06; note: source inaccessible |
| P-38 | Band alignment considered for Vth | departs | B-10 |
| P-39 | 20% capacitance correction justified | departs | B-02 |
| P-40 | Field alignment and remanence | not enough detail to tell | C-03, C-07 |
| P-41 | Lock-in output, excitation, frequency | departs | Topic 6; note: not stated |
| P-42 | Electron temperature | not enough detail to tell | Topic 6 |

## Effect on verdicts

No verdict changed.
