# Phase 0: Extraction

## 1. Bibliographic header

- Title: Localization of an Individual Charge Fluctuator in a Si/SiGe Spin Qubit Device
- Authors as printed: Leah Tom, John Nichol, Chris Anderson, Mark F. Gyure
- Venue: arXiv preprint, cond-mat.mes-hall; 9 pages, 8 figures (arXiv comments field)
- Identifier: arXiv:2611.34812v1, submitted 25 Nov 2026 (PDF dated 26 Nov 2026). No DOI yet ("pending registration" on the arXiv page); no journal reference.
- Version reviewed: v1 (the only version).
- Publicly available: yes (arXiv).
- Landing page checked at https://arxiv.org/abs/2611.34812v1 on 2026-12-17: no correction, withdrawal, expression of concern or retraction notice; no ancillary files listed.

## 2. Abstract (verbatim)

"Charge noise from two-level fluctuators (TLFs) limits gate fidelities in semiconductor spin qubits, yet locating individual fluctuators within a device remains challenging. Here, we demonstrate a spatial triangulation method that combines the gate dependence of a TLF's detuning with the chemical potential shifts it induces in a sensing dot. Applying this method to previously reported measurements from a gated Si/SiGe quantum dot device, we use electrostatic simulations to jointly constrain the fluctuator's three-dimensional position and the magnitude of its electric dipole moment. We localize the fluctuator to a region spanning 31 nm by 1 nm laterally and 4 nm vertically within the bulk of the atomic layer deposited aluminum oxide, identifying the material hosting this individual charge-noise source. The measurements are consistent with a vertically oriented TLF with a magnitude of 3 to 4 eÅ. This approach provides a route to determining which materials and interfaces host active charge fluctuators in semiconductor spin qubit devices."

## 3. Figures, tables and equations

The paper has no tables and no numbered equations (two unnumbered equations on p. 3). Page numbers are the PDF pages.

- **Fig. 1 (p. 1).** (a) Cross-section of the simulated stack: oxide z = 0 to 15 nm, Si cap 15 to 17, SiGe 17 to 67, Si quantum well 67 to 75, SiGe from 75 nm; labelled sensor dot under a plunger gate. (b) Schematic of the gate-referred voltage shift measurement. (c) Schematic of the detuning lever arm measurement. A false-colour micrograph shows gates T1, P, T2, SS2, S. No data.
- **Unnumbered equations (p. 3).** Detailed balance: Gamma_A->B / Gamma_B->A = exp[-dE/(kB T_eff)], dE = sqrt(t^2 + eps^2) "for small values of detuning"; lever arm lambda = d eps / dV_g. Simulated proxy: eps = phi(r + d/2) - phi(r - d/2) at gate voltage V0 -/+ 1 mV; lambda_sim = (eps_(V0+dV) - eps_(V0-dV)) / 2dV. Gate-referred shift: dV_g,eq = d mu_sensor / (e alpha_P), with alpha_P = 0.053 eV/V (p. 3, "experimentally determined").
- **Fig. 2 (p. 2).** 3D plots of configurations consistent with: (a) the gate-referred voltage shift alone (a large bowl-shaped volume spanning most of the oxide and spacer, all dipole magnitudes 1 to 10 eÅ); (b) the five detuning lever arms alone (small clusters near the top, caption: only vertical TLFs of 3, 4 and 6 eÅ; "localized to the oxide and top of the SiGe spacer"); (c) both (a few points at depth 6 to 10 nm); (d) gate layout with the search box (yellow) and red double-arrow at the SS2/P gate boundary, y about 230 to 261 nm, x about -157 nm. In the zoom, gate P spans x about -160 to -50 nm, y about 195 to 265 nm (axis ticks -160, -50; 195, 265; read from plot).
- **Experimental inputs (p. 3, text).** Detuning lever arms, 95% bounds from [15], in ueV/mV: P -5.6 (+0.6, -0.4); T2 1.33 (+0.27, -0.18); T1 0.24 (+0.85, -0.60); S -0.03 (+0.75, -0.43); SS2 0.005 (+0.048, -0.052). Plunger lever arm alpha_P = 0.053 eV/V. Gate-referred shift "200 uV" is given only in Appendix A (p. 7).
- **Search space (p. 2, text).** 1 nm grid; x from -200 to -10 nm, y from 160 to 300 nm; z from 0 to 79 nm at 1 nm steps, "excluding the quantum well and the interfaces between layers"; three axis-aligned orientations (x, y, z); monopole displacement 1 to 10 A (integer steps implied by Figs. 2 to 4, 8); oxide permittivity 10; gate-induced 1 electron under P3, 0 under P4, 18 under sensor dot P.
- **Consistency criterion (p. 3, text).** A configuration is kept only if, for every one of six observables, the simulated interval (numerical uncertainty) overlaps the experimental 95% interval.
- **Fig. 3 (p. 3).** Synthetic-fluctuator test. (a) Five representative synthetic TLFs (one circled, vertical, 6 eÅ). (b) Result with assumed uncertainty 50 uV (shift) and 1 ueV/mV (lever arms): text gives z 5 to 79 nm, x -179 to -65 nm, y 178 to 265 nm, dipoles 3 to 10 eÅ; 0.04% of configurations horizontal. (c) Result with 20 uV and 0.1 ueV/mV: z 16 to 38 nm, x -160 to -158 nm, y 195 to 200 nm, only vertical, 6 eÅ (one at 5 eÅ). The true position of the synthetic TLF is not marked in (b) or (c) and its coordinates are not given.
- **Fig. 4 (p. 4).** Configurations with shifts at or below the 20 uV "noise threshold", by orientation. (d) Counts: z about 1.1 x 10^6, x about 4.7 x 10^6, y about 5.7 x 10^6 (read from bar chart, +/- 0.2 x 10^6).
- **Results text (p. 4).** Final region x = -157 to -156 nm, y = 230 to 261 nm, z = 6 to 10 nm; vertical orientation; displacement 3 A and 4 A. Conclusion (p. 5): "within 1 nm, 31 nm, and 4 nm along the x, y, and z directions".
- **Fig. 5 (p. 7).** Gate-referred shift for a charge trap at 0.1 nm, 1 nm and 66 nm depth. Read: 2420 to 2460 uV (0.1 nm); 2600 to 3100 uV (1 nm); 10 000 to 50 000 uV (66 nm). Text: "at least 2.4 mV", "an order of magnitude higher than the experimentally measured value of 200 uV[15]".
- **Fig. 6 (p. 7).** Sensitivity (16, 18, 20 electrons; eps_r 8 vs 10) of the sensor chemical-potential shift (about 40 to 70 ueV over depth 0 to 65 nm, falling to about -55 ueV near 70 nm) and of the P detuning lever arm (about -25 to -5 ueV/mV from depth 0 to 80 nm), along one linecut through the centre of the sensing dot. The orientation and dipole used are not stated. Curves are visually close (differences smaller than line width at this resolution).
- **Appendix B text (p. 7).** Uncertainty = maximum relative deviation along the linecut for eps_r 8 vs 10 and for 16/20 electrons; mesh refinement changes the sensing-dot chemical potential by 3% and the excluded potential by 0.1% "in the plane 1 nm above the quantum well".
- **Fig. 7 (p. 8).** Four further synthetic cases (7 eÅ y-oriented; 2 eÅ z; 9 eÅ x; 4 eÅ y) with true position marked by a yellow cross. Allowed volumes: (a) large, tens of nm across; (b) narrow elongated, z about 10 to 70 nm including a second green patch near z 65 to 70 nm (read from plot, +/- 5 nm); (c) several tens of nm laterally, near z 60 to 70 nm; (d) very large, most of the box. Crosses lie inside the volumes in all four panels.
- **Fig. 8 (p. 9).** Table of surviving (orientation, dipole) pairs as observables are added. Sensor alone and P alone: all. Sensor + P: z at 3 to 10 eÅ; x, y at 7 to 10 eÅ. P + T2: x at 2 and 7 to 10; z at all. Sensor + P + T2: z at 3 to 9. + T1: z at 3 to 9. P, T2, T1, S, SS2 (no sensor): z at 3, 4, 6 only. All six: z at 3 and 4 only.

## 4. Methods

Stated (with pages):
- Self-consistent Schrodinger-Poisson simulation of a Si/SiGe stack: well 8 nm, SiGe spacer 50 nm, Si cap 2 nm, ALD Al2O3 15 nm; oxide eps_r = 10 nominal (p. 2, App. B). Semiclassical density: 1D states in z times 2D Thomas-Fermi in xy (p. 2).
- Tuning: 1 electron under P3, 0 under P4, 18 under the sensing dot (p. 2); "settings chosen for consistency with experiment".
- TLF as point charge switching between two close sites; excluded potential (self-potential removed) used for detuning; ~1 mV gate steps (p. 3, App. C).
- Local mesh refinement; higher-order spline interpolation of smooth observables on a 3D grid (App. C).
- Sensor measurement: RF reflectometry on the flank of a Coulomb blockade peak; conversion with alpha_P (p. 3).
- Detuning lever arm from transition-rate ratio via detailed balance with T_eff (p. 3); values taken from [15].
- Acceptance: interval overlap for six observables (p. 3). Uncertainty: eps_r (8 vs 10), electron count (16, 18, 20), mesh error (App. B).
- Synthetic tests: five synthetic TLFs; inputs generated from the same simulator (p. 4, Apps. D).

Not stated:
- Gate voltages used in the simulation; gate metal, thickness and overlap geometry; boundary conditions; permittivities of Si and SiGe; band offsets; any fixed or interface charge; doping; temperature.
- Whether simulated shifts and lever arms were compared with any independent measured device quantity (for example the simulated alpha_P against 0.053 eV/V).
- The experimental uncertainty on the gate-referred voltage shift (200 uV) and on alpha_P; the shift value used for matching is not given in the main text.
- Meaning of the sign of the lever arm (which TLF state is A) and whether the +z and -z directions of a vertical dipole were both tested.
- How the dipole magnitudes between integer steps, and non-axis-aligned orientations, were handled (not searched).
- How the region's reported extents relate to grid spacing (1 nm grid; x extent of 1 nm is one grid step).
- The spline interpolation error; mesh refinement tested only 1 nm above the quantum well, not near the TLF.
- How T_eff and tunnel coupling t were determined (deferred to [15]).
- The coordinate origin for x, y, z (z = 0 is taken as the oxide top; x, y origin undefined).
- A data or code availability statement.

## 5. Supplementary material

None supplied; none referred to. The main text refers only to its own Appendices A to E, which are in the PDF. The experimental data come from [15] (F. Ye et al., Phys. Rev. B 110, 235305 (2024); arXiv:2401.14541v2, opened in this run, including its Supplemental Material). Nothing was missing that a headline claim depends on, apart from the unreported uncertainty on the gate-referred shift (see Open questions).

## 6. Data and code availability

No statement in the paper. Experimental inputs are cited to [15], whose processed data are at https://doi.org/10.5281/zenodo.10568688 (stated in [15]); simulation code and results are not mentioned.

## 7. Headline claims

1. "Here, we demonstrate a spatial triangulation method that combines the gate dependence of a TLF's detuning with the chemical potential shifts it induces in a sensing dot." (Abstract; Intro p. 1) Tier 2.
2. "we determine that the TLF is located in the ALD aluminum oxide." (Results, p. 4; Fig. 2c) Tier 2.
3. "The TLF was localized to a region bounded by x = -157 nm and x = -156 nm, y = 230 nm and y = 261 nm, and z = 6 nm and z = 10 nm" (Results, p. 4; Abstract: 31 nm by 1 nm by 4 nm) Tier 2.
4. "The TLF was determined to be vertically oriented, with an electric dipole moment consistent with charge displacements of both 3 Å and 4 Å." (Results p. 4; Abstract "3 to 4 eÅ") Tier 2.
5. "within the bulk of the atomic layer deposited aluminum oxide, identifying the material hosting this individual charge-noise source" (Abstract) Tier 2.
6. "This approach provides a route to determining which materials and interfaces host active charge fluctuators in semiconductor spin qubit devices." (Abstract) Tier 2.
7. "using measurements readily accessible in existing architectures" (Conclusion p. 4 to 5) Tier 2.

## 8. Open questions

- Q-1. What experimental uncertainty was assigned to the gate-referred voltage shift (about 200 uV, p. 7) and to alpha_P (0.053 eV/V, p. 3) when the real data were compared with simulation? Neither the value nor an uncertainty is given in the main text.
- Q-2. How does a candidate region built from the intersection of six 95% intervals relate to a 95% region for the position? (p. 3 to 4)
- Q-3. The synthetic test with 1 ueV/mV lever-arm uncertainty (about the widths of the real T1 and S intervals) gives a region of tens of nm in each direction (Fig. 3b), while the real data give 1 x 31 x 4 nm. What explains the difference? (pp. 3, 4)
- Q-4. Does the true position of the circled synthetic TLF lie inside the regions in Fig. 3(b) and 3(c)? Its coordinates are not given. (p. 3)
- Q-5. Fig. 7(b) and Fig. 3(b) show elongated volumes spanning tens of nm in z for vertical TLFs. Why is the real vertical TLF confined to 4 nm in z? (pp. 3, 8)
- Q-6. Searched dipoles are 1 to 10 eÅ, said to be "consistent with what has been measured experimentally [18]". The localized value is 3 to 4 eÅ. What do the measured distributions in [18] show? (p. 2)
- Q-7. The search excludes layer interfaces and lies within x -200 to -10 nm, y 160 to 300 nm, three axis-aligned orientations, 1 eÅ steps. What happens if the true TLF is at an interface, outside this window, or tilted? (p. 2)
- Q-8. Gates are overlapping aluminium layers separated by thermally formed oxide in [15]'s device. Is this geometry in the model, and could the TLF at the SS2/P gate boundary sit in that oxide and not in ALD alumina? (p. 2, Fig. 2d)
- Q-9. The localized x (-157 to -156 nm) lies within about 3 nm of the gate P edge (x about -160 nm read from Fig. 2d). How sensitive is the result to gate-edge geometry? (Fig. 2d)
- Q-10. Sign conventions: do simulated and experimental lever-arm signs refer to the same TLF state, and were both signs of a vertical dipole tested? (p. 3)
- Q-11. Fig. 8 shows 5 eÅ excluded while 4 and 6 eÅ survive for detuning alone. Is the non-monotonic pattern from different locations at each dipole, or from grid and interpolation noise? (Fig. 8)
- Q-12. In Fig. 4 the "noise threshold" is 20 uV, while the measured shift is 200 uV. How was 20 uV chosen, and does the argument that vertical TLFs are "much more likely" to be measured use a prior over orientations? (p. 4)
- Q-13. References [19] to [36] have no in-text citation in the main text (the text cites only [1] to [18]). Was text removed? (p. 5 to 6)
- Q-14. Fig. 7 caption and Appendix D point to "the pink arrow in Fig. 6(a)" and "Fig. 6(b)" for the synthetic TLFs and their lever arms; the arrows are in Fig. 3(a). Are cross-references wrong? (p. 8)
- Q-15. Equation for the gate-referred shift has "e alpha_P" while alpha_P is quoted in eV/V; are units consistent? (p. 3)
- Q-16. Is the quantity eps = sqrt(...) with "for small values of detuning" the approximation used in [15], and how does the fitted T_eff enter the absolute lever arm scale? (p. 3)
- Q-17. Appendix A "rules out" charge traps using locations under the P gate only. What about traps under other gates? (p. 7)
