# Phase 5: Methods deep-dive

## Topic 1: Static SHG and its bound
**What the paper does.** Normal-incidence rotational-anisotropy SHG at 5 K with ZnTe as reference (Fig. 1b), giving chi2 < 0.5 pm/V (p. 2).
**What standard practice requires.** The reference value and optical corrections stated with the bound (unverified judgement, P-26).
**Assessment.** The null is sound at the sensitivity shown. Gap: the number cannot be reconstructed.
**Claims affected.** A-03, G-07.
**What would close it.** ZnTe value, Fresnel and absorption factors, noise level.

## Topic 2: TFISH heterodyne detection
**What the paper does.** THz pump, 800 nm probe, SH intensity, lock-in on the pump, Fourier transform (Figs. 1e,f). The field-scaling analysis (Fig. 3a) is a clear and sound test: an Omega term linear in field against a 2Omega term quadratic in field.
**What standard practice requires.** Exclusion of every other static or stray SH field that can interfere; surface SHG does so in a centrosymmetric crystal [C-001].
**Assessment.** Gap. No centrosymmetric control, sample rotation, THz polarity reversal or Omega-phase analysis is shown. Normal incidence is stated (p. 4), which removes an ideal-surface term. The static field needed is small: of order 1e-4 to 1e-3 of the peak phonon-induced SH intensity (C-02).
**Claims affected.** C-02, F-02, G-02, H-05.
**What would close it.** 180-degree sample rotation with phase-resolved IR(Omega); the same measurement on a centrosymmetric reference with a driven IR mode; cleave and thickness dependence.

## Topic 3: Field-dependence analysis
**What the paper does.** Power-law fits of four FFT amplitudes (Fig. 3a,b).
**What standard practice requires.** Exponent uncertainties and stated fit windows (unverified judgement).
**Assessment.** Sound for IR(Omega) and IR(2Omega). Gap for the Raman-related peaks: window about 120-500 kV/cm, exponents 2.8 and 2.5, and the inferred Raman exponent (0.4-0.7) is not 1.
**Claims affected.** E-01 to E-04.
**What would close it.** Direct field dependence and phase of the 1.2 THz amplitude.

## Topic 4: Symmetry and polar-axis assignment
**What the paper does.** a/c comparison at 150 kV/cm; polar patterns with fits (Fig. 4).
**What standard practice requires.** Tensor analysis with stated geometry and a stated null limit (unverified judgement).
**Assessment.** Gap. Plots carry no angle or axis labels; model and parameters are in the SI; the c-axis floor allows an Omega/2Omega ratio up to about 0.2; cited reports of c-axis polarity [C-003] [C-004] are not discussed.
**Claims affected.** F-01 to F-04.
**What would close it.** Stated tensor elements, alternative-axis fits, a c-axis upper limit, diffraction on the same crystal.

## Topic 5: Temperature series
**What the paper does.** FFT spectra from 25 to 300 K (Fig. 4e).
**What standard practice requires.** Peak areas with noise estimate (unverified judgement).
**Assessment.** Gap at the top of the range: 275 and 300 K are shown x4 without noise estimate.
**Claims affected.** G-03.
**What would close it.** Area and uncertainty of IR(Omega) against temperature.

## Topic 6: Samples, uncertainty and availability
**What the paper does.** Names CVT crystals; states that most error bars are smaller than symbols (Fig. 3).
**What standard practice requires.** Number of crystals, definition of error bars, data availability.
**Assessment.** Gap: none of these is given. The SI was not available.
**Claims affected.** A-01, G-04, G-05.
**What would close it.** Sample list mapped to figures, error-bar definition, data deposit.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 6 |
| P-2 | Analysis detail to repeat | not enough detail to tell | C-04; SI missing |
| P-3 | Uncertainties on quantities | departs | E-01, D-02 |
| P-4 | Uncertainty propagation | departs | A-03 |
| P-5 | Calibration description | not enough detail to tell | Topic 1 |
| P-6 | Control without the effect | departs | Topic 2 |
| P-7 | Guard against expectation | not enough detail to tell | Topic 6 |
| P-8 | Alternatives tested by measurement | departs | C-02, E-04, G-02 |
| P-9 | Processing steps described | not enough detail to tell | C-04 |
| P-10 | Unprocessed data shown | complies | Figs. 1e, 3c |
| P-11 | Features robust to processing | not enough detail to tell | G-03 |
| P-12 | Evidence fits tier-3 claims | departs | H-05 |
| P-13 | Independent lines of evidence | departs | H-05 |
| P-14 | Conclusions match results | departs | H-03 |
| P-15 | Values beyond established limits | complies | E-01 |
| P-16 | Consistent samples and values | complies | 00_extraction.md |
| P-17 | Derived numbers recomputable | departs | E-02, A-03 |
| P-18 | Figures show what text says | departs | F-04, D-04 |
| P-19 | Panels show separate data | complies | B-03, F-01 |
| P-20 | Sample number stated | departs | A-01, G-04 |
| P-21 | Effect sizes with uncertainty | departs | F-01, G-03 |
| P-22 | Analysis choices disclosed | departs | E-01 |
| P-23 | Scatter fits noise | complies | D-01, D-02 |
| P-24 | Surface static SH excluded | departs | Topic 2 |
| P-25 | Geometry stated for selection rules | departs | Topic 2 |
| P-26 | Bound tied to reference value | departs | Topic 1 |
| P-27 | Raman drive channels compared | departs | Topic 3 |
| P-28 | Null with detection limit | departs | F-01, F-03 |

## Effect on verdicts
No verdict changed in Phase 5. Phase 7 later changed E-03 and H-02 (07_verification.md).
