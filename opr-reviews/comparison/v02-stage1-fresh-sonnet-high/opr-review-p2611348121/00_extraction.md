# Phase 0: Extraction

Page numbers are the PDF pages (1 to 9). The paper is a 6-page letter-style article plus appendices A to E and figures 5 to 8 on pages 7 to 9.

## 1. Bibliographic header

- Title: Localization of an Individual Charge Fluctuator in a Si/SiGe Spin Qubit Device
- Authors as printed: Leah Tom (UCLA ECE), John Nichol (Rochester Physics; Rochester CCCS), Chris Anderson (UCLA Mathematics), Mark F. Gyure (UCLA ECE)
- Venue: arXiv preprint, cond-mat.mes-hall
- Identifier: arXiv:2611.34812v1, dated 25 Nov 2026 (the page also reads "Dated: November 26, 2026")
- Version reviewed: v1 (the PDF supplied in the sandbox)
- Publicly available: yes (arXiv)
- Landing page: https://arxiv.org/abs/2611.34812v1 was opened in this run. It shows no correction, expression of concern or retraction notice and no ancillary files, no comments field entry and no journal reference or DOI.

## 2. Abstract (verbatim)

Abstract 1: "Charge noise from two-level fluctuators (TLFs) limits gate fidelities in semiconductor spin qubits, yet locating individual fluctuators within a device remains challenging."
Abstract 2: "Here, we demonstrate a spatial triangulation method that combines the gate dependence of a TLF's detuning with the chemical potential shifts it induces in a sensing dot."
Abstract 3: "Applying this method to previously reported measurements from a gated Si/SiGe quantum dot device, we use electrostatic simulations to jointly constrain the fluctuator's three-dimensional position and the magnitude of its electric dipole moment."
Abstract 4: "We localize the fluctuator to a region spanning 31 nm by 1 nm laterally and 4 nm vertically within the bulk of the atomic layer deposited aluminum oxide, identifying the material hosting this individual charge-noise source."
Abstract 5: "The measurements are consistent with a vertically oriented TLF with a magnitude of 3 to 4 eÅ."
Abstract 6: "This approach provides a route to determining which materials and interfaces host active charge fluctuators in semiconductor spin qubit devices."

## 3. Figures, tables and equations

- **Fig. 1 (p. 1).** (a) Schematic cross-section of the simulated device: z axis in nm; oxide from 0 to 15 nm, Si cap 15 to 17 nm, SiGe 17 to 67 nm, Si well 67 to 75 nm, SiGe below. Gates sit on top of the oxide at z = 0. (b) Sketch of the gate-referred voltage shift measurement (sensing dot biased on a Coulomb blockade peak flank). (c) Sketch of the detuning lever-arm measurement (relative state lifetimes versus gate voltage). A false-colour device image shows gates T1, P, T2, SS2, S and plunger gates P1 to P4. No data are shown.
- **Fig. 2 (p. 2).** (a) 3D plot of positions and dipole moments consistent with the sensor (gate-referred voltage shift) data alone: a very large volume. (b) Configurations consistent with the five detuning lever arms alone: vertical dipoles of 3, 4 and 6 eÅ in the oxide and top of the SiGe spacer, per the caption. (c) Final region: depth 6 to 10 nm, 31 nm in y, 1 nm in x. (d) Gate layout at the oxide/gate interface with the search box; zoom shows the TLF at roughly x = -160 to -156 nm between y = 195 and 265 nm, near the P / SS2 / T2 gates. Axis labels read x (nm), y (nm), z (nm); the scales are 3D perspective views, so values are read from the text.
- **Fig. 3 (p. 3).** Synthetic-fluctuator validation. (a) representative synthetic fluctuators; (b) triangulation of a vertical 6 eÅ synthetic TLF with large assumed uncertainty; (c) the same with reduced uncertainty. The text (p. 4) gives the extents.
- **Fig. 4 (p. 4).** TLF configurations with a gate-referred voltage shift below 20 µV, for z, x and y orientations; (d) bar chart of counts (x 10^6) by dipole moment. Read from the bar chart: roughly 1 x 10^6 (z), 5 x 10^6 (x), 6 x 10^6 (y) configurations, each +/- about 0.5 x 10^6 (reading uncertainty on a small chart, p. 4).
- **Fig. 5 (p. 7).** Gate-referred voltage shift for a charge trap at 0.1 nm below the gate/oxide interface (about 2420 to 2460 µV, colour scale), 1 nm below (about 2600 to 3100 µV) and at depth 66 nm (about 10000 to 50000 µV).
- **Fig. 6 (p. 7).** Sensitivity of the simulated sensor chemical-potential shift (a) and P detuning lever arm (b) along a linecut of depths for 16, 18 and 20 sensor-dot electrons and a different oxide dielectric constant. The dipole size and orientation used for the linecut are not stated. In (a) the shift is about 40 µeV for depths 0 to 15 nm, rising to about 70 µeV near 60 nm and falling to about -55 µeV near 80 nm; in (b) the P lever arm runs from about -25 µeV/mV at d = 0 to about -2 µeV/mV at d = 80 nm. The curves nearly overlap at this plot scale, so the relative deviations cannot be read; the paper does not tabulate them.
- **Fig. 7 (p. 8).** Localization of four more synthetic fluctuators (7, 2, 9, 4 eÅ; orientations y, z, x, y). Large volumes for the horizontal ones; a narrower elongated column for the vertical 2 eÅ one.
- **Fig. 8 (p. 9).** Table-like chart of which (orientation, dipole) cells survive as constraints are added. Sensor alone and P alone allow everything; P+T2 leaves z at 1 to 10 and y at 2; all five detuning arms leave z at 3, 4 and 6 eÅ; adding the sensor leaves z at 3 and 4 eÅ.
- **Equations (p. 3), unnumbered.** (i) Δ V_g,eq = Δμ_sensor / (e α_P). (ii) Detailed balance Γ_A->B / Γ_B->A = exp[-ΔE / (k_B T_eff)], with ΔE = sqrt(t² + ε²) "for small values of detuning". (iii) λ = ∂ε/∂V_g. (iv) ε_{V0 -/+ δV} = φ_{r+d/2} - φ_{r-d/2}. (v) λ_sim = [ε_{V0+δV} - ε_{V0-δV}] / (2 δV), with δV = 1 mV.
- **Values stated in text.**
  - Stack (p. 2): quantum well 8 nm, SiGe spacer 50 nm, Si cap 2 nm, ALD aluminum oxide 15 nm. These sum to 75 nm at the well bottom, matching Fig. 1(a).
  - Occupations (p. 2): 1 electron under P3, 0 under P4, 18 under the sensing dot P.
  - Search grid (p. 2): x from -200 to -10 nm and y from 160 to 300 nm on a 1 nm grid; z from 0 to 79 nm at 1 nm, excluding the quantum well and the interfaces between layers; three orientations (x, y, z); displacement from 1 Å to 10 Å.
  - α_P = 0.053 eV/V (p. 3).
  - Detuning lever arms in µeV/mV, 95% confidence bounds from [15] (p. 3): P -5.6 (+0.6, -0.4); T2 1.33 (+0.27, -0.18); T1 0.24 (+0.85, -0.60); S -0.03 (+0.75, -0.43); SS2 0.005 (+0.048, -0.052).
  - Final region (p. 4): x = -157 to -156 nm; y = 230 to 261 nm; z = 6 to 10 nm; vertical dipole from charge displacements of 3 Å and 4 Å.
  - Synthetic validation (p. 4): assumed uncertainties 50 µV and 1 µeV/mV (Fig. 3b), giving z = 5 to 79 nm, x = -179 to -65 nm, y = 178 to 265 nm for the vertical 6 eÅ TLF, with dipoles 3 to 10 eÅ allowed and 0.04% of consistent configurations horizontal; 20 µV and 0.1 µeV/mV (Fig. 3c), giving z = 16 to 38 nm, x = -160 to -158 nm, y = 195 to 200 nm, dipole 6 eÅ except one at 5 eÅ.
  - Noise threshold (p. 4): 20 µV.
  - Charge traps (p. 7): simulated shift at least 2.4 mV versus an "experimentally measured value of 200 µV [15]".
  - Uncertainty sources (p. 7): ε_r = 8 versus nominal 10; 16 and 20 versus 18 sensor-dot electrons; mesh refinement changes the sensor chemical potential and excluded potential by 3% and 0.1% at 1 nm above the well.

## 4. Methods (as stated)

Stated, with pages:
- Self-consistent Schrödinger-Poisson simulation of the device geometry in Fig. 1; density under accumulation gates from a 1D density of states in z times a 2D Thomas-Fermi approximation in xy (p. 2).
- TLF modelled as a point charge switching between two close locations, standing for the multipole of the real configuration change (p. 2, App. C).
- Gate-referred voltage shift measured by RF reflectometry of a sensor dot on a Coulomb-blockade flank, converted with α_P; taken from [15] (p. 3).
- Detuning lever arms from the ratio of state lifetimes via detailed balance and a linear fit of ε against gate voltage; taken from [15] (p. 3).
- Simulation of the detuning proxy by placing the charge at r -/+ d/2 and evaluating the "excluded potential" at gate voltages shifted by 1 mV (p. 3, App. C).
- Acceptance rule: for every observable, the simulation interval from numerical uncertainty must overlap the experimental confidence interval (p. 3).
- Accuracy: local mesh refinement; higher-order spline interpolation of observables over a 3D grid (App. C, p. 8).
- Uncertainty budget: oxide ε_r, sensor-dot electron number, mesh refinement (App. B).
- Validation: synthetic fluctuators generated from the same simulator (p. 4, App. D).

Left unstated:
- The value, uncertainty and interval of the measured gate-referred voltage shift in the main text (200 µV appears only in App. A with no uncertainty); the interval used for the sensor observable in the acceptance rule.
- How the experimental 95% intervals of [15], which come from a joint fit, are combined with the simulation intervals; whether correlations between the five lever arms were used.
- The dipole magnitude and orientation used for Fig. 6; the step in dipole magnitude (integer Å is implied); whether both signs (+z and -z, and the sign of the charge) were sampled and how the sign convention of the experimental lever arms was fixed.
- The gate stack in the simulation: whether the four overlapping aluminum gate layers and the thermally grown oxide between them (described in [15]) are modelled, and at what heights; dielectric constants other than ε_r = 10 for the oxide; boundary conditions.
- Interpolation error; the confidence level or probability attached to the final region.
- Code, simulation inputs and the list of surviving configurations.

## 5. Supplementary material

None is supplied with the arXiv v1 (no ancillary files). The paper has Appendices A to E in the same PDF, which were read. The main text relies on [15] (Ye et al., Phys. Rev. B 110, 235305, arXiv:2401.14541) for all experimental inputs; that paper and its supplement were opened (Phase 4). The raw data of [15] are stated there to be available on request; processed data at Zenodo 10.5281/zenodo.10568688 (not opened).

## 6. Data and code availability

No data or code availability statement is given in this paper.

## 7. Headline claims (tier in brackets)

1. Abstract 2 and Intro: the combined gate-dependence-plus-sensor "spatial triangulation method" constrains position and dipole magnitude in 3D [tier 2].
2. Abstract 4 and Results p. 4: the TLF is localized to x = -157 to -156 nm, y = 230 to 261 nm, z = 6 to 10 nm, "31 nm by 1 nm laterally and 4 nm vertically" [tier 3].
3. Abstract 4 and Results p. 4: the TLF is located in (the bulk of) the ALD aluminum oxide, identifying the material hosting it [tier 3].
4. Abstract 5: the TLF is consistent with a vertical orientation and a 3 to 4 eÅ dipole [tier 2].
5. Intro p. 2 and Results: the chemical-potential shift alone is underconstrained; the detuning lever arms are what make triangulation possible [tier 2].
6. Results p. 4 and Fig. 3, 7: synthetic fluctuators show the procedure localizes (better for vertical orientations) [tier 2].
7. Intro p. 1: the measurements rule out the charge-trap model of App. A [tier 2].
8. Abstract 6 and Conclusion: the approach is a route to determining which materials and interfaces host active charge fluctuators [tier 2].

## 8. Open questions

- Q-1 (p. 4, App. A): What is the measured gate-referred voltage shift and its uncertainty, and what interval was used for the sensor observable in the acceptance rule? Only "200 µV" appears, in App. A.
- Q-2 (p. 3): What does the final region mean statistically? Six 95% intervals are intersected by an overlap rule; is the true TLF expected to survive with 95% probability, and how does the 6-way intersection and the correlation of the joint-fit intervals change that?
- Q-3 (p. 2): Does a search that excludes "the interfaces between layers" allow an interface TLF to be found, and does "within the bulk" follow from the search or from the data?
- Q-4 (p. 2): Is the search restricted to z >= 0, thereby omitting gate metal and the thermally grown inter-gate oxide that [15] describes (overlapping gate architecture)?
- Q-5 (p. 2, p. 3): Are the TLF sign and orientation (+z/-z, charge sign) both sampled? Are the experimental lever-arm signs, which depend on an arbitrary A/B labelling, matched with a fixed convention?
- Q-6 (p. 2): P3 has 1 electron and P4 has 0 in this paper; [15] states 0 in dot 3 and 1 in dot 4. Is this a labelling difference?
- Q-7 (p. 7): Fig. 6 does not state the dipole used; are the relative deviations used for uncertainty tabulated anywhere?
- Q-8 (p. 2): [18] reports amorphous AlOx dipole projections of 0.5 to 16 D (about 0.1 to 3.3 eÅ). The inferred 3 to 4 eÅ lies at or above this range; the paper says 1 to 10 eÅ is "consistent with what has been measured experimentally [18]".
- Q-9 (p. 4): Does the synthetic validation include any mismatch between the "data" simulator and the localization simulator (for example different ε_r, geometry or mesh)? None is described.
- Q-10 (p. 3): The statement ΔE = sqrt(t² + ε²) "for small values of detuning" - is the small-detuning restriction needed, and how are t and T_eff obtained when inferring ε?
- Q-11 (p. 8, 9): Appendix D cites "Fig. 6(a)" and "Fig. 6(b)" for the synthetic fluctuators (apparently Fig. 3 and Fig. 7); the Fig. 7 caption says "Fig. 6(a)". Are these label errors?
- Q-12 (p. 5 to 6): References [19] to [36] are not cited anywhere in the text provided. Is text missing?
- Q-13 (p. 1, 4): The abstract gives the region as "31 nm by 1 nm laterally"; the x extent is 1 nm on a 1 nm grid, that is two adjacent grid planes. Is the extent set by grid resolution rather than by the data?

No text addressed to a reviewer or to an AI system was found in the paper or on the arXiv page.
