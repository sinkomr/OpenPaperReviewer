# Phase 5: Methods

## Topic 1: SAW delay-line characterization and gating

**What the paper does.** 128° YX LiNbO3, Al IDTs with w = g = 4 µm, λ = 16 µm, "delay line length was 4.2 mm", VNA S21 with a gate "centered at 145 ns with a width of 45 ns" (p. 3, Fig. 1b).

**What standard practice requires.** The gate must contain the acoustic arrival t = L/v and exclude the electromagnetic feedthrough at t ≈ 0; [C-001] describes its window as removing electromagnetic crosstalk and triple transit, and [C-002] gives v = 3912 m/s for a Rayleigh SAW on this cut.

**Assessment.** Gap. L/v is about 0.8–1.1 µs, the gate is at 145 ns; the mode velocity from Fig. 1b is 5.1 km/s; the geometry is internally inconsistent (A-03); S21 is plotted in positive dB with different 11th-harmonic levels in Fig. 1b and Fig. 3b.

**Claims affected.** A-03, A-04, A-05, E-02, E-05.

**What would close it.** The mask layout, the time-domain S21, and the SAW velocity from the delay.

## Topic 2: Conventional FMR and Kittel fit

**What the paper does.** Broadband FMR, Lorentzian fit, Kittel fit of five points with γ fixed (pp. 4–5, Fig. 2).

**What standard practice requires.** Fit with uncertainties, a quoted linewidth, damping from ΔH(f), and a magnetization consistent with the film.

**Assessment.** Gap (minor). The five points follow the curve (recomputed within 0.1 GHz), but with one parameter and no error bars; no linewidth, no damping; γ fixed at the free-electron value; 4πMeff = 6.9 kG is unexplained against the saturation of Co and is cited to works that are not measurements of this film (B-02, B-03, G-01). The y-axis label of Fig. 2b is wrong.

**Claims affected.** B-01, B-02, B-03, G-01.

**What would close it.** The ΔH(f) data and fit, Ms from magnetometry.

## Topic 3: Controls and nulls

**What the paper does.** One bare-LiNbO3 reference device, same sweeps (Fig. 3b); three harmonics compared (Fig. 4).

**What standard practice requires.** A control that removes the proposed channel and keeps the alternative. For SAW-driven FMR the field-angle dependence (zero at 0° and 90°) is the fingerprint ([C-001]); a time-domain trace and the S21 phase ([C-001], [C-002]) are expected.

**Assessment.** Sound for the substrate (C-02, C-03). Gap for the headline: the bare device cannot exclude film-mediated electromagnetic coupling; no angle dependence (θ not stated); no phase; no power dependence; 7th and 9th harmonics are inconsistent with the paper's explanation (D-03).

**Claims affected.** C-03, D-04, D-05, E-01, E-02, E-05.

**What would close it.** The angle dependence, a Co film on a non-piezoelectric substrate, and phase and time-domain data.

## Topic 4: Processing of the differential signal

**What the paper does.** Converts dB to linear, subtracts the reference from the bilayer, displays "in logarithmic units" (p. 6–7).

**What standard practice requires.** The formula and normalization stated; raw traces shown; negative differences displayed.

**Assessment.** Gap. A 0 dB floor and positive-only values are not what a log of a difference gives; the bilayer and reference baselines agree to 0.1 dB without a stated normalization; the 3.8 dB of Fig. 4 is reproduced from Fig. 3 only at the low end of the reading range (C-04).

**Claims affected.** C-04, E-04.

**What would close it.** The formula, the raw S21 and the sign convention.

## Topic 5: Consistency between measurements (width, field, frequency)

**What the paper does.** Compares the FMR dip (Fig. 2a) and the SAW peak (Fig. 4) only by their centre fields.

**What standard practice requires.** The driven resonance of a film should have the film's linewidth at the same frequency.

**Assessment.** Gap. The centres agree to within 2 Oe, but the widths are about 130 ± 30 Oe and about 12 ± 3 Oe, a factor of about 10 (6–17). The benchmark is the first-principles argument stated in P-27, marked unverified judgement.

**Claims affected.** D-02, E-05.

**What would close it.** SAW-driven linewidth vs frequency with a stated model of the extra narrowing.

## Topic 6: Statistics, replication and availability

**What the paper does.** One bilayer, one reference, one sweep per trace; no error bars; "Data will be made available on reasonable request."

**What standard practice requires.** Repeat sweeps and devices, noise levels and raw data (P-1, P-19, P-20).

**Assessment.** Gap (Minor on its own).

**Claims affected.** D-02, E-05.

**What would close it.** Raw S21 traces for both devices in a public repository.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 6 |
| P-2 | Analysis repeatable | departs | claim C-04; Topic 4 |
| P-3 | Uncertainty on quantities | departs | claims B-03, D-02; Topic 2 |
| P-4 | Uncertainty carried through | departs | claim B-03, G-01 |
| P-5 | Calibration described | departs | Topic 1 |
| P-6 | Same values everywhere | departs | claims A-03, A-04; Topic 1 |
| P-7 | Numbers recomputable | departs | claims A-04, A-05, D-03 |
| P-8 | Figures show what text says | departs | claims A-04, B-01; Fig. 2b label |
| P-9 | Separate measurements, separate data | not enough detail to tell | claim C-02 |
| P-10 | Control present and null | complies | claims C-02, C-03; Topic 3 |
| P-11 | Alternatives tested | departs | claims D-05, E-01, E-02 |
| P-12 | Evidence proportionate to tier 3 | departs | claims E-05, E-06 |
| P-13 | Independent lines of evidence | departs | claims D-04, E-05 |
| P-14 | Conclusions matched to results | departs | claims E-06, F-01, F-03 |
| P-15 | Values beyond established limits | not enough detail to tell | claim B-03 |
| P-16 | Processing steps described | departs | claims A-05, C-04; Topic 4 |
| P-17 | Unprocessed data shown | departs | claim C-04 |
| P-18 | Robustness to processing | not enough detail to tell | claims A-05, C-04 |
| P-19 | Replication stated | departs | claim D-02; Topic 6 |
| P-20 | Effect sizes with uncertainty | departs | claim D-02 |
| P-21 | Analysis choices disclosed | departs | claims D-01, D-03 |
| P-22 | Scatter fits measurement | not enough detail to tell | claims B-01, D-01 |
| P-23 | Field-angle fingerprint | departs | claims E-01, E-03, E-05; Topic 3 |
| P-24 | Gate consistent with delay | departs | claim A-05; Topic 1 |
| P-25 | Sign and phase of S21 at resonance | departs | claim E-04 |
| P-26 | Harmonics, period, velocity agree | departs | claim A-04 |
| P-27 | SAW and FMR widths agree | departs | claim E-05; Topic 5 |

## Effect on verdicts

No verdict changed.
