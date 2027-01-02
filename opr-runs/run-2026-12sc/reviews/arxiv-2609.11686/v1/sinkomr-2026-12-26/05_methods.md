# Phase 5: Methods

## Topic 1: GHz pulse-echo measurement

**What the paper does.** Sputtered ZnO mixed-mode transducers on (001); echo phase and amplitude against temperature (p. 2); six frequencies per compound.

**What standard practice requires.** Velocity, sample thickness, echo selection, power or heating checks, and how echo amplitudes become Δα.

**Assessment.** Sound where visible: the peak is well above noise, two compounds behave differently on the same technique. Gap: velocity, thickness, power and echo treatment are not in the main text; they may be in the SI.

**Claims affected.** A-01, B-01, C-01.

**What would close it.** The SI, with these items.

## Topic 2: Modulus step and attenuation amplitude

**What the paper does.** Quotes 60 and 10 ppm (p. 2) and draws bars in Fig. 2 spanning 72 and 6.9 ppm.

**What standard practice requires.** A stated construction with uncertainty, and a check that step, velocity and attenuation amplitude agree (Eq. 1) [C-002].

**Assessment.** Gap. The two sets of values differ; no velocity is given. For CsV3Sb5 at 0.83 GHz, v = 2.5 km/s and Δv/v = 30 ppm: (Δv/v)(ω/v) = 3e-5 × 5.2e9 s⁻¹ / 2500 m/s = 63 m⁻¹ = 0.63 Np/cm, times x/(1+x²) ≤ 0.5. With the factor 2 of Eq. 1 the refit is self-consistent at this velocity; without it the needed velocity halves. A DFT c33 ≈ 32 GPa [C-010] with an assumed density of 6.1 g/cm³ gives 2.3 km/s.

**Claims affected.** A-02, C-01, C-09.

**What would close it.** Measured velocities, one step value per compound, and the convention for α.

## Topic 3: The fit (reconstructed from the paper's figure)

**What the paper does.** Fits Eqs. 1–3 to six frequencies at once; reports τN = 25 ps; other parameters in the SI (p. 4).

**What standard practice requires.** All parameters, the window, weighting, uncertainties and residuals.

**Assessment.** The main number is reproducible at exponent 1/2, with gaps in description. Method of this review: the curves of Fig. 4 are vector graphics, so data and model traces were converted back to (T, Δα) using the axis ticks. Model used: Δα = Pω²τ/(1+ω²τ²) − Anω² tanh(Δ(T)/2kBT), τ = τ0(1 − T/Tc)^−n, LK term zero above Tc, Gaussian spread σ of Tc (41-point quadrature), unweighted least squares on a uniform temperature grid. The window "near the peak" is 2.0–2.85 K, clipped at Δα > −1.19 Np/cm; "full" is 0.35–2.85 K. Figures from these fits:

| Fit | τ0 (ps) | Δ0/kBTc | rms (Np/cm) |
|---|---|---|---|
| paper's model curves, full, sharp Tc | 25.4 | 1.21 | 0.021 |
| paper's model curves, full, σ = 26.5 mK | 25.15 | 1.21 | 0.0016 |
| data, full, n = 1/2 | 26.3 | 1.19 | 0.082 |
| data, full, n = 1 | 12.2 | 1.21 | 0.126 |
| data, near peak, n = 1/2 | 24.5 | 1.66 | 0.029 |
| data, near peak, n = 1/2, gap fixed 1.764 | 24.4 | 1.76 | 0.029 |
| data, near peak, n = 1 | 4.1 | 3.55 | 0.077 |

With n scanned, the rms is lowest at n = 0.4–0.5, where τN is 25–35 ps. The reconstruction is a check, not the authors' fit: their parameter list was not available.

**Claims affected.** C-03, C-04, C-05, C-06, D-07.

**What would close it.** The parameter table with uncertainties, the Tc distribution, and the alternative-exponent fit with residuals.

## Topic 4: Controls and consistency between observables

**What the paper does.** RbV3Sb5 as a comparison without a peak (Fig. 3b); shear sound as a symmetry control (SI).

**What standard practice requires.** A null control, and for a relaxation process, velocity and attenuation described by the same times.

**Assessment.** The RbV3Sb5 measurement is a useful control for technique artefacts. It is not an independent test of the mechanism, since its parameters differ and its suppression calculation is in the SI. The velocity dispersion predicted by τN (half recovery at 1 − T/Tc ≈ 0.025 at 1 GHz and 0.14 at 2.4 GHz) is the most direct unused test in the main text.

**Claims affected.** A-05, B-06, C-10.

**What would close it.** c33(T) at all frequencies overlaid with the prediction.

## Topic 5: Scattering-time estimates

**What the paper does.** τel ≈ 0.6 ps from Drude; τin ≈ 26 ps from thermal transport (p. 5).

**What standard practice requires.** Inputs, formula, channel and uncertainty [C-001].

**Assessment.** Gap. Neither derivation is in the main text. The comparison with τN is good to an order of magnitude at best.

**Claims affected.** D-01 to D-06.

**What would close it.** The inputs and error budget.

## Topic 6: Availability and replication

**What the paper does.** Data link (p. 6); second sample in SI.

**What standard practice requires.** Accessible data and analysis code; the number of samples.

**Assessment.** A repository is named (not opened here). No code statement. The SI is not on arXiv, so parameters, replication and controls cannot be checked.

**Claims affected.** B-03, B-06, E-08.

**What would close it.** Post the SI and fitting code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data, code, SI | departs | Topic 6 |
| P-2 | uncertainties | departs | C-05, D-05 |
| P-3 | controls, alternatives | not enough detail to tell | Topic 4 |
| P-4 | processing and robustness | not enough detail to tell | Topic 3 |
| P-5 | evidence for symmetry | complies | D-07, D-08 |
| P-6 | internal consistency | departs | A-02, C-08, C-09, D-03 |
| P-7 | sample number | not enough detail to tell | B-03 |
| P-8 | amplitude against jump | not enough detail to tell | C-01; Topic 2 |
| P-9 | exponent | complies | C-06 (reproduced here) |
| P-10 | velocity against attenuation | not enough detail to tell | A-05; Topic 4 |
| P-11 | broadening and background stated | departs | C-04 |
| P-12 | scattering times | departs | D-04, D-05 |

## Effect on verdicts

No verdict changed in this phase. Phase 7 later changed C-04 and D-05 (see 07_verification.md).
