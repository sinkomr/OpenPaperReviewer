# Phase 5: Methods deep-dive

The main text has no Methods section; the Experimental Section is in the Supporting Information, which was not available. The topics below are assessed from what the main text and figures state.

## Topic 1: Sample composition, purity and homogeneity

**What the paper does.** Self-flux growth; EDX and EPMA for composition (p. 5, Fig. 1e); powder XRD for x = 0 and 0.67 (Fig. 1g); XPS for x = 0 (Fig. 1f). Compositions are quoted to two decimals in x without uncertainty; one panel uses 0.09 for the 0.10 sample.

**What standard practice requires.** Compositions with spread and number of points; phase purity with a detection limit; and, where a later claim concerns a moment of 10^-4 μ_B per formula unit, a trace analysis at the parts-per-million level (core cards C-UNCERTAINTY and C-CONTROLS; the conversion to an iron-equivalent mass uses [C-009]). An earlier study of the same substitution found a dopant spread of 1.5 to 4 at.% and regions of other stoichiometry by EPMA [C-003].

**Assessment.** gap. The characterisation is adequate for stating that the crystals are Rh17S15-type with Fe incorporated. It is not adequate for the two uses made of it: as an x-axis with two-digit precision, and as evidence that no ferromagnetic impurity is present. The lowest composition is 0.31 at.% Fe, a level at which EDX quantification is usually marginal (a judgement from general practice, not checked against a source in this run), and the Fe site (substitutional or interstitial) is not determined.

**Claims affected.** A-01, A-02, A-05, E-03, E-09, E-10.

**What would close it.** A table of per-crystal EDX/EPMA analyses; ICP-MS or equivalent trace analysis of Fe, Co and Ni in the undoped crystals and in the starting materials; a single-crystal or Rietveld refinement of the Fe site.

## Topic 2: Hall effect and the carrier density

**What the paper does.** A linear fit of ρyx(H) at 10 K gives R_H, and n_e = 1/(eR_H) (p. 6, Fig. 2b, 2c). n_e then enters m* and T_F (Fig. 2h, 2j).

**What standard practice requires.** In a metal with electron and hole pockets a single-band formula is not a carrier count; a two-band analysis or an independent determination is needed. The compound is documented as having both carrier types and a sign-changing Hall coefficient [C-002], [C-007], and the paper says so itself (p. 3, p. 5).

**Assessment.** gap. The Hall data are clean and the arithmetic reproduces (4.7 × 10^26 and 2.6 × 10^27 m^-3 from Fig. 2b). The interpretation is what fails: the step between x = 0.10 and 0.27 corresponds to about six electrons per added Fe atom, and four compositions from 0.27 to 0.67 give indistinguishable curves. The Hall number is better read as a transport coefficient whose change marks a change of mobility balance or an added anomalous term.

**Claims affected.** C-04, D-03, D-04, D-05, D-09.

**What would close it.** Two-carrier fits to ρxx(H) and ρyx(H) at several temperatures for each composition; quantum-oscillation or optical carrier counts.

## Topic 3: Heat-capacity analysis

**What the paper does.** Zero-field C(T) from 2 K, fitted to C = γT + βT^3 + δT^5 "in the normal state", with ranges given only in the Supporting Information (p. 8, Fig. 2g). γ, Θ_D and, through McMillan's formula, λ follow.

**What standard practice requires.** For samples with magnetic freezing, the magnetic term must be separated (field dependence, entropy, a non-magnetic reference) and the fit confined to where its model holds (P-22). In the earlier Fe-substituted sample, C/T was linear in T^2 only above 14 K [C-003].

**Assessment.** gap for x ≥ 0.27; sound for x = 0 and 0.10. For the undoped and lightly doped crystals the result agrees with two earlier determinations (108.4 and 117.1 mJ mol^-1 K^-2 [C-002], [C-007]) and the superconducting jump is resolved. For the freezing samples no magnetic term is modelled, the fit for x = 0.67 lies above the data below about 8 K, and the excess coefficient scales with Fe content (about 230 to 320 mJ per mole Fe per K^2). Plotting C instead of C/T against T^2, with vertical offsets, hides the low-temperature behaviour from the reader. The scale bar of Fig. 2g carries the unit of C/T.

**Claims affected.** D-03, D-04, D-06, D-07, D-08, D-09, G-02.

**What would close it.** C/T against T^2 to 0.4 K in zero field and in several tesla for every composition; the fit ranges and their variation; the magnetic entropy.

## Topic 4: Resistivity analysis and the Kondo assignment

**What the paper does.** ρ(T) for six compositions (Fig. 2a); for x = 0.27 a −ln T line through the upturn between about 12 and 30 K (Fig. 2e); magnetoresistance at 10 K (Fig. 2d); the argument against disorder-driven mechanisms in the Supporting Information.

**What standard practice requires.** A comparison of −ln T with −T^0.5 over the widest available range, field dependence of the upturn, and a control with a non-magnetic dopant (P-26); [C-003] shows that such minima occur in this compound with Pd, Ir, Se and Ni.

**Assessment.** gap. The data are of good quality (the scatter in Fig. 2e is about 0.1 μΩ cm on 225). The upturn is 1.7% and the drop assigned to coherence 0.13%; the analysis that would distinguish mechanisms is not in the main text, and the feature assigned to Kondo scattering is absent in the two samples with the most Fe.

**Claims affected.** C-05, C-06, C-07, C-09, C-10, G-02, G-08.

**What would close it.** The supplementary analysis; ρ(T, H) below 40 K for all compositions; a non-magnetically doped control.

## Topic 5: Magnetometry and the Kerr measurement

**What the paper does.** ZFC/FC curves at 10 or 100 Oe (Fig. 3a); ac susceptibility at four frequencies for x = 0.67 (Fig. 3b); M(H) at 2 K (Fig. 3c) and 300 K (Fig. 3e, and normalised in Fig. 3f); Kerr loops in arbitrary units (Fig. 3g).

**What standard practice requires.** For a weak ferromagnetic signal: the moment per formula unit, the background and holder subtraction, a control, and a trace analysis (P-24). For spin-glass identification: the frequency shift quantified and a further dynamic test on each composition (P-25; [C-011] at abstract level). For MOKE: a calibrated axis and a reference sample.

**Assessment.** Sound for the superconducting screening (x = 0, 0.10: 1.96 times the full-screening value before demagnetisation correction) and for the existence of spin freezing at x ≥ 0.27. Gap for the 300 K ferromagnetism: the moment is not stated (it is 1.0 × 10^-4 μ_B per formula unit, equal to about 1 ppm by mass of iron), the doping dependence is shown only after normalisation, and there is no control or trace analysis. Gap for the Kerr data: no units, no control.

**Claims affected.** E-02, E-03, E-07, E-08, E-09, E-10; C-01 (sound part).

**What would close it.** Absolute M(H) at 300 K for all compositions; trace analysis; μSR or NMR on the undoped crystals; ac susceptibility over three decades for each doped composition.

## Topic 6: High-pressure transport

**What the paper does.** Four-probe resistance in a diamond-anvil cell with c-BN insulation (Fig. 4a) to 131 GPa on x = 0.27 and x = 0.67, from 2 to 300 K; Hall slope, magnetoresistance, critical field and I-V curves for x = 0.67; one run per composition is shown.

**What standard practice requires.** The pressure medium and gauge with uncertainty; structure followed by diffraction across any abrupt change on the same composition; a volume-sensitive probe before superconductivity is called bulk (P-29, unverified judgement: no benchmark source was opened for it).

**Assessment.** Sound as far as it goes: zero resistance, a critical current and a field-suppressed transition are shown clearly, in two samples, with consistent normal-state resistance between panels (0.23 Ω in Fig. 4g and 4h). Gaps: the medium and gauge are not stated in the main text; the 2 K floor prevents any statement about the initial suppression in x = 0.27; R(300 K) drops two-fold at the onset pressure in both samples and the diffraction evidence is in an unavailable figure described for the parent; no magnetic measurement supports "bulk"; pressures are quoted to 0.01 GPa without uncertainty.

**Claims affected.** F-02, F-04, F-05, F-07, F-08, F-10.

**What would close it.** Fig. S17 and diffraction on the doped crystals; ac susceptibility under pressure; a low-pressure run to below 1 K; the experimental details.

## Topic 7: First-principles calculations

**What the paper does.** Band structure, DOS and γ (Fig. 1b, 1c); Z2 indices from Wannier charge centres; a symmetry-indicator classification; DFT+U moments (Supporting Information). No code, functional, spin-orbit treatment, k-mesh or U scheme is given in the main text.

**What standard practice requires.** Enough detail to repeat the calculation (C-AVAILABILITY); Z2 indices for a stated gapped manifold that respect the crystal symmetry (P-27, [C-008]); an independently justified U.

**Assessment.** gap. The band structure and DOS are plausible and agree qualitatively with earlier calculations [C-002], [C-007], though the DOS at E_F differs from the LDA value of [C-002] by a factor 1.8. The reported weak indices differ between symmetry-equivalent planes of the stated cubic space group, and the compound is simultaneously described as a strong topological phase and as an enforced semimetal. The DFT+U argument tunes U to the measured moment.

**Claims affected.** B-02, B-03, B-04, B-05, B-06, B-07, B-08, G-01, G-08.

**What would close it.** The calculation settings; the Wannier-charge-centre plots; the irreducible representations; a first-principles U.

## Topic 8: Derived quantities and consistency between techniques

**What the paper does.** m* from n and γ; Θ_D from β; λ from McMillan's formula; T_F from n and m*; Hc2(0) from a Ginzburg-Landau fit; comparison of γ with a band value and with LiV2O4.

**What standard practice requires.** Stated formulas, propagated uncertainties, and normalisations that make comparisons between compounds meaningful (C-UNCERTAINTY 2, C-CONSISTENCY 2).

**Assessment.** The arithmetic is largely reproducible, which is to the paper's credit: n_e from Fig. 2b, λ from Eq. 3 (0.574, 0.464, 0.466 against plotted 0.575, 0.465, 0.466), the Pauli field (8.3 T), T_F from Eq. 4 and the stars of Fig. 2j, and m* to within about 15% from a free-electron relation the paper does not state. One point does not follow the pattern (m* at x = 0.48 is plotted at 38 where the same relation gives 35, against 34 for x = 0.34 plotted at 30). The gap is in the meaning of the quantities: every one of m*, T_F and the Uemura placement is the single-band Hall number combined with a specific-heat coefficient that is not shown to be electronic; λ is computed from Tc; Hc2(0) is extrapolated from 6 T; and γ is compared between formula units of 32 and 7 atoms. Different techniques are not cross-checked against each other (no Kadowaki-Woods or Wilson ratio for the doped samples).

**Claims affected.** B-03, D-04, D-05, D-06, D-08, D-09, F-08.

**What would close it.** The formulas and inputs in a table with uncertainties; γ per transition-metal atom or per volume; the A coefficient of the resistivity and the low-temperature susceptibility set against γ.

## Topic 9: Availability of data, methods and supplementary material

**What the paper does.** No data or code statement in the arXiv version; the methods and eighteen supplementary figures are in the Supporting Information, which is not posted with the preprint.

**What standard practice requires.** Data behind the main results and enough method detail to repeat the work (C-AVAILABILITY).

**Assessment.** gap. Seven claims could not be evaluated because their evidence is only in the missing material, among them the exclusion of disorder-driven resistivity upturns and of a structural transition under pressure.

**Claims affected.** A-04, B-06, B-08, C-02, C-06, C-07, F-04.

**What would close it.** Posting the Supporting Information with the preprint, and depositing the raw curves.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 9 |
| P-2 | Analysis repeatable | departs | Topic 7, Topic 8; B-02, B-04, B-05, D-05 |
| P-3 | Uncertainties stated | departs | A-01, A-04, B-02, F-08; Topics 1, 6, 8 |
| P-4 | Uncertainties propagated | departs | B-03, C-04, D-04, D-05, D-09; Topic 8 |
| P-5 | Instrument calibration | not enough detail to tell | Topic 1, Topic 6 (Experimental Section not available) |
| P-6 | Control comparison | departs | E-07, E-09, C-09; Topics 4, 5 |
| P-7 | Alternatives tested by measurement | departs | C-07, C-09, C-10, D-04, E-09, F-04, G-03 |
| P-8 | Processing steps described | departs | C-08 ("×10"), E-06, E-08 (normalisation); Topic 5 |
| P-9 | Unprocessed data shown | departs | D-03 (C not C/T), E-08 (normalised M) |
| P-10 | Robust to processing choices | not enough detail to tell | D-03 (fit range), F-08 (extrapolation form), C-05 |
| P-11 | Evidence for tier-3 claims | departs | C-10, D-06, E-09, E-10, G-03 |
| P-12 | Independent lines of evidence | departs | D-04 (mass), F-07 (bulk), C-01 (low-Tc samples); complies for x = 0, 0.10 (D-01) and for the existence of the 300 K hysteresis (E-06, E-07) |
| P-13 | Abstract matches results | departs | E-03, F-10, G-01, G-02, G-03, G-08 |
| P-14 | Values beyond established ranges | departs | D-03, D-06 (γ), B-06, B-07 (U), F-08 (Pauli limit) |
| P-15 | Same samples and values everywhere | departs | A-01 (0.09 and 0.10), D-09 ("x ≤ 0.67"), F-06 (85.57 and 85.75 GPa), Topic 6 (121.91 and 121.92 GPa), F-04 (Fig. S17 cited twice) |
| P-16 | Numbers recomputable | complies | C-04, D-07, D-08, D-09, F-08, B-03; one exception at x = 0.48 (D-04) |
| P-17 | Figures show what the text says | departs | C-08 (Fig. 2d), E-07 (axis), F-05 ("insulating"), Topic 3 (Fig. 2g unit) |
| P-18 | Separate measurements, separate data | not enough detail to tell | C-03, C-04 (four coincident Hall curves in Fig. 2b; at the printed resolution it cannot be seen whether their noise differs) |
| P-19 | Number of independent samples | departs | A-02, F-02, F-10; Topic 6 |
| P-20 | Exclusions and fit ranges disclosed | not enough detail to tell | D-03; Topic 3 (ranges in the Supporting Information) |
| P-21 | Scatter fits the measurement | complies | Topic 4 (Fig. 2e scatter), Fig. 2d and 4i noise visible; A-03 notes that the XRD traces show no visible noise at the printed scale |
| P-22 | Magnetic term in C separated | departs | D-03; Topic 3 |
| P-23 | Single-band Hall number in a two-carrier metal | departs | C-04; Topic 2 |
| P-24 | Weak ferromagnetism against trace impurities | departs | E-09, E-10; Topics 1, 5 |
| P-25 | Spin glass told from cluster freezing | departs | E-02 |
| P-26 | Upturn tested against disorder forms and controls | not enough detail to tell | C-05, C-07, C-09 (argument in the Supporting Information); no control shown |
| P-27 | Z2 indices gapped and symmetric | departs | B-04, B-05 |
| P-28 | Pauli-limit comparison on measured fields | departs | F-08 |
| P-29 | Volume, structure and conditions under pressure | departs | F-04, F-07, F-10; Topic 6 |

## Effect on verdicts

No verdict changed. The methods topics confirm the verdicts given in Phase 3: the gaps in Topics 2 and 3 act together on every quantity built from n_e and γ (D-03, D-04, D-05, D-09), which is why those claims share one issue in the synthesis.
