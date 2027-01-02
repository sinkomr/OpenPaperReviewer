# Phase 5: Methods deep-dive

## Topic 1: Longitudinal magnetoresistance and current jetting

**What the paper does.** Two opposite voltage pairs on soldered-indium Hall bars (p28); one three-pair test on an x=0.4 crystal (S.VI); angle sweep (Fig. 6); DC/AC comparison (S.VII).

**What standard practice requires.** Potential probes at several positions on each sample that carries the claim [C-006, C-008].

**Assessment.** Gap. The sweeps to 14.5 T, many temperatures and two geometries are a good data set. The high-mobility samples (x=0.26: μ≈9 m²/Vs from ρ and nH) were not probe-tested.

**Claims affected.** D-03, D-06, D-07, D-12.

**What would close it.** Squeeze test on samples I-III with contact geometry and dimensions given.

## Topic 2: Hall analysis and Berry curvature

**What the paper does.** Takes the high-field plateau of ρyx as ρAHE, Eqs. S4-S5.

**What standard practice requires.** Fit of the conductivity tensor with ordinary carriers plus the anomalous term [C-001], with multi-carrier alternatives shown.

**Assessment.** Gap. The values do not follow from the plotted inputs by factors of about 200 to 1000; no multi-band fit is shown; no uncertainties.

**Claims affected.** C-01 to C-05.

**What would close it.** Table of ρyx, ρxx, n and F_z with units; the two-carrier fits.

## Topic 3: Quantum-oscillation analysis

**What the paper does.** Second-derivative background removal, fan plots, LK fit, thermal damping, rotation study on sample III.

**What standard practice requires.** Stated index convention, fit range limited to resolved oscillations, consistent parameters [C-004].

**Assessment.** Mixed. The rotation study and the temperature-dependent amplitude are sound evidence for a small 3D pocket. The phase analysis indexes extrema where damping leaves nothing to resolve, states no convention, and uses parameters that differ between text and Fig. 9.

**Claims affected.** E-02, E-04, E-06, E-07, E-10.

**What would close it.** Show subtracted data with marked extrema and fit all with one parameter set.

## Topic 4: Composition series, controls and characterization

**What the paper does.** Bridgman series over 0≤x≤1; characterization cited to earlier work [C-007].

**What standard practice requires.** Measured x and Cr content with uncertainties per sample; controls outside the claimed window.

**Assessment.** Gap. The broad series is a strength, but no sample table or x uncertainty is given, the x=0.24 control shows the signatures, and no x>0.45 sample is shown in B∥E. Cr content is stated inconsistently.

**Claims affected.** A-02, A-03, B-02, C-03.

**What would close it.** Sample table; identical measurements on x≈0.15 and x≈0.6.

## Topic 5: Calculations

**What the paper does.** OpenMX, 64-atom supercells, reduced Pb spin-orbit strength, selected configurations.

**What standard practice requires.** Configuration statistics for disordered alloys.

**Assessment.** Gap for the alloy-level statement; the method for locating nodes in a given cell follows earlier work [C-003].

**Claims affected.** B-01, E-11.

**What would close it.** Fraction of configurations with Weyl points versus x and cell size; E_F used in Fig. 10B.

## Topic 6: Data availability and internal consistency

**What the paper does.** No data or code statement.

**What standard practice requires.** Data or a stated route to them.

**Assessment.** Gap. Inconsistencies (sample labels, depth at 310 K, axis units, Cr content, reference numbering) cannot be resolved without data.

**Claims affected.** C-04, D-10, D-11, A-02.

**What would close it.** Deposit raw traces.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Noise and sample count | departs | D-10, D-13; Topic 4 |
| P-2 | Same samples and values | departs | A-02, D-10, E-02; Topic 6 |
| P-3 | Controls | departs | B-02, C-03; Topic 4 |
| P-4 | Uncertainties | departs | C-05, F-04; Topic 2 |
| P-5 | Independent lines of evidence | departs | A-05, B-03 |
| P-6 | Calculation sampling | departs | B-01; Topic 5 |
| P-7 | Recomputable numbers | departs | C-04, D-16, E-03 |
| P-8 | Processing described and robust | departs | E-04; Topic 3 |
| P-9 | Current jetting | departs | D-03, D-07; Topic 1 |
| P-10 | Availability and fit parameters | departs | D-15; Topic 6 |
| P-11 | Fermi surface separates nodes | departs | B-02, D-03, E-06 |

## Effect on verdicts

No verdict changed.
