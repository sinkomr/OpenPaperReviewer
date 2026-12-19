# Phase 5: Methods deep-dive

## Topic 1: Growth, substrate and the missing substrate control

**What the paper does.** PLD from a Sr2Ta2O7 target onto TiO2-terminated STO(001) at 600-750 C and 1e-5 to 1e-3 Torr; the optimum is 750 C and 3e-5 Torr (Sec. II, S1, S2). The growth atmosphere is the oxygen-deficient condition that also reduces STO.

**What standard practice requires.** A film whose properties are attributed to a layer on STO needs a control that separates the layer from the substrate: a bare substrate put through the same heating and pressure, or the same film on a non-STO insulator. C-001 did the second (GdScO3, LSAT) and C-002 used LSAT "to exclude interface conduction".

**Assessment.** Gap. No bare-substrate or alternative-substrate control is reported. This matters because the paper's own thickness trend (Fig. 3d) shows parallel conduction, and C-001 shows the low resistivity is a substrate/interface effect.

**Claims affected.** B-03, B-04, B-07, C-01, C-05, D-08, E-05, E-06, F-01.

**What would close it.** STA on LSAT or GdScO3 and a bare STO substrate annealed at 750 C in 3e-5 Torr, each measured with rho(T), MR and Hall.

## Topic 2: Structure and chemistry

**What the paper does.** XRD, rocking curves, phi-scans, one RSM, AFM and XPS (Fig. 1, 2, S3-S6). Constant FWHM of 0.08 deg, c constant with thickness, roughness below 1 nm, Ta4+ up to 10.7%.

**What standard practice requires.** Substrate rocking-curve reference, RSM on more than one film, quantified composition, XPS with uncertainties and awareness of probe depth (P-3, P-5).

**Assessment.** Sound for the structural conclusions (A-01, A-03, A-04), with gaps in quantification (A-02, A-05) and a theoretical, not measured, bulk lattice parameter for the strain (A-06 context). The Ta4+ fraction and the Hall density agree with one another (1.7e21 versus 2e21 cm-3), a consistency the paper does not state.

**Claims affected.** A-01 to A-06.

**What would close it.** Substrate FWHM, a second RSM, cation ratio.

## Topic 3: Resistivity and what it measures

**What the paper does.** rho(T) in six films, two pO2, two Td (Fig. 3); a Fermi-liquid fit (Eq. 1, Table S1).

**What standard practice requires.** For a layer on a conducting substrate, sheet resistance of the stack must be separated into channels before rho and RRR are called film properties (C-001).

**Assessment.** Gap with an internal inconsistency: the text recognizes parallel conduction (B-05) but then treats RRR as a defect metric (B-04) and fits rho(T) as an intrinsic Fermi-liquid (B-07). Text and Table S1 disagree on A and B; text and caption disagree on the number of orders of magnitude (B-02); rho0 of 22.3 and 32.5 nm are identical in Table S1. Thickness labels differ (41.2 versus 44.6 nm).

**Claims affected.** B-02, B-03, B-04, B-07.

**What would close it.** Topic 1 controls and a corrected, consistent Table S1.

## Topic 4: Magnetoresistance and the weak antilocalization analysis

**What the paper does.** MR to 9 T (Fig. 4); magnetoconductance converted with measured rho_xx and rho_yx (Fig. 5a); HLN with a free amplitude alpha (reported about 1e6), B_phi, B_so and a D B^2 term, fitted up to 5-6 T.

**What standard practice requires.** An amplitude of order e2/(pi h), a diffusive check using hbar k_F mu / e, fits at fields below the transport field, a test of the spin-relaxation mechanism, and a stated mass, temperature and thickness for alpha_R (P-24 to P-28; C-002, C-003).

**Assessment.** Gap, and the most consequential one. The fitted amplitude is 1e6 times the expected correction, the mean free path implied by the Hall mobility (about 200 nm at 100 K) exceeds l_so and l_phi, the field range runs to 5-6 T, and the mechanism and mass are unstated. The fits follow the data (D-02), which does not distinguish a quantum correction from a classical MR.

**Claims affected.** C-05, D-01 to D-11, F-01, F-03.

**What would close it.** Constrained refit, parallel-field MR, a DP test and a stated mass.

## Topic 5: Hall effect and the three-carrier fit

**What the paper does.** Antisymmetrized Rxy; single-band analysis above 100 K (Fig. 6b, S9); three-carrier fit below 20 K with s_2DEG = +1, n_STA and mu_STA fixed at 300 K values and mu_STO fixed at 1000 cm2/Vs (Eq. 3-4, Fig. 6).

**What standard practice requires.** Fit Rxx, Rxy and MR together; carry no fixed parameter that contradicts the paper's own data; test the sign by an alternative fit; give uncertainties; define sheet versus volume density (P-30 to P-32; C-001 for the method).

**Assessment.** Gap. The fixed 25 cm2/Vs contradicts Fig. S9b (730 cm2/Vs at 100 K) and RRR near 3900; the model's total sheet conductance is about 0.1 S against 38 S measured; n_2DEG changes by 3-5 times over 2-20 K; the hole sign is imposed; two films only. This is the method C-001 used, with the same assumptions, so it adds no independent confirmation.

**Claims affected.** E-03 to E-09, F-01, F-03.

**What would close it.** Joint fit with mu_STA(T) free and an all-electron alternative.

## Topic 6: Consistency between techniques

**What the paper does.** Combines XPS (Ta4+), Hall (n), rho(T), MR, WAL and the three-carrier fit.

**What standard practice requires.** Quantities obtained in different ways should agree in scale and units.

**Assessment.** Mixed. Agreement: XPS Ta4+ (1.7e21 cm-3) and Hall n (2e21 cm-3); Hall mu at 100 K reproduces rho(100 K). Disagreement: fitted channels give about 0.1 S against 38 S measured at 2 K; the MR implies Hall angles of order 10 at 9 T and effective mobility of order 1e4 cm2/Vs, higher than every fitted mobility (3000 and 1000 cm2/Vs); l_so is the same for all thicknesses while the interface is claimed as its origin; n of 6-20 times below the 5d1 limit is called reasonable agreement.

**Claims affected.** D-08, E-02, E-05, E-06.

**What would close it.** Joint analysis of Rxx, Rxy and MR in one model.

## Topic 7: Statistics, uncertainty and replication

**What the paper does.** Single curves per thickness and condition; no error bars on fit parameters (A, B, B_phi, B_so, l_so, alpha_R, n_2DEG, mu_2DEG); no replicate samples.

**What standard practice requires.** Parameter uncertainties, the number of independent samples, and the basis for choosing representative films (P-3, P-4, P-20 to P-22).

**Assessment.** Gap. Every headline number (1.2e-12, 3000, 1200%, 10.7%) is single-sample and without uncertainty. The Hall fit covers two of six films and the WAL fit four of six.

**Claims affected.** C-01, D-07, E-06, A-04.

**What would close it.** Replicate films, bootstrap or covariance uncertainties, fits for all thicknesses.

## Topic 8: Availability

**What the paper does.** Data "available from the corresponding author upon reasonable request"; no code; supplementary material supplied with the preprint.

**What standard practice requires.** A repository or stated reason; analysis precise enough to repeat (P-1, P-2).

**Assessment.** Gap. Fit procedure details (starting values, ranges, bounds, the constants for the HLN conversion) are not given; mass is missing.

**Claims affected.** D-07, E-06.

**What would close it.** Deposit raw rho, Rxy and MR files and the fit scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | Topic 8 |
| P-2 | Analysis repeatable | departs | Topic 8; D-07 |
| P-3 | Uncertainty on headline values | departs | Topic 7; D-07, E-06 |
| P-4 | Uncertainty propagated | departs | Topic 7; D-07 |
| P-5 | Calibration described | not enough detail to tell | Topic 2; A-02 |
| P-6 | Control where effect should be absent | departs | Topic 1; C-05, D-08, E-06 |
| P-7 | Protection against expectation | not enough detail to tell | Topic 7; fixed parameters in Fig. 6 |
| P-8 | Alternatives tested | departs | Topics 3-5; C-05, D-08, E-04 |
| P-9 | Processing steps described | complies in part (symmetrization, sigma conversion described; fit windows not) | Topic 4; C-05 |
| P-10 | Raw data alongside processed | departs (fits shown, no residuals) | D-02 |
| P-11 | Robustness to processing choices | departs | D-02; Topic 4 |
| P-12 | Evidence matches tier-3 claims | departs | C-05, D-07, E-06, F-01 |
| P-13 | Independent lines of evidence | departs | F-01, F-03 |
| P-14 | Conclusions match results | departs | D-09, E-09, F-01 |
| P-15 | Values beyond limits discussed | departs (nominal rho of 1e-8 ohm cm and the implied mean free path of tens of micrometres are not discussed) | B-03; Topic 3 |
| P-16 | Same quantity, same value | departs | B-02, B-07; Topic 3 |
| P-17 | Numbers recomputable | complies in part | A-04, E-02, 07_verification |
| P-18 | Figures show what the text says | departs | C-02, E-08, D-09 |
| P-19 | Separate measurements, separate data | complies (no duplication noticed on visual inspection of Figs. 4, 5 and 6) | Figs. 4, S8 |
| P-20 | Number of independent samples | departs | Topic 7 |
| P-21 | Effect sizes with uncertainty | departs | Topic 7 |
| P-22 | Analysis choices disclosed | departs | Topics 4-5; E-05 |
| P-23 | Scatter fits the measurement | not enough detail to tell | E-08; D-05 |
| P-24 | WAL amplitude consistent with theory | departs | D-01 |
| P-25 | Diffusive condition checked | departs | D-01; Topic 4 |
| P-26 | DP versus EY tested | departs | D-07 |
| P-27 | Mass, T, thickness for alpha_R | departs | D-07 |
| P-28 | Interfacial origin tested | departs | D-08 |
| P-29 | Substrate contribution measured | departs | Topic 1; B-03, E-03 |
| P-30 | Fit constrained by sigma_xx and MR | departs | E-05 |
| P-31 | Carrier sign determined, not imposed | departs | E-04 |
| P-32 | Sheet and volume density conversions | departs | E-05, E-07 |
| P-33 | MR compared with earlier STA/STO values | departs | C-03 |

## Effect on verdicts

No verdict changed.
