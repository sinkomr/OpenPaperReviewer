# Phase 5: Methods deep-dive

## Topic 1: STM/STS imaging and the electronic origin of the contrast

**What the paper does.** Constant-height spectroscopic mapping after setting the tip at VB = 100–1000 mV, It = 0.1–5 nA with a retraction offset Δz; dI/dV (lock-in 0.4–1 mV) or current at VB = 2 mV; topographs "showed no discernible electron-crystal contrast" (Methods p. 15). Two tips and locations reproduce the spectral fluctuations (ED1).

**What standard practice requires.** Contrast shown to be electronic and independent of setpoint and tip state; topograph shown; multiple tips (the reviewer's own standard; C-012, abstract only, supports reproducibility in general).

**Assessment.** Sound for the electronic origin, by the gate, temperature and field dependences; gap in that the topograph is not shown and setpoints change between temperature series (Fig. 3 uses 1 nA; ED8, ED10 use 5 nA, with Δz = −20 pm at 4 K).

**Claims affected.** A-07, D-03, D-04.

**What would close it.** The topograph beside each map, and a temperature series at one fixed tip height.

## Topic 2: Device, stacking order and sample variation

**What the paper does.** One R6G device, fabricated with repeated 350 °C anneals including a final UHV anneal over 10 h (Methods p. 15); Raman monitoring of stacking (ED13), with cracks, wrinkles and a relaxed (Bernal) region in the upper part of the flake. The measured area is not stated relative to these; no second device.

**What standard practice requires.** Stacking confirmed in the region measured; a second device or a statement of the number of locations behind each result (P-20).

**Assessment.** Gap: one device; no post-anneal stacking check at the STM location. The crystal patterns do not follow cracks in the images shown, and ED1 reproduces the spectral range at a second location.

**Claims affected.** B-01, F-04, F-05.

**What would close it.** Raman or atomic-resolution check of stacking at the imaged spot, and replication in a second device.

## Topic 3: Gate-to-density conversion and the link to the transport phase diagram

**What the paper does.** n = n0 + εVG/d and E = E0 + VG/2d with no values given; the STM line is "estimated" onto the (n, E) map of another device (p. 3; Fig. 1e).

**What standard practice requires.** The geometry (d, ε), the offsets and their uncertainty; a quantum-capacitance or tip-gating check for a single-gate device (P-5).

**Assessment.** Gap. The density axis can be recovered from Fig. 1f (≈ 0.33 × 10¹² cm⁻² per volt, d/ε ≈ 17 nm, calculation); the field axis cannot, and the cross-device placement carries E-05.

**Claims affected.** A-01, C-01, E-05.

**What would close it.** The device geometry, E0 from an independent feature, and a statement of uncertainty on n and E.

## Topic 4: Fourier analysis of the crystal

**What the paper does.** FFT with an optional Gaussian mask; two reciprocal vectors from peak positions; a1, a2 = 2π (q1, q2)^−T; nCrystal = 1/|a1 × a2|; θ and misorientation; Bragg amplitude as an RMS over "an empirical local neighborhood" normalized to the mean current (Methods pp. 16–17).

**What standard practice requires.** Stated peak-finding, window and neighborhood size; error bars on nCrystal, θ, amplitudes; unit convention consistent between the formula and the axes (the reviewer's own standard).

**Assessment.** Gap. Method is clear in outline; no error bars in Fig. 2i–k; the neighborhood size is unstated; the formula uses 2π while the plotted FT axes are evidently cycles per nm (a 30 nm period appears at ≈ 0.04 nm⁻¹, not 0.21 nm⁻¹).

**Claims affected.** B-06, C-01, C-03, D-01, D-03.

**What would close it.** Peak-fit uncertainties, the unit convention and the code.

## Topic 5: QPI and the Fermi surface

**What the paper does.** QPI dispersion and 2D maps at VG = −1 V, outside the crystal range, plus faint rings in the crystal range (ED7); the Fermi-level band is bottom-layer and weakly visible (ED3). No Fermi-surface contour is extracted against gate voltage.

**What standard practice requires.** A Fermi-surface extraction at the gates and fields of interest, with candidate vectors compared (P-26).

**Assessment.** Gap relative to what the abstract states ("extracted").

**Claims affected.** A-06, B-06, C-08, C-10.

**What would close it.** QPI-derived Fermi-surface radii at the crystal gate voltages with the crystal vectors overlaid.

## Topic 6: Tip-contact transport

**What the paper does.** After STM, the tip is lowered into contact for a two-terminal Corbino measurement, ≈ 10 kΩ contact resistance, 0.4 mV excitation (Methods p. 16). Temperature not stated.

**What standard practice requires.** A statement of temperature; the temperature dependence at fixed gate for "metallic".

**Assessment.** Sound as a check against an insulator; gap for "metallic transport".

**Claims affected.** A-08, C-09, C-11.

**What would close it.** Conductance against temperature in the crystal range.

## Topic 7: Temperature and field series, replication and statistics

**What the paper does.** Temperature series at two gates (VG = −2.7, −2.3 V) with ~10 temperatures each; field series 0–2.5 T at VG = −2.7 V (one gate voltage), and 0–1 T at −2.3 V. Peak energies in Fig. 4e extracted without a stated procedure; five points in Fig. 4f; hysteresis at one gate voltage; no repeat counts.

**What standard practice requires.** Counts of independent areas and runs; field reversal; relaxation controls; stated sweep order.

**Assessment.** Gap for the interpretive conclusions (E-04, E-06, D-04); the images themselves are clear.

**Claims affected.** B-09, C-06, D-03, D-04, E-02, E-04, E-06.

**What would close it.** Field reversal, zero-field relaxation on the same area, and repeated runs.

## Topic 8: Availability of data and code

**What the paper does.** No data or code availability statement; no ancillary files on arXiv.

**What standard practice requires.** A repository or stated reason (P-1, P-2).

**Assessment.** Gap; the data behind Figs. 2–4 cannot be checked or reanalysed. Doesn't affect any one verdict.

**Claims affected.** none individually.

**What would close it.** Deposit the maps and linecuts and the analysis scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | Topic 8 |
| P-2 | Analysis repeatable | departs | Topic 4, 8 |
| P-3 | Uncertainty on headline quantities | departs | Topic 4; C-01, C-03, E-02 |
| P-4 | Uncertainty carried into derived values | departs | A-01, C-01, E-02 |
| P-5 | Calibration, gate conversion | departs | Topic 3; A-01 |
| P-6 | Control where effect absent | complies | outside-range maps (Fig. 2a, b, g, h); A-03 |
| P-7 | Protection against selection | not enough detail to tell | Topic 7 |
| P-8 | Alternatives tested | departs | C-05, C-08, E-03, E-06 |
| P-9 | Processing steps described | complies in part | Topic 4 |
| P-10 | Raw alongside processed | departs | A-07; Topic 1 |
| P-11 | Robustness to processing choices | not enough detail to tell | E-02; Topic 4 |
| P-12 | Evidence matched to tier-3 claims | departs | C-05, C-11, F-04, F-05 |
| P-13 | Independent lines of evidence | departs | C-11, E-05, F-05 |
| P-14 | Conclusions matched to results | departs | F-05 |
| P-15 | Values beyond established limits | complies | E-03 (g = 16 discussed); no impossible value |
| P-16 | Consistent samples and values | complies in part | A-09; C-03; D-01 (3.1 vs 3.3 K); ED10f −2.55 V against −2.57 V |
| P-17 | Recomputable numbers | complies | B-02, C-01, E-02 recomputed |
| P-18 | Figures show what the text says | departs | E-06 (ED12 against text); Topic 4 (units) |
| P-19 | Separate panels show separate data | complies | Figs. 2–3 against ED5–9 compared; no duplication seen |
| P-20 | Number of independent units | departs | Topic 2, 7 |
| P-21 | Effect sizes not thresholds | departs | C-06, C-07 |
| P-22 | Analysis choices disclosed | departs | Topic 7 |
| P-23 | Scatter fits the measurement | complies in part | Fig. 4f (χ² 2.5/4); Fig. 2j scatter wider than text |
| P-24 | Electronic origin of contrast | complies in part | A-03, A-07; Topic 1 |
| P-25 | Peak extraction with uncertainty | departs | Topic 4 |
| P-26 | Fermi surface at the same conditions | departs | C-08, C-10; Topic 5 |
| P-27 | Field response separated from spin, Landau, density; reversal | departs | E-03, E-06, F-02 |
| P-28 | Pomeranchuk-like behavior supported by thermodynamics | departs | D-04 |

## Effect on verdicts

No verdict changed.
