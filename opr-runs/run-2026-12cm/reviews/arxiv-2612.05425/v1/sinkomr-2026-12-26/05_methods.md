# Methods deep-dive

## Topic 1: Fluctuation-spectrum model

**What the paper does.** Fits kBT/(σq² + κq⁴) to the 1D Fourier spectrum of a TEM contour, separately at low and high q (p.17, S1–S3).

**What standard practice requires.** A spectrum for the quantity measured. For an equatorial contour of a 3D interface it is a spherical-harmonic sum, going as q⁻¹ (tension) and q⁻³ (bending) [C-001], with projection over the imaged depth treated [C-002].

**Assessment.** Gap. The expression is the flat-sheet height spectrum without its area factor (units m⁴). Derivation of the planar contour case: S(q) = (1/L)∫dq_y/2π · kBT/[σ(q²+q_y²)+κ(q²+q_y²)²] = (kBT/2σL)[1/q − 1/√(q²+σ/κ)]. For q ≪ √(σ/κ) this is kBT/(2σLq); for q ≫ √(σ/κ) it is kBT/(4κLq³). With the contour length L missing and the wrong powers, the fitted coefficients scale with size and fit window, which may also produce apparent size laws (hypothesis: a refit with L and the correct powers would test it).

**Claims affected.** A-01, A-04, B-01, B-04, B-05, D-01, D-03.

**What would close it.** Refit every spectrum with the contour form, L = 2πR, and report residuals.

## Topic 2: Time averaging, resolution and dose

**What the paper does.** 0.25 s frame averaging, 1.5 nm Gaussian blur, q up to 6 nm⁻¹, whole-video doses 0.46–17.5 e⁻/Å² (p.4, Table S1).

**What standard practice requires.** Exposure short against τ_q, or a correction for averaging; resolution measured at the dose used.

**Assessment.** Gap. τ_q ≈ 4η/(σq + κq³) with water viscosity gives about 10⁻¹⁰–10⁻¹¹ s for the reported parameters, against 0.25 s. Dynamics slowed by the confinement would need to be about 10⁹-fold. The dose, and the blur if untruncated (S1 gives a 5×5-pixel kernel; pixel size unstated), remove information well above 1 nm⁻¹. The assumptions are water-like viscosity and Gaussian blur before a threshold; the timescale conclusion does not change for a thousandfold change in viscosity.

**Claims affected.** A-02, A-06, F-01.

**What would close it.** A rigid-particle control, spectra versus exposure time and dose rate, mode autocorrelations.

## Topic 3: Contour extraction and static correction

**What the paper does.** Blur, fixed threshold 40, largest contour, resampling, FFT, subtraction of |⟨u_q⟩|², modes n ≥ 2, global motion correction (S1–S2).

**What standard practice requires.** Sub-pixel edge detection with a noise-floor estimate and robustness tests.

**Assessment.** Gap for the threshold and its untested choice. Sound: excluding n = 0 and 1 and subtracting the static shape are appropriate steps and are described. The subtraction removes a fixed shape; it does not remove frame-to-frame noise.

**Claims affected.** A-08, B-02.

**What would close it.** Threshold and blur sweeps; synthetic noisy discs processed identically.

## Topic 4: Liquid cell conditions

**What the paper does.** Drop-casting on 0 nm spacer chips; EELS t/λ criterion 0.9–1.1; maps at the end of sessions (p.16, Fig. S5). DOPC used as a second reference lipid.

**What standard practice requires.** Thickness at the imaged places.

**Assessment.** Gap. The one map shows t/λ 2.7–3.4. The SiN windows are given as about 50 nm (p.4) and as about 100–200 nm (p.5). Measuring thickness at all is a sound step.

**Claims affected.** A-07, B-08.

**What would close it.** t/λ per analysed particle; blank-buffer videos.

## Topic 5: Samples

**What the paper does.** Published preparation routes; concentrations by UV-Vis (p.15–16).

**What standard practice requires.** Characterisation of the batch that was imaged.

**Assessment.** Gap for protein assemblies and micelles: no size distribution or independent structural data. Liposome extrusion is described; the DOPC object shown is about ten times the pore size. Aβ40 was imaged on a different microscope and camera (10 fps, counted mode) from all other samples, confounding species with instrument. No preparation replicates are reported.

**Claims affected.** A-10, B-05, E-03.

**What would close it.** DLS or cryo-EM of each batch, replicates, same instrument for compared species.

## Topic 6: Selection, sample size and uncertainty

**What the paper does.** Plots fitted values per particle with fit-covariance errors; bars for the comparisons (Figs. 4, 7).

**What standard practice requires.** Stated n, selection rules, population summaries, uncertainties that include model and processing choices.

**Assessment.** Gap. No counts or exclusion rules; Figs. 4C and 7 bars appear to be single particles; σ is plotted for particles with no κ (tau, micelles); error bars on neighbouring particles differ by an order of magnitude; fit-covariance errors exclude window, threshold and model choices. Power-law fits include an undeclared offset.

**Claims affected.** C-03, C-04, D-03, D-06, E-01 to E-05.

**What would close it.** A per-particle table with n, window, fit values and exclusions.

## Topic 7: Availability

**What the paper does.** States that a Zenodo deposit will be released on publication; no code (p.22).

**What standard practice requires.** Accessible data and code.

**Assessment.** Gap.

**Claims affected.** F-05.

**What would close it.** Release videos, contours, spectra and scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | particle data and videos | departs | F-05; Topic 7 |
| P-2 | code or repeatable analysis | departs | Topic 7; pixel size, frame count missing |
| P-3 | agreement across sections | departs | B-03, D-05, E-01, E-06 |
| P-4 | recomputed numbers | departs | A-03, B-03, B-08 |
| P-5 | figures match text | departs | A-07, B-02, D-05 |
| P-6 | distinct data per panel | not enough detail to tell | C-03: a Fig. 4C value equals a solution-series point |
| P-7 | null comparison | departs | A-06 |
| P-8 | protection against selection | departs | E-02, E-04 |
| P-9 | alternatives measured | departs | A-06 |
| P-10 | evidence for tier-3 claims | departs | B-04, F-01 |
| P-11 | independent measurement | departs | B-04 |
| P-12 | conclusions match results | departs | F-02 |
| P-13 | values beyond limits | departs | B-07, B-08, C-02 |
| P-14 | processing described | departs | A-08, D-03 |
| P-15 | raw beside processed | departs | A-09 |
| P-16 | robustness to processing | departs | A-08; Topic 3 |
| P-17 | numbers of particles and preparations | departs | Topic 6 |
| P-18 | effect sizes with uncertainty | departs | C-04 |
| P-19 | selection rules | departs | E-02 |
| P-20 | scatter versus error bars | departs | D-01, D-06 |
| P-21 | uncertainty per quantity | complies in part: fit errors given, origin of Fig. 4D–E and pooled values not | Topic 6 |
| P-22 | propagation | departs | D-01 |
| P-23 | pixel size, resolution, noise calibration | departs | A-02, A-08 |
| P-24 | contour-spectrum expression | departs | A-01 |
| P-25 | imaging geometry | departs | A-01 |
| P-26 | exposure versus relaxation | departs | A-06 |
| P-27 | measured resolution at dose | departs | A-02 |
| P-28 | liquid thickness | departs | A-07 |

## Effect on verdicts

No verdict changed.
