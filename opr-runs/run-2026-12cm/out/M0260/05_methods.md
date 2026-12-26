# Phase 5: methods

## Topic 1: peel test and energy balance

**What the paper does.** 90° steady-state peel, translating stage, side camera, Γ = F/b (§4.1).

**What standard practice requires.** Bending dissipation in a yielding peel arm is estimated or excluded [C-002].

**Assessment.** Sound: constant angle, steady plateau, wide velocity range, several substrates. Gap: the 127 µm aluminium foil is bent to surface strains of 0.9–2.2 % (C-01); no correction, no foil properties beyond E_b, no force calibration.

**Claims affected.** C-01, B-04, D-05.

**What would close it.** Foil bend–release or tensile test; subtraction of bending work.

## Topic 2: constitutive input to the fibril model

**What the paper does.** Uniaxial curves (Fig. 8), rescaled by A(rate) (Fig. 5).

**What standard practice requires.** Curves covering the strains and rates applied, and any free factor stated [C-001].

**Assessment.** Gap. Required rates reach about 14 s⁻¹ and strains 7.2; data reach 1.4 s⁻¹ (5.29 strain) or 7.04 at 0.01 s⁻¹. The text gives 0.05–1 s⁻¹ while Fig. 8 shows 0.01–1.4 s⁻¹.

Recomputation (calculation). Vector paths of Figs. 8, 15, 17a,b were calibrated on the axis ticks. "Bound" is a0∫σdε on the highest measured curve whose rate does not exceed V ε_f/l_s, ending at ε_f or at the curve's last point; a0 = 1.2 mm. Because stress rises with rate and is positive, this is below the Eq. 7 value.

| V (mm/s) | Γ (J/m²) | ε_f | l_s (mm) | rate (s⁻¹) | curve (s⁻¹), strain used | bound (J/m²) | Γ_EFM plotted |
|---|---|---|---|---|---|---|---|
| 0.05 | 905 | 3.3 | 6.35 | 0.026 | 0.01, 3.3 | 472 | 300 |
| 0.1 | 1033 | 3.9 | 6.31 | 0.062 | 0.01, 3.9 | 611 | 500 |
| 0.5 | 1367 | 4.7 | 5.70 | 0.41 | 0.1, 4.7 | 1259 | 1050 |
| 1 | 1591 | 5.5 | 5.31 | 1.04 | 1.0, 5.5 | 2484 | 1320 |
| 1 | 1682 | 5.6 | 5.23 | 1.07 | 1.0, 5.6 | 2566 | 1450 |
| 1 | 1922 | 5.8 | 4.40 | 1.32 | 1.0, 5.8 | 2735 | 1680 |
| 5 | 2162 | 6.3 | 4.50 | 7.0 | 1.4, 5.29 | 3158 | 1980 |
| 5 | 2279 | 6.5 | 4.16 | 7.8 | 1.4, 5.29 | 3158 | 2350 |
| 5 | 2437 | 6.6 | 4.20 | 7.9 | 1.4, 5.29 | 3158 | 2350 |
| 10 | 2774 | 6.8 | 4.80 | 14 | 1.4, 5.29 | 3158 | 2860 |
| 10 | 2807 | 7.0 | 5.00 | 14 | 1.4, 5.29 | 3158 | 3000 |
| 10 | 3312 | 7.2 | 7.01 | 10 | 1.4, 5.29 | 3158 | 3560 |

With rate rescaling (exponent 0.15) and linear strain extrapolation the values for 5 and 10 mm/s become about 5600–7700 J/m², two to three times the plotted ones. This last step is an extrapolation and no verdict rests on it.

**Claims affected.** C-02, C-03, C-08.

**What would close it.** Publish the per-point inputs and integrals.

## Topic 3: image-derived shape metrics

**What the paper does.** α, e, R_c, l_s, ε_f from side views (Figs. 14, 16–19).

**What standard practice requires.** A repeatable extraction procedure and stated error bars (judgement).

**Assessment.** Definitions are drawn clearly. Gap: manual or automatic extraction, number of images, meaning of error bars and specimen numbers are not stated; l_s is used both as a geometric length and as the damaged-zone size.

**Claims affected.** C-04, D-01, D-02, D-04.

**What would close it.** Procedure, repeatability test, specimen counts.

## Topic 4: microscopy and the foaming mechanism

**What the paper does.** Optical and in-situ SEM imaging under strain (§3); tomography for morphology.

**Assessment.** Sound for showing surface debonding and intact spheres. Gap: no volume strain, no bulk imaging under strain, no observation of damage during peel.

**Claims affected.** A-05, A-08, D-07.

**What would close it.** In-situ tomography or volumetric strain.

## Topic 5: controls

**Assessment.** Good: four silane or primer levels and two repositioning series separate interfacial and history effects. Gap: no unfilled-matrix or non-debonding control; no temperature series in peel.

**Claims affected.** A-02, E-01, D-03.

**What would close it.** Matrix-only tape; peel over temperature.

## Topic 6: data and supplementary material

**Assessment.** Gap: the ESI is cited for the simulation and recovery data but is not part of arXiv v1; data beyond it are on request; no code.

**Claims affected.** D-06, E-05.

**What would close it.** Deposit ESI and data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability stated | complies | Topic 6 |
| P-2 | Analysis reproducible | departs | C-02; Topic 3 |
| P-3 | Uncertainties carried through | departs | C-05; Topic 3 |
| P-4 | Calibrations described | not enough detail to tell | Topic 1 |
| P-5 | Control without mechanism | departs | A-02, E-01; Topic 5 |
| P-6 | Alternatives tested | departs | E-01, D-07 |
| P-7 | Independent lines of evidence | departs | D-03, B-09 |
| P-8 | Conclusions match results | departs | E-03, E-04 |
| P-9 | Numbers consistent | departs | B-05, D-04, D-08, D-10 |
| P-10 | Replicates and scatter | not enough detail to tell | Topic 3; C-04 |
| P-11 | Peel-arm dissipation | departs | C-01; Topic 1 |
| P-12 | Constitutive data cover use | departs | Topic 2 |
| P-13 | Prefactor stated | departs | C-02, D-05, D-10 |
| P-14 | Volume change measured | departs | A-08; Topic 4 |
| P-15 | Surface observations checked in bulk | departs | A-05; Topic 4 |

Consistency points not tied to a claim: σ̄ is printed as "∼ 400 MPa" (400 kPa fits Eq. 16 and the curves); §6.5 cites Fig. 17a for α (Fig. 17e); §2.2 says "more than ten times their initial length" while Fig. 8 ends near eight times; the Fig. 8 rates differ from the text.

## Effect on verdicts

No verdict changed.
