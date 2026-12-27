# Phase 0: Extraction

Paper text was read from the arXiv PDF (9 pages, 8 figures; `pdftotext` for text, page images viewed for every figure). Page numbers are the PDF's printed page numbers (p. 1 to p. 9).

## 1. Bibliographic header

- **Title:** Localization of an Individual Charge Fluctuator in a Si/SiGe Spin Qubit Device
- **Authors, as printed:** Leah Tom, John Nichol, Chris Anderson, Mark F. Gyure
- **Venue:** arXiv preprint, cond-mat.mes-hall; "(Dated: November 26, 2026)"; arXiv stamp 25 Nov 2026
- **Identifier:** arXiv:2611.34812v1 (DOI via DataCite "pending registration"; https://arxiv.org/abs/2611.34812v1)
- **Version reviewed:** v1 (only version). Publicly available.
- **Notices on the paper:** the arXiv abstract page shows no correction, expression of concern or retraction, no journal reference and no published version. The arXiv listing of ancillary files for v1 returns "No Ancillary files". Checked 2026-12-16.
- **Arxiv comments field:** "9 pages, 8 figures".

## 2. Abstract (verbatim)

Abstract 1: "Charge noise from two-level fluctuators (TLFs) limits gate fidelities in semiconductor spin qubits, yet locating individual fluctuators within a device remains challenging."
Abstract 2: "Here, we demonstrate a spatial triangulation method that combines the gate dependence of a TLF's detuning with the chemical potential shifts it induces in a sensing dot."
Abstract 3: "Applying this method to previously reported measurements from a gated Si/SiGe quantum dot device, we use electrostatic simulations to jointly constrain the fluctuator's three-dimensional position and the magnitude of its electric dipole moment."
Abstract 4: "We localize the fluctuator to a region spanning 31 nm by 1 nm laterally and 4 nm vertically within the bulk of the atomic layer deposited aluminum oxide, identifying the material hosting this individual charge-noise source."
Abstract 5: "The measurements are consistent with a vertically oriented TLF with a magnitude of 3 to 4 eÅ."
Abstract 6: "This approach provides a route to determining which materials and interfaces host active charge fluctuators in semiconductor spin qubit devices."

## 3. Figures, tables and equations

There are no tables and no numbered equations. Two unnumbered displayed equations are on p. 3: the TLF detuning proxy `eps_{V0-dV} = phi_{r+d/2} - phi_{r-d/2}` and the simulated lever arm `lambda_sim = (eps_{V0+dV} - eps_{V0-dV}) / (2 dV)`, with dV = 1 mV. The detailed-balance relation `Gamma_{A->B}/Gamma_{B->A} = exp[-DeltaE/(k_B T_eff)]`, `DeltaE = sqrt(t^2 + eps^2)` and `Delta V_g,eq = Delta mu_sensor/(e alpha_P)` are inline on p. 3.

- **Fig. 1 (p. 2).** (a) Cross-section of the simulated stack with z axis: oxide 0 to 15 nm, Si cap 15 to 17, SiGe 17 to 67, Si well 67 to 75, SiGe below 75; gate labels T1, P, T2, S, SS2, P1 to P4; sensing dot under plunger gate P. (b) Schematic of RF-reflectometry measurement of the gate-referred voltage shift. (c) Schematic of the detuning lever-arm measurement. Schematic only; no data.
- **Fig. 2 (p. 2).** 3D plots of the (x, y, z) positions and dipole magnitudes consistent with: (a) the gate-referred voltage shift alone (large bowl-shaped shell reaching from z ≈ 0 to ≈ 75 nm); (b) the five detuning lever arms (P, T1, T2, S, SS2), where "there was only agreement between the 5 datasets for a vertically oriented TLF with electric dipole moments of 3, 4 and 6 eÅ" and the TLF is in "the oxide and top of the SiGe spacer"; (c) the final result, "localized to a depth of 6 to 10 nm from the surface ... 31 nm in the y-direction and 1 nm in the x-direction"; (d) gate layout with the search box and a red double arrow at the P/SS2 boundary, x ≈ −160 nm, y between the 195 and 265 nm ticks. p. 2.
- **Fig. 3 (p. 3).** Synthetic-fluctuator validation: (a) positions and orientations of a few synthetic TLFs; (b) triangulation of the red-circled vertical 6 eÅ synthetic TLF with assumed uncertainties of 50 µV (gate-referred shift) and 1 µeV/mV (lever arms); (c) the same with 20 µV and 0.1 µeV/mV. Text values (p. 4): for (b), z = 5 to 79 nm, x = −179 to −65 nm, y = 178 to 265 nm, dipole 3 to 10 eÅ, 0.04 % of configurations horizontally oriented; for (c), only vertical configurations, 6 eÅ except one at 5 eÅ, z = 16 to 38 nm, x = −160 to −158 nm, y = 195 to 200 nm.
- **Fig. 4 (p. 4).** TLF configurations whose gate-referred shift is below a 20 µV "noise threshold", by orientation (a to c) and dipole magnitude, with a histogram (d) of the number of configurations (×10^6): z ≈ 1, x ≈ 4.5, y ≈ 5.5 (read off the plot, ±0.3). Text (p. 4): most vertical sub-threshold configurations have 1 eÅ; for horizontal ones all of 1 to 10 eÅ are sub-threshold.
- **Fig. 5 (p. 7).** Gate-referred voltage shift of a charge trap placed (a) 0.1 nm and (b) 1 nm below the gate/oxide interface and (c) 1 nm above the quantum well (z = 66 nm), mapped over x ≈ −155 to −50 nm, y ≈ 160 to 285 nm. Colour scales: (a) 2420 to 2460 µV; (b) 2600 to 3100 µV; (c) 10000 to 50000 µV (read off the colour bars, ±20 µV, ±50 µV, ±1000 µV).
- **Fig. 6 (p. 7).** Sensitivity of (a) the TLF-induced sensing-dot chemical-potential shift and (b) the P gate-TLF detuning lever arm to sensing-dot electron number (16, 18, 20) and oxide dielectric constant, as a function of depth d along a "linecut of TLF positions through the center of the sensing dot". The dipole orientation and magnitude used are not stated. Read off (b): λ_P goes from about −25 µeV/mV at d = 0 to about −2 µeV/mV near d ≈ 75 to 80 nm (±1); the value is about −23 to −24 at d = 6 to 10 nm.
- **Fig. 7 (p. 8).** Localization volumes for four synthetic fluctuators (7 eÅ y-oriented, 2 eÅ z-oriented, 9 eÅ x-oriented, 4 eÅ y-oriented). The true location (yellow cross) appears to lie within, or at the edge of, the surviving volume in all four (the plots are 3-D, so containment is read by eye). Volumes for the three horizontal fluctuators span tens of nm in all directions; for the vertical 2 eÅ one the volume is a thin column about 20 to 30 nm tall (read from the plot, ±5 nm).
- **Fig. 8 (p. 9).** Grid of (orientation x, y, z) × (dipole magnitude 1 to 10 eÅ) showing which configurations survive as constraints are added. "Sensor" alone and "P" alone allow nearly everything. P, T2, T1, S and SS2 together leave z-orientation at 3, 4 and 6 eÅ. Adding Sensor leaves z-orientation at 3 and 4 eÅ only. The step from {Sensor, P, T2, T1} (z-orientation at 3 to 9 eÅ) to {all} is the step that removes 5 to 9 eÅ.
- **Experimental inputs, quoted in the text (p. 3):** α_P = 0.053 eV/V; detuning lever arms λ (µeV/mV, 95 % interval) of P = −5.6 (+0.6, −0.4), T2 = 1.33 (+0.27, −0.18), T1 = 0.24 (+0.85, −0.60), S = −0.03 (+0.75, −0.43), SS2 = 0.005 (+0.048, −0.052), all from Ref. [15]. In Appendix A (p. 7): measured gate-referred voltage shift "200 µV [15]", with no uncertainty stated in this paper.
- **Final result (p. 4):** "x = −157 nm and x = −156 nm, y = 230 nm and y = 261 nm, and z = 6 nm and z = 10 nm"; vertical orientation; 3 Å and 4 Å displacement.

Derived by the reviewer from the printed inputs: 200 µV × 0.053 eV/V = 10.6 µeV chemical-potential shift at the sensing dot; 1 eÅ = 1.602 × 10⁻²⁹ C·m = 4.80 D, so 3 to 4 eÅ = 14 to 19 D.

## 4. Methods (as stated)

Samples and device (p. 2):
- One experimental device, the one of Ref. [15], simulated "exactly". Stack: quantum well 8 nm, SiGe spacer 50 nm, silicon cap 2 nm, ALD aluminum oxide 15 nm. Tuning: 1 electron under P3, 0 under P4, 18 under the sensing dot P (sensing-dot count estimated, "16 and 20" tested).
- One TLF, from Ref. [15]. Six experimental numbers: one gate-referred voltage shift and five detuning lever arms.

Simulation (pp. 2 to 3, App. C, pp. 7 to 8):
- Self-consistent Schrödinger-Poisson; 1D single-particle states along z with 2D Thomas-Fermi in xy.
- TLF modelled as a point charge switching between two close locations; "the calculated multipole moment ... is approximated to that of a monopole moving between two locations".
- Search grid: x −200 to −10 nm and y 160 to 300 nm in 1 nm steps; z = 0 to 79 nm in 1 nm steps, "excluding the quantum well and the interfaces between layers"; three orientations (x, y, z); monopole displacement 1 to 10 Å. Oxide εr = 10 (nominal), εr = 8 tested.
- Detuning proxy ε = potential difference between the two sites (excluded potential, self-potential removed); lever arm from ±1 mV gate steps.
- Local mesh refinement; higher-order spline interpolation of observables over the search grid.
- Consistency test: a configuration is consistent "only if, for every measured observable, the simulation interval defined by the estimated numerical uncertainty overlapped the corresponding experimental confidence interval"; "within 95 % confidence".
- Uncertainty (App. B): εr 8 vs 10; sensing-dot electron number 16/18/20; mesh refinement (3 % on sensing-dot chemical potential, 0.1 % on excluded potential, at 1 nm above the well). The maximum relative deviation "along the linecut" is taken as the uncertainty and propagated.
- Experimental extraction (p. 3, from Ref. [15]): sensing dot on the flank of a Coulomb-blockade peak, RF reflectometry; detailed balance with T_eff; ε inferred as a function of gate voltage; linear fit gives λ = ∂ε/∂Vg.
- Synthetic validation (Fig. 3 on p. 3, text on p. 4, App. D on p. 8): synthetic TLFs generated with the same simulator; assumed uncertainties 50 µV and 1 µeV/mV, then 20 µV and 0.1 µeV/mV.
- Charge-trap alternative (App. A): traps 0.1 and 1 nm below the gate-oxide interface and 1 nm above the well; gate-referred shift at least 2.4 mV vs 200 µV measured.

Unstated or not given in the paper:
- The uncertainty on the measured gate-referred voltage shift (200 µV), and which value the consistency test used.
- The confidence level of the final localization region, and whether the intervals were combined across the six observables.
- Whether the final region was computed on the 1 nm grid or on the interpolated field; whether both signs of the displacement (±d) were tested; the sign convention for λ and ε.
- The dipole orientation and magnitude used in Fig. 6; how T_eff was determined and whether its uncertainty is in the quoted lever-arm intervals.
- Gate geometry source and its tolerance; Ge fraction and strain; oxide thickness tolerance; source for εr = 10.
- Treatment of gates other than P, T1, T2, S, SS2 and why those five ("most strongly coupled") were chosen.
- Whether the noise threshold of 20 µV in Fig. 4 is an experimental figure and where it comes from.
- Software, code and data availability.
- The simulation volume's lateral extent and boundary conditions.

## 5. Supplementary material

None supplied and none referred to: the paper has Appendices A to E in the same PDF (pp. 7 to 9), which were read. The experimental data (lever arms, gate-referred shift, device description) are by reference to Ref. [15] (PRB 110, 235305), not in the paper. No ancillary files on arXiv. The main text refers to no supplementary item that is missing.

## 6. Data and code availability

No data-availability or code-availability statement; the experimental numbers are taken from Ref. [15].

## 7. Headline claims

| # | Claim (location) | Tier |
|---|---|---|
| H1 | The TLF is localized to a region 31 nm × 1 nm laterally × 4 nm vertically (Abstract 4; Results, p. 4, Fig. 2c; Conclusion) | 3: a lateral width of 1 nm for a defect found by electrical measurement exceeds the tens-of-nm constraints from noise correlations described in the paper itself |
| H2 | The region lies in the bulk of the ALD aluminum oxide, identifying the material hosting this charge-noise source (Abstract 4; Results, p. 4) | 2: a new result within established electrostatic modelling |
| H3 | The TLF is vertically oriented with dipole 3 to 4 eÅ (Abstract 5; Results, p. 4; Fig. 8) | 2 |
| H4 | Chemical-potential shift alone is underconstrained; adding gate-TLF detuning lever arms makes triangulation possible (Intro, p. 2; Results, p. 4) | 1 |
| H5 | The method is a spatial triangulation for individual fluctuators in three dimensions that works with measurements readily accessible in existing architectures (Abstract 2; Intro; Conclusion) | 2 |
| H6 | The method is validated on synthetic fluctuators and works across positions, dipole moments and orientations, best for vertical ones (Results, p. 4; Conclusion, p. 5; App. D) | 2 |
| H7 | The measurements also rule out the charge-trap model of Appendix A (Intro, p. 1 to 2; App. A) | 2 |
| H8 | The approach provides a route to determining which materials and interfaces host active charge fluctuators (Abstract 6; Intro) | 2 |

## 8. Open questions

- Q-1: What uncertainty was assigned to the measured gate-referred voltage shift (200 µV, App. A) in the consistency test? The paper gives intervals only for the five lever arms (p. 3).
- Q-2: What confidence level does the final 1 × 31 × 4 nm region have, given that six observables are each tested at 95 % (p. 4, p. 3)? Is there a joint likelihood or posterior?
- Q-3: The x extent (1 nm) equals the 1 nm grid spacing (p. 2). Was the final test run on a finer, interpolated grid (App. C), and is a 1 nm width resolved or a grid artefact?
- Q-4: The three lever arms for T1, S and SS2 are statistically consistent with zero (p. 3). How much of the localization rests on them? Fig. 8 shows the step from {Sensor, P, T2, T1} to all five removes dipoles 5 to 9 eÅ.
- Q-5: Fig. 2(d) places the TLF at the P/SS2 boundary, yet the SS2 lever arm is 0.005 µeV/mV. Is the 1 nm x-range a zero-crossing line of the SS2 lever arm, and how far would it move under a few-nm change in the gate edge position, oxide εr or thickness (p. 2, p. 3, App. B)?
- Q-6: Appendix B perturbs εr (8 vs 10) and the sensing-dot electron number (16 to 20) along one linecut; does the uncertainty budget include gate-edge position, oxide and spacer thickness, Ge content, work-function or fixed charge, and T_eff in the experimental lever arms (App. B, p. 3)?
- Q-7: Only three axis-aligned orientations and 1 Å steps from 1 to 10 Å were searched (p. 2). Do oblique orientations or non-integer magnitudes change "vertically oriented", "3 to 4 eÅ" or the location (p. 4, Fig. 8)?
- Q-8: Interfaces and the quantum well are excluded from the search, and only z ≥ 0 and the box x −200 to −10, y 160 to 300 nm are searched (p. 2). How does this limit "identifying the material hosting" the TLF (Abstract 4)?
- Q-9: The synthetic validation uses the same forward model that generated the data and assumed uncertainties (50 µV, 1 µeV/mV; 20 µV, 0.1 µeV/mV) unlike the real ones (lever-arm intervals from ±0.05 to +0.85 µeV/mV). How were coverage and bias of the method quantified (pp. 3 to 4, App. D, Fig. 7)?
- Q-10: Why does the real data, with lever-arm uncertainties comparable with the high-uncertainty synthetic case, give a region (about 1 × 31 × 4 nm) smaller by orders of magnitude (p. 4)?
- Q-11: What dipole orientation and magnitude are plotted in Fig. 6, and are the values at d = 6 to 10 nm (≈ −23 to −24 µeV/mV for P, read from the plot; the linecut runs through the sensing-dot centre, not through the reported x and y) compatible with the measured −5.6 µeV/mV (p. 7)?
- Q-12: Appendix A samples charge traps at only three depths and within x ≈ −155 to −50 nm, which excludes the reported x = −157 nm (Fig. 5). Is "rule out charge traps" established for all locations a trap could occupy (p. 7)?
- Q-13: Reference list entries [19] to [36] are never cited in the text (pp. 5 to 6). Is the text incomplete or the list a leftover?
- Q-14: Figure cross-references in Appendix D point to the wrong figure ("pink arrow in Fig. 6(a)", "Fig. 6(b)") (p. 8).
- Q-15: In `ΔV_g,eq = Δμ_sensor/(e α_P)` with α_P = 0.053 eV/V, is the factor e correct, or is α_P dimensionless (p. 3)?
- Q-16: Why do the Results say "was determined to be vertically oriented" (p. 4) while the Abstract says "consistent with" (Abstract 5)?
- Q-17: The dielectric constant of ALD alumina of 10 is not sourced. Is a value of 8 to 10 a reasonable range (p. 2, App. B)?
- Q-18: Which gates were measured in Ref. [15], and why were exactly the "five most strongly coupled" used (p. 3)? Were other gates' lever arms consistent with the model?
- Q-19: The experimental TLF is one TLF in one device. Is there any independent check of the inferred position, such as a second TLF or a known-position defect (Conclusion, p. 5)?
- Q-20: Where does the 20 µV "noise threshold" of Fig. 4 come from, given the measured shift is 200 µV (p. 4)?
- Q-21: The paper's identified depth of 6 to 10 nm "from the surface" is 5 to 9 nm from the oxide/Si-cap interface, and 6 nm from the gate/oxide interface. Is z-accuracy of a few nm enough to exclude an interface location (Fig. 2c, p. 4)?

No text in the paper is addressed to a reviewer or to an AI system.
