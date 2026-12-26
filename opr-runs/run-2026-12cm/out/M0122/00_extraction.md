# Extraction

## 1. Bibliographic header

- Title: Bond-resolved lattice dynamics across the α → ω → β structural transitions of zirconium probed by EXAFS
- Authors as printed: J. E. F. S. Rodrigues, T. Irifune, M. M. Ferrer
- Venue: arXiv (cond-mat.mtrl-sci), arXiv:2612.29825v1, submitted 18 Dec 2026; PDF dated December 21, 2026. 7 pages, 4 figures. Publicly available.
- Notices: the arXiv listing (https://arxiv.org/abs/2612.29825v1) shows no withdrawal, correction or other notice and no ancillary files.

## 2. Abstract

Text of the arXiv listing (the PDF abstract reads the same, apart from typesetting):

> The pressure-induced $\alpha$(hcp)$\rightarrow\omega\rightarrow\beta$(bcc) sequence of zirconium is well established from X-ray diffraction, which probes the average lattice. Here, we follow the local structure and bond-stretching dynamics of the Zr-Zr pairs across the whole sequence by Zr K-edge EXAFS, from 10 to 295 K at ambient pressure and from 2 to 50 GPa at 295 K in a neon-loaded diamond-anvil cell with nano-polycrystalline anvils. At ambient pressure, the first and second shells behave as correlated Einstein oscillators with $\theta_E$ = 195(2) and 149(7) K, respectively. Under compression, we anchor the EXAFS geometry to the X-ray equation of state and use the mean-square relative displacement $\sigma^2$ as a probe of the bond stiffness. Three regimes appear: (i) in $\alpha$-Zr, the bonds soften above $\approx$6 GPa; at 13.8 GPa, before $\omega$ is detectable, the mean first-shell bond is 2.3% longer than the lattice predicts and the distance distribution is non-Gaussian, a local precursor of the martensitic transition; (ii) in $\omega$-Zr, the bond Einstein temperature is nearly pressure independent [$\gamma_E$ = -0.6(7)], far below the thermodynamic Grüneisen parameter; (iii) in $\beta$-Zr, the bonds stiffen strongly [$\gamma_E$ = 1.8(7) for the 8 nearest and $\approx$3.5 for the 6 next-nearest neighbors]. An embedded-atom potential fails to stabilize $\omega$ and $\beta$, whereas the universal machine-learned potential MACE-MPA-0, after correction of its phonon softening, stabilizes all three phases, gives the right magnitude of $\sigma^2$ and the sign, but not the size, of the $\alpha$ softening, and misses the $\omega$ anomaly. These results give a bond-level picture of the phase sequence that diffraction alone does not resolve.

## 3. Figures, tables, equations

- Fig. 1 (p. 3): (a) schematic P-T diagram with the two runs; (b) volume per atom against pressure, XRD Vinet EOS lines and EXAFS local volume. Legend of (b) reads "lines: XRD Vinet EOS (Ref. 2)". Lattice volumes: about 22.8, 22.1, 21.4, 20.7 Å3/atom at the four α points (read ±0.1, taken from Fig. 4b abscissae).
- Fig. 2 (p. 4): (a,b) |χ(R)| heat maps against T and P; (c,d) FEFF fit examples. In (c) the first-shell peak is about 5.5 Å^-3 at 10 K and 1.75 Å^-3 at 295 K (±0.1).
- Fig. 3 (p. 5): (a) σ²(T), first and second shell, with EAM diamonds and MACE harmonic crosses scaled by 1/1.93. First shell / cross at 10 K: 0.0025 / 0.0019 Å²; at 40 K 0.0025 / 0.0020; at 70 K 0.0029 / 0.0025; at 295 K both 0.0080 (±0.0001). EAM at 295 K 0.0096. (b) ratio-method ln(A_T/A_10K) against k². (c) Δσ² for three shells; legend θE = 189, 150, 164 K.
- Fig. 4 (p. 6): (a) σ²(P) at 295 K (read ±0.0002 Å²). Data, local-R: α 0.0081, 0.0079, 0.0094, 0.0113 (2.1, 5.8, 9.7, 13.8 GPa); ω 0.0080-0.0087 (20.4-31.6); β first shell 0.0076, 0.0068, 0.0063, 0.0060 (37.2-50.4). β second shell 0.0129(22), ~0.0104, ~0.0090, 0.0084 (error bar about ±0.0011). MACE MD × 0.71 stars: 0.0081 (2.1), 0.0086 (13.8), 0.0063 (20.4), 0.0057 (31.6), 0.0064 (37.2), 0.0043 (50.4). (b) θE against volume with γE = -1.9(6), -0.6(7), 1.8(7). Points (±1 K): α 201, 204, 186, 169; ω 202, 201, 198.5, 194; β 207.5, 220.5, 228, 234; volumes α 22.81, 22.07, 21.37, 20.71; ω 19.48, 19.23, 18.65, 18.30; β 17.35, 17.02, 16.62, 16.30 (±0.03). (c) δRloc (left axis) and ratio-method intercept (right axis): intercept rises to about +0.08 across ω and +0.19 across β (±0.01), falls to -0.13 and -0.15 in α. (d) MD first-shell distance distributions.
- No numbered tables or equations in the main text. Tables S1-S3 and Fig. S2 are in the Supplemental Material.

## 4. Methods

- Samples: "a Zr reference foil at room temperature" (p. 1); "The sample, a 30–40 µm disk laser-cut from a foil of the same batch" (p. 2). Purity, supplier and texture are not stated anywhere. Figures 2-3 show run 1 (foil), Figs. 2 and 4 show run 2 (one DAC disk).
- Beamline ESRF BM23, transmission, Zr K edge, Si(111), Pt mirrors (p. 1).
- Run 1: 10-270 K, liquid-He cryostat, three ionization chambers, 11 spectra including the 295 K foil (pp. 1-2). Run 2: 295 K, 2.1-50.4 GPa, 13 points, KB focus, membrane DAC, NPD anvils 300 µm culets, neon medium, ruby gauge (pp. 1-2).
- Analysis (p. 2): Larch, FEFF8L; temperature series fitted simultaneously (k = 3-17 Å^-1, R = 2.0-4.65 Å, R-factor 0.011); pressure series (k = 3-14, R = 2.0-3.6 Å, R-factor 0.023 local-R); hcp c/a = 1.593, ω c/a = 0.623 fixed; geometry scaled to Vinet EOS of Ref. [4]; "EOS-fixed" and "local-R" variants; linear combination of end members; ratio method; θE from each 295 K σ²; γE = -dlnθE/dlnV.
- Simulations: Metropolis Monte Carlo with Mendelev-Ackland EAM; Langevin MD with MACE-MPA-0 (2 ps runs); phonopy quantum corrections; scale factors λ = 1/1.93 (harmonic) and λMD = 0.71.
- Left unstated in the main text: sample purity; number of scans; pressure uncertainty and gradient; whether the decompression path was measured; amplitude factor S0²; how the uncertainties on σ², θE, δRloc were obtained; MD cell size, equilibration and statistical uncertainty; how static disorder was treated in converting σ² to θE; the LCA end-member spectra; detection limit for ω.

## 5. Supplementary material

None supplied and none in the arXiv ancillary files; the reference [16] gives "[URL will be inserted by publisher]". Referred to but not available: experimental details, data reduction, FEFF models, ratio-method calibration, Tables S1, S2, S3, all fitted parameters, simulation details, Fig. S2.

## 6. Data and code availability

No data or code availability statement.

## 7. Headline claims

A-04 (no ω detected at 13.8 GPa), B-01 (θE at ambient), C-04 (2.3% longer bond), D-02 (α softening), D-04 (ω stiffness pressure independent), D-05 (β stiffening), D-06 (β second shell γ ≈ 3.5), E-03 (EAM fails), E-04 (MACE phase stability), E-05 (σ² magnitude), E-06 (sign of α softening), E-07 (misses ω anomaly), F-01 (local precursor), F-06 (bond-level picture). Tiers are given in the registry.

## 8. Open questions

- Q-1: How is static disorder separated from thermal disorder in the θE values of run 2, measured at one temperature? (p. 4)
- Q-2: What is the Zr purity, on which the paper says the onset depends? (p. 2, p. 5)
- Q-3: What amount of ω (or of disordered intermediate) could go undetected at 13.8 GPa when the linear combination fails with R = 0.20? (p. 2)
- Q-4: Does a single σ² factor bring MACE into agreement at all temperatures? Fig. 3a crosses lie below the data at low T. (p. 5)
- Q-5: Does MACE-MPA-0 reproduce phase stability, given that it keeps ω below β to 50 GPa? (pp. 4-5)
- Q-6: What is the uncertainty on γ ≈ 3.5 for the β second shell? (p. 3)
- Q-7: Was the May 2026 erratum to Ref. [4] taken into account? (p. 1)
- Q-8: Why does the Fig. 1b legend cite Ref. 2 for the EOS while the caption cites Ref. [4]? (p. 3)
- Q-9: Do skewness and fixed c/a explain a positive offset in β? (p. 2)
- Q-10: How large are the MD statistical uncertainties behind a +7% change from 2-ps runs? (p. 3)
