# Phase 0: Extraction

## 1. Bibliographic header

- Title: Understanding the superconducting proximity effect in semiconductors through quantum oscillations
- Authors as printed: Milo Coombs, Teun A. J. van Schijndel, Yu Wu, Jason T. Dong, Yilmaz Gul, Julian Choi, Christopher J. Palmstrøm, Greg P. Mazur
- Server and identifier: arXiv:2609.01593v1 [cond-mat.supr-con], dated 1 Sep 2026. Publicly available.
- Notices: the arXiv abstract page for v1 was fetched; no withdrawal, correction or ancillary files are listed on it.

## 2. Abstract (verbatim, p. 1)

"Superconductor–semiconductor hybrids host emergent states of matter and offer a platform for new qubits, but the superconducting metal shunts electrical transport, which rules out conventional semiconductor characterization and leaves the hybrid parameters to speculation. Here we determine density, mass, g-factor, mobility and subband occupation beneath the superconductor, from Shubnikov–de Haas oscillations of a buried InAs quantum well under Al, Sn, V, Nb, Ta and Re films, with a Dingle analysis that accounts for the shunt. Every metal adds an interface subband whose occupation falls into one of two classes, whereas the mass and g-factor of the buried well are unchanged to within 10%. Within the uncertainty set by the transport mobility, no film shortens the quantum lifetime of the buried well, and Al and Sn lengthen it. Quantum lifetimes bound the hybridization of the interface subband to 2–4 meV. These measurements supply the normal-state parameters that tunnelling spectroscopy renormalizes but cannot measure."

## 3. Figures, tables and equations

- Fig. 1, p. 2: schematic of the stack (In0.75Ga0.25As (10 nm) / InAs (7 nm) / In0.75Ga0.25As) and band profile; four collinear probes.
- Fig. 2a, p. 3: smooth R_s(B). Read from the panel at 600 dpi (about ±20% on the log axis): at B near 0.3 T, B1 ≈ 300, B2 ≈ 240 Ω/sq, Nb ≈ 70, Ta ≈ 70, Re1 ≈ 55; at 14 T, B1 ≈ 4700, B2 ≈ 3400, Nb ≈ 220, Re1 ≈ 220, Sn ≈ 9.7.
- Fig. 2b, c: background-subtracted oscillations and chirp-z spectra for B1, B2 and eight film samples.
- Fig. 2d: cyclotron masses. Interface marker for 3-nm Re at ≈0.032 m_e, at the lower edge of the panel (±0.001); no quantum-well marker for 3-nm Re.
- Fig. 2e, f: amplitudes against 1/B with conventional and shunt-corrected fits.
- Fig. 3a–d, p. 5: tilt dependence and waveform inversion. 3e: |g| m*/m_e = cos θ_z for 11 branches (bare, Al, Ta, Sn, V, 1-nm Re quantum well; Al, Ta, Sn, V, 1-nm Re interface): quantum well 0.205–0.214; Al interface 0.266, Sn interface 0.254, others ≈0.214–0.217; mean 0.220. No Nb, 3-nm Re or 6-nm Re points.
- Fig. 3f: induced-gap ceilings, 0.31–0.81 of Δ0; Sn not determined.
- Table I, p. 7: per sample and subband T_c, F, n, m*, µ_q interval, τ_q, Γ_max, Δ_ind max. Quantum well: B1 F 5.2 T, µ_q 9.9; B2 5.2, 12.1; Al 5.0, 10.9–16.0; Sn 5.5, 12.2–15.9; Ta 4.8, 8.4–12.3; Nb 4.8, 10.2–15.4; V 5.2, 9.3–12.6; Re 6 nm 5.1, 8.1–10.8; Re 3 nm 4.9, n.d.; Re 1 nm 5.4, 8.4–12.8 (µ_q in 10^3 cm²/Vs). Interface F: Al 26.5, Sn 25.4, Ta 11.7, Nb 11.6, V 12.4, Re6 11.0, Re3 13.4, Re1 18.3 T; Γ_max 3.2, 3.8, 2.4, 2.7, n.d., 1.9, 2.7, 3.1 meV.
- Eq. (1) shunt-corrected amplitude; Eq. (2) occupation energy; Eq. (3) two-channel δρ_xx; Eq. (4) spin zero; Eq. (5)–(7) wide-band self-energy, Z and renormalization; Eq. (8)–(11) escape rate and bounds; Eq. (12) Δ_ind/Δ0 ≈ 1 − Z.

## 4. Methods

- Samples (p. 1–3, Methods p. 7): abstract and conclusion: "Al, Sn, V, Nb, Ta and Re films"; Methods and Table I: Al 2.3 nm, Sn 5 nm, Ta 5 nm, Nb 2 nm, V 3 nm, Re 6 nm (crystalline), Re 3 nm and 1 nm (amorphous), uncapped B1 and B2. Fig. 2 shows data for all ten; Fig. 3 tilt data for B2, Al, Sn, Ta, V, 1-nm Re only.
- Growth: MBE wells, atomic-H desorption of an As cap, metals deposited at 7 K. p. 2 says electron-beam evaporation (Ta, Nb, Re) or effusion cell (Al, Sn, V); Methods says "molecular-beam evaporation". 2.5-nm Al cap oxidized in situ (not on the Al film).
- Transport: four collinear probes 1 mm apart on unpatterned material, ≤14 T, perpendicular and tilted, 1.8–20 K; fit windows start at 0.50–0.75 T (quantum well) and 0.75–1.00 T (interface).
- Analysis: polynomial detrending, chirp-z transform; LK masses in sliding windows of 2.5 periods; µ_q from Eq. (1) at the lowest normal-state temperature, reported as the interval from µ_t → ∞ to τ_t/τ_q = 2; bins with ν ≥ 4 and amplitude above four times the noise floor; spin zeros from damped coincidence fits.
- Unstated: number of samples or cooldowns per film; uncertainties on F, m*, θ_z, µ_q; detrending order and band-pass parameters; current and excitation; tilt range and angles per sample; wafer identity of hybrids and references.

## 5. Supplementary material

None supplied; no ancillary files on arXiv. The text refers to an "SI" for: Al interface frequency reproducibility between cooldowns; 2–6 K reproducibility of µ_q intervals; non-identifiability of µ_t from the background; the τ_t/τ_q sweep over [1, 4]. TEM is cited to a manuscript in preparation [41].

## 6. Data and code availability

"Full analysis script ... is deposited at the public repository and will be available at the time of manuscript submission" (p. 8); no repository or identifier is named; no data statement.

## 7. Headline claims

1. Every metal adds an interface subband (abstract). Tier 1.
2. Its occupation falls into one of two classes (abstract, conclusion). Tier 2.
3. The work function does not predict the class (conclusion). Tier 2.
4. The buried-well mass is unchanged to within 10% (abstract). Tier 1.
5. The buried-well g-factor is unchanged beneath the six metals (abstract, p. 2). Tier 2.
6. No film shortens the buried-well quantum lifetime (abstract). Tier 2.
7. Al and Sn lengthen it (abstract, conclusion). Tier 2.
8. Lifetimes bound the interface hybridization to 2–4 meV (abstract). Tier 2.
9. The shunt-corrected Dingle analysis (abstract, method). Tier 2.
10. The measurements supply the normal-state parameters tunnelling cannot (abstract). Tier 1.

## 8. Open questions

- Q-1 (p. 1–3): Does the 18.3 T branch of 1-nm Re fit either of the two classes?
- Q-2 (p. 3): "the quantum-well frequency does not move at all" with thickness, but Table I gives 5.1, 4.9, 5.4 T?
- Q-3 (p. 5): Is the g-factor measured under Nb, 6-nm Re or 3-nm Re?
- Q-4 (p. 3): "six in all" interface branches in tilt, but Fig. 3e shows five?
- Q-5 (p. 4): Al/Sn interface nulls "near the edge of the measured tilt range" although cos θ_z = 0.266, 0.254 are at lower angle than the 78° nulls?
- Q-6 (p. 4): Do the lifetime intervals support "no film shortens" against B2 as well as B1?
- Q-7 (p. 4): Γ_int "1.9–3.2 meV" in the text against 3.8 meV for Sn in Table I?
- Q-8 (p. 5): How large is the uncertainty of the reference disorder rate compared with the Γ_QW bounds?
- Q-9 (p. 2, Fig. 2d): 3-nm Re interface marker at ≈0.032 m_e, while the caption says the sample has no mass and Table I assumes 0.042?
- Q-10 (p. 2, 8): 3-nm Re normal above 7 K (Methods) or above 10 K (Fig. 2 caption)?
- Q-11 (p. 9): Where is the analysis script?
- Q-12 (p. 6): m*_sub = 0.08 m_e from 0.04/0.54?
