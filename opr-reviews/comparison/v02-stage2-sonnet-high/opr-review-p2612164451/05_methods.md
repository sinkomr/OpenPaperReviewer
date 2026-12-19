# Phase 5: Methods deep-dive

## Topic 1: Weak-antilocalization fit and the Rashba parameter

**What the paper does.** Low-field magnetoconductance Δσ(B) of the 11.4-41.2 nm films, 2-50 K, is fitted with an HLN-type expression with free α, D, Bφ and Bso (Eq. 2, Fig. 5a, S8). lφ and lSO come from Bφ and Bso, and αR = ħ²/(2 m lSO) is computed from lSO (p. 8, Fig. 5b-f). The fit gives α ∼ 10^6. The effective mass, the fit window and the uncertainties are not stated.

**What standard practice requires.** The closest published analyses fit sheet conductance with the prefactor held at the universal value, use ILP for Rashba (D'yakonov-Perel) relaxation, test the mechanism (τSO against τp), state the mass and compute kF from the sheet density [C-002, C-003]. Films with phase-coherence length below the thickness are three-dimensional and are not treated with a 2D formula [C-002].

**Assessment.** Gap. The fit is a smooth four-parameter curve and describes the data, which is not a test. A prefactor of 10^6 means the fitted amplitude is the whole classical magnetoresistance (≈ 12 S per square at 5 T for the 22.3 nm film, C-05, D-01), so Bφ, Bso and lSO describe a classical background and not interference. The HLN form was applied to a Rashba system without a mechanism test (D-08). lφ is steeper than T^-1/2 (D-05). The arithmetic of αR is reproducible only with m = 2.8 m0, which the paper does not state, and the paper's own lSO values give αR between 1.1 and 3.4×10^-12 eV m (D-08). Soundness: the recomputation, the raw fit curves and the comparison to other oxide interfaces are checkable and were checked.

**Claims affected.** C-05, D-01 to D-13, F-05.

**What would close it.** An ILP fit to sheet magnetoconductance with the prefactor fixed, a stated mass and kF, restricted to low field, with parameter errors, on a film grown on an insulating substrate; a τSO-against-τp test; a gate or angle series.

## Topic 2: Three-carrier Hall analysis

**What the paper does.** Hall data of the 11.4 nm film (and the 32.5 nm film for the high-temperature part) are fitted at 2-20 K with a model of three channels (STA film, interfacial 2DEG, oxygen-deficient STO) with the film density and mobility fixed at 300 K values, μSTO fixed at ≈ 1000 cm²/Vs and the 2DEG assigned a hole-like sign (Eqs. 3-4, Fig. 6a-d, p. 10).

**What standard practice requires.** The model is taken from [C-001], where it is called semi-qualitative with a large estimated error and the sign of the 2DEG is a choice; a mobility-spectrum or joint Hall and magnetoresistance fit is the usual cross-check [C-005, record only]. Fixed parameters must be valid at the fit temperature.

**Assessment.** Gap. The paper's own Hall mobility rises from 20-35 cm²/Vs at 300 K to 730-1060 cm²/Vs at 100 K (Fig. S9b), and the text says it increases on cooling, yet μSTA is held at its 300 K value of 25 cm²/Vs at 2-20 K (E-07). The three fitted channels together carry at most about 0.1 S per square, at least 300 times less than the measured 32-38 S per square at 2 K, so they are not the channels that carry the current (E-07). The sign of the 2DEG is imposed (the curvature of Fig. 6a does point to an opposite-sign contribution, E-06), and no uncertainty, starting-value test or joint fit with Rxx(B) is given. n2DEG varies by a factor 3-4.5 with T, contrary to the text (E-10). The Hall nonlinearity itself is real and sound: the curves are antisymmetrized, show negative slope throughout and indicate more than one channel (E-06). The high-temperature Hall results (E-01, E-04, E-05) are sound.

**Claims affected.** E-06 to E-14, F-05, D-13.

**What would close it.** A joint fit of Rxy(B) and Rxx(B) with the film parameters free and constrained by ρ(T), with uncertainties; an all-electron two-channel alternative; a gated or depth-resolved measurement.

## Topic 3: Film, interface and substrate conduction

**What the paper does.** A metallic STA film of 8-57 nm on STO is measured as a whole. The text separates film, interface and oxygen-deficient substrate channels only in the Hall model. No control on an insulating substrate or on a bare annealed STO substrate is shown.

**What standard practice requires.** Films on an insulating substrate are used to exclude interface conduction in the closest published work [C-002]; for films on STO the parallel-conduction problem is stated explicitly and the measured resistivity is the total conductance times thickness [C-001, C-003].

**Assessment.** Gap. The film's mean free path from Table S1 values and Hall n is ≈ 23 µm (≥ 6 µm at the maximum density) against a thickness of 11 nm (B-04), so ρ = Rs·t is not a film property in the usual sense and the low-temperature MR and Hall behaviour is that of a parallel network. That the STA film carries most of the current at 100-300 K is a reasonable inference from the linear Hall response, not tested (E-05). Where the work attributes the WAL signal, the mobility and the hole-like carriers to "the interface", nothing separates them from the film (D-13, E-12).

**Claims affected.** B-04, C-05, D-13, E-05, E-11, E-12, F-05.

**What would close it.** STA on LSAT (or another insulator) and a bare annealed STO substrate measured with the same protocol; thickness and gate series.

## Topic 4: Magnetoresistance and Kohler scaling

**What the paper does.** MR defined as [ρ(B) − ρ(0)]/ρ(0) × 100% at 2-50 K is shown for four films, with about 1200% at 9 T and 2 K for the 11.4 nm film, and Kohler scaling is used to argue for a single scattering mechanism above a temperature (Fig. 4, p. 6-7).

**What standard practice requires.** An enhancement ratio should be computed from the same definition for all films and a Kohler plot should cover the full field range with its deviations discussed.

**Assessment.** Mostly sound; some gaps. The MR values are read consistently (C-01); Kohler's rule is cited but no Kohler scaling is shown (C-04). The "tenfold" enhancement is 3.5-6.7 times from the plotted values (C-02), and the literature comparison for MR size uses sources that report larger MR (C-03, C-04, [43] abstract).

**Claims affected.** C-01 to C-04, C-05.

**What would close it.** A table of MR(9 T, 2 K) for all six films and the comparison values with their definitions.

## Topic 5: Growth, structure and chemistry

**What the paper does.** PLD from an Sr2Ta2O7 target onto TiO2-terminated STO, thicknesses from pulse-count calibration against XRR, XRD/XRR/RSM, AFM, and XPS Ta 4f with two doublets (Figs. 1-2, S1-S6, pp. 2-5).

**What standard practice requires.** A stated lattice parameter from an experimental source, consistent thickness values, and a rocking-curve and RSM analysis that matches the stated strain state.

**Assessment.** Mostly sound. The substrate preparation, the thickness calibration, the XRD and AFM series and the XPS peak model are described (A-04, A-09, A-10). Gaps: the bulk lattice constant 4.007 Å is from a theoretical study [C-008, metadata only], the 80 nm critical thickness is not in [30] (A-05), the c-axis trend against Td in the text is opposite to Fig. S4b (A-06), the XPS film thickness and probing depth are not stated, and Ta4+ is the only evidence of oxygen vacancies shown (A-07, A-08, A-11, A-12).

**Claims affected.** A-01 to A-12.

**What would close it.** An experimental bulk lattice parameter, a corrected c(Td) statement, XPS depth information and an oxygen-content measurement.

## Topic 6: Resistivity, RRR and the Fermi-liquid analysis

**What the paper does.** ρ(T) for samples grown at different pO2 and thickness, RRR ≈ 3900 at 3×10^-5 torr, and a fit ρ0 + AT² + BT³ over 2 K up to 200 K in the text and 250 K in the SI, with parameters in Table S1 and Fig. S7 (Fig. 3, pp. 4-6, S7).

**What standard practice requires.** A stated geometry and thickness for each curve, one set of parameters in text, table and figure, and a fit range in which the quoted terms dominate.

**Assessment.** Gap. The 2 K resistivities of 3.5×10^-8 to 1.9×10^-7 Ω cm (Table S1) over 8-57 nm correspond to sheet conductances of 12-41 S per square (32-38 S for the 11.4 nm film), which the film cannot carry alone (B-04). Table S1 entries differ from Fig. S7 by a factor 100 for three B values and one ρ0 is duplicated (B-05); the T³ term exceeds the T² term above ≈ 17-19 K for three films (B-06); the 3×10^-4 torr sample shows an upturn below 4 K that the text does not mention (B-07). The "five orders of magnitude" and "four orders" in text and caption disagree (B-01).

**Claims affected.** B-01 to B-08.

**What would close it.** One verified table of parameters with fit ranges, thicknesses of the samples in Fig. 3a-b, and the correction of the orders-of-magnitude statements.

## Topic 7: Uncertainties, samples and availability of data

**What the paper does.** No uncertainty is stated for Bφ, Bso, lφ, lSO, αR, n or μ; the number of samples behind each figure is not given; only four of six thicknesses appear in Figs. 4-6; the data statement says "upon reasonable request"; no code is available.

**What standard practice requires.** Uncertainties from the fit covariance or from repeated runs for each headline quantity; the number of independent samples; the rule for showing some films and not others; data deposited for the key plots.

**Assessment.** Gap. Headline values (αR, μ2DEG, ∼ 3000, ∼ 10^6) are quoted as single numbers and the headline mobility has no error, though it changes with the fixed parameters (E-11). The omission of the 8.3 nm and 56.8 nm films from Figs. 4-6 is not explained. The supplementary material was complete and is available.

**Claims affected.** D-08, E-11, E-12, F-05, B-05.

**What would close it.** Fit errors, a count of samples and runs, the film-selection rule and the data for Figs. 3-6 in a repository.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 7 |
| P-2 | Analysis repeatable from description | departs | claim D-01, E-07; Topics 1, 2 |
| P-3 | Uncertainty on headline quantities | departs | claims D-08, E-11; Topic 7 |
| P-4 | Uncertainty carried into derived values | departs | claim D-08; Topics 1, 7 |
| P-5 | Calibration of thickness, thermometry, geometry | not enough detail to tell | Topic 5; thickness from XRR, thermometry not described |
| P-6 | Control where the effect should be absent | departs | claims D-13, E-12; Topic 3 |
| P-7 | Analysis choices fixed in advance or disclosed | departs | claim E-07; Topics 1, 2 |
| P-8 | Alternatives to each headline interpretation tested | departs | claims D-12, E-06, E-12; Topics 1, 2, 3 |
| P-9 | Every processing step described | departs | claim D-01; Topic 1 |
| P-10 | Raw, unsymmetrized data shown | departs | Topic 1 |
| P-11 | Fit parameters robust to window and background | departs | claim D-01; Topic 1 |
| P-12 | Tier-3 claims exclude ordinary explanations | departs | claims D-08, D-12, F-05 |
| P-13 | More than one kind of measurement for Rashba and 2DEG | departs | claims D-12, E-12 |
| P-14 | Abstract and conclusions no stronger than results | departs | claims D-10, E-13, F-05 |
| P-15 | Values beyond established limits | departs | claims D-01, B-04; Topic 3 |
| P-16 | One value for each quantity throughout | departs | claims A-06, B-05, E-02, E-10 |
| P-17 | Derived numbers recomputable | departs | claims B-05, D-08, E-03 |
| P-18 | Figures show what the text says | departs | claims A-06, D-09, E-10 |
| P-19 | Separate panels show different data | departs | claim A-02: Fig. 1f repeats Fig. S4c without saying so |
| P-20 | Number of independent samples stated | departs | Topic 7 |
| P-21 | Effect sizes with uncertainties | departs | claims D-08, E-11; Topic 7 |
| P-22 | Choices affecting results disclosed | departs | claims C-05, E-07; Topic 7 |
| P-23 | Scatter fits the measurement | not enough detail to tell | claims D-02, E-08 (noise not shown) |
| P-24 | Fit prefactor physically meaningful, Δσ matches | departs | claims C-05, D-01; Topic 1 |
| P-25 | Model matches the spin-relaxation mechanism | departs | claim D-08; Topic 1 |
| P-26 | Two-dimensional condition for lφ, low-field window | departs | claims D-07, D-05; Topic 1 |
| P-27 | αR computed with stated mass and uncertainty | departs | claim D-08; Topic 1 |
| P-28 | WAL signal assigned to the interface | departs | claim D-13; Topic 3 |
| P-29 | Model reproduces resistance and MR, not only Rxy | departs | claims E-07, E-08; Topic 2 |
| P-30 | Enough free parameters; fixed ones valid at fit T | departs | claim E-07; Topic 2 |
| P-31 | Sign of each channel derived, not assumed | departs | claims E-06, E-12; Topic 2 |
| P-32 | Uncertainty on fitted n and μ | departs | claim E-11; Topic 2 |
| P-33 | Film resistivity not confused with parallel channels | departs | claims B-04, B-05; Topics 3, 6 |
| P-34 | Critical thickness consistent with cited work | departs | claim A-05; Topic 5 |
| P-35 | Hall density against XPS valence and one electron per cell | departs | claim E-03; Topic 2 |

## Effect on verdicts

No verdict changed.
