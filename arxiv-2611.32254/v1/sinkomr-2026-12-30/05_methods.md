# Phase 5: Methods deep-dive

## Topic 1: Ultrasound velocity measurement and reproducibility
**What the paper does.** Phase-comparison method, 30 MHz, LiNbO3 transducers (Sec. II).
**What standard practice requires.** For a field effect obtained by subtracting two temperature sweeps: a measured sweep-to-sweep reproducibility, a repeated zero-field sweep or a field sweep at fixed temperature (unverified judgement; Ref. [7] not opened [C-018]).
**Assessment.** Gap. Single sweeps are smooth to a few ppm, and the Ct effect is ordered in field. No repeat is shown. The H = 0 values in the Fig. 1 insets and Fig. 2 differ at 3 K by 146 ppm (C11) and 285 ppm (Ct) and agree at 29.5 K. The 3 K to 29.5 K change is 0.146 vs 0.106 GPa for C11 and 0.036 vs 0.052 GPa for Ct. C11 differences show slow excursions of up to 15 ppm. C44 and, less, C11 show small steps at H = 0.
**Claims affected.** A-01, C-03, F-05.
**What would close it.** Overlaid repeat sweeps with their differences; the run history behind Figs. 1 and 2.

## Topic 2: Construction of the bulk modulus
**What the paper does.** CB = C11 − (4/3)Ct, with smooth fits to C11(T) at each field (Sec. III).
**What standard practice requires.** The derived quantity follows from the stated inputs, with their uncertainties.
**Assessment.** Gap. The plotted ΔCB/CB is −(4/3)(Ct/CB)ΔCt/Ct at every one of 108 points; the measured C11 field differences do not appear (claim D-01). The sensitivity is large: ΔCB/CB = 1.404 ΔC11/C11 − 0.404 ΔCt/Ct, so a 10 ppm error in ΔC11 is 14 ppm in ΔCB, against a claimed effect of 13–27 ppm. Inputs: C11 = 276.39, Ct = 59.69, CB = 196.80 GPa at 3 K.

| ΔC11/C11 assumed (ppm) | ΔCB/CB at 3 K, 3 T | 5 T | 7 T |
|---|---|---|---|
| 0 (as plotted) | 12.5 | 19.9 | 26.6 |
| measured (−7.7, −0.9, +0.1) | 1.8 | 18.5 | 26.8 |

**Claims affected.** D-01, D-02, D-03, D-04, E-03.
**What would close it.** The fitted C11 curves and a Fig. 4 recomputed from them, with an error band.

## Topic 3: Symmetry channels in a magnetic field
**What the paper does.** Treats C11, Ct and CB as cubic A1g/Eg moduli at H ∥ [110].
**What standard practice requires.** The moduli must be labelled by the symmetry of crystal plus field. A [110] field leaves at most orthorhombic symmetry for the field-induced stiffness (derivation in claim D-05).
**Assessment.** Gap. The C11 and Ct modes are then C33 and C66 of the frame [110], [1-10], [001], and their combination is not fixed to be the bulk modulus. The induced anisotropy is of the same order as the signal until shown otherwise.
**Claims affected.** D-05, D-06, D-07, F-02.
**What would close it.** Other field directions, more modes, or a direct bulk measurement such as magnetostriction.

## Topic 4: Electrodynamic and length-change terms
**What the paper does.** Attributes the whole field dependence to the electronic and magnetic free energy.
**What standard practice requires.** Estimate or correct the Lorentz-force stiffening of sound in a conductor and the field-induced length change (unverified judgement [C-018]).
**Assessment.** Gap, of limited weight for Ct.

Calculation (this review). A uniform field B perpendicular to k (longitudinal wave) or along k (transverse wave) in a conductor adds
Δ(ρv²) = (B²/µ0) / (1 + β²), with β = ω ρ0 / (µ0 v²).
It follows from the induction equation ∂b/∂t = ∇×(∂u/∂t × B) + (ρ0/µ0)∇²b for a plane wave. Units: B²/µ0 in Pa; ω ρ0/(µ0 v²) = s⁻¹ (m² s⁻¹)/(m² s⁻²) = 1.
Inputs: ρ0 = 80 µΩ cm (order of magnitude from Ref. [5] [C-001]), ω = 1.885 × 10⁸ s⁻¹, B = 7 T, B²/µ0 = 3.90 × 10⁷ Pa.
- C11 mode: v = 5630 m/s, β = 3.8, term = 141 ppm / 15.4 = 9 ppm.
- Ct mode: v = 2670 m/s (low T), β = 16.8, term = 653 ppm / 283 = 2 ppm.
It scales as B²: C11 1.7, 4.7, 9.2 ppm and Ct 0.4, 1.2, 2.3 ppm at 3, 5, 7 T. With ρ0 between 64 and 96 µΩ cm the 7 T C11 term is 6–14 ppm. Assumptions: isotropic conductivity at its zero-field value, magnetization neglected.

The term stiffens, so it does not explain the Ct softening. For the C11 mode it is comparable with the claimed bulk hardening, and it is direction dependent, which is one concrete reason the cubic decomposition need not hold. The magnetostrictive length change enters the velocity obtained from a phase condition and is not discussed; its size for this alloy was not found.
**Claims affected.** F-01, D-05.
**What would close it.** Stated corrections, with the measured ρ(B) and magnetostriction.

## Topic 5: Uncertainty and statistics
**What the paper does.** Quotes values to 0.1 ppm with no uncertainty; one sample; number of runs not stated.
**Assessment.** Gap (Topic 1). The three-field ordering of Ct is convincing as a trend; a linear or other field law cannot be chosen from three fields.
**Claims affected.** C-04, D-04, E-03, E-04.
**What would close it.** Error bands from repeats.

## Topic 6: Samples
**What the paper does.** Floating-zone crystals as in Ref. [5]; one composition.
**Assessment.** Sound as to provenance; the number and size of specimens and the orientation accuracy are not stated.
**Claims affected.** none.
**What would close it.** Specimen dimensions, echo used, orientation error.

## Topic 7: Data availability
**What the paper does.** No statement.
**Assessment.** Gap. The vector figures allowed marker positions to be recovered for this review, but the fitted C11 curves are not available.
**Claims affected.** D-01.
**What would close it.** Deposit the C11(T,H), Ct(T,H) tables and the fit.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data available | departs | Topic 7 |
| P-2 | analysis repeatable | departs | Topic 2 |
| P-3 | uncertainties stated | departs | Topic 5 |
| P-4 | uncertainty propagated | departs | Topic 2 |
| P-5 | calibrations described | not enough detail to tell | Topic 1 |
| P-6 | null or repeat comparison | departs | Topic 1 |
| P-7 | alternatives tested | departs | Topic 4 |
| P-8 | independent evidence | departs | claim D-06 |
| P-9 | conclusions match results | departs | claims D-02, E-07 |
| P-10 | processing described | departs | Topic 2 |
| P-11 | unprocessed data shown | complies | Figs. 2, 3 |
| P-12 | robust to processing | departs | claim D-03 |
| P-13 | values consistent | departs | Topic 1 |
| P-14 | numbers recomputable | departs | claims D-04, E-03 |
| P-15 | figures match text | complies | claims C-01 to C-05 |
| P-16 | separate data distinct | departs | claim D-01 (Fig. 4(b) is Fig. 3(b) rescaled) |
| P-17 | sample and run numbers | departs | Topic 6 |
| P-18 | effect sizes with uncertainty | departs | Topic 5 |
| P-19 | analysis choices disclosed | departs | Topic 2 |
| P-20 | scatter fits precision | not enough detail to tell | Topic 1 |
| P-21 | length-change correction | departs | Topic 4 |
| P-22 | Lorentz-force term | departs | Topic 4 |
| P-23 | symmetry in field | departs | Topic 3 |
| P-24 | steps and reproducibility | departs | Topic 1 |

## Effect on verdicts

No verdict changed.
