# Phase 0: Extraction

## 1. Bibliographic header

- Title: Towards a quantum ruby lattice antiferromagnet
- Authors as printed: Pratyay Ghosh, Daniel Guterding, Akira Matsuo, Koichi Kindo, Taketo Nakatani, Chishiro Michioka, Harald O. Jeschke, Hiroaki Ueda
- Server: arXiv, cond-mat.str-el. Identifier: arXiv:2612.02449v1, dated 1 Dec 2026. Public.
- Notices: the abstract page (https://arxiv.org/abs/2612.02449v1) shows no withdrawal, correction or comment notice, only version v1.
- 18-page PDF: main text (p. 1–8), Supplementary Information (p. 9–18 of the file). No ancillary files listed.

## 2. Abstract (verbatim)

"The ruby lattice, an Archimedean tiling of triangles, squares, and hexagons, is predicted to host exotic phases such as quantum spin liquids, valence-bond crystals, and magnetization plateaus. Its topologically ordered phases have also made it prominent in the context of quantum computing. While some of us recently identified two chromium and iron fluorides as classical antiferromagnets on the ruby lattice, a quantum analogue has so far been missing. Here, we synthesize CsBaTi3F12, in which Ti3+ ions with S = 1/2 form a nearly perfect ruby lattice. Thermodynamic and high-field magnetization measurements show no signature of magnetic order down to 2 K. Using density functional theory based energy mapping, we find all nearest-neighbour couplings of the Heisenberg Hamiltonian to be antiferromagnetic. However, the distortions of the ruby lattice result in a Hamiltonian characterized by unusual spin chains of alternating squares and triangles. Using a combination of tensor network techniques we show that CsBaTi3F12 has a gapped ground state and features a sequence of quantum plateaus at 1/3 and 2/3 of the saturation magnetization."

The listing's abstract matches.

## 3. Figures and tables

Page numbers are the PDF file's.

- **Fig. 1** (p. 1): crystal structure.
- **Fig. 2** (p. 2): J1–J12 against U, with U fixed where θCW = −41.9 K (U = 3 eV); ruby layer with bond labels.
- **Table I** (p. 3): at U = 3 eV, J1…J12 = 5.6(2), 59.4(1), 9.2(2), 58.0(1), 32.8(1), 1.2(1), 76.6(1), 54.1(1), 81.1(1), 87.9(2), 11.8(1), 26.6(2) K; d = 3.7106–3.8100 Å.
- **Fig. 3a** (p. 3): χ(T), y axis "10^-2 emu/Ti". Read from the enlarged panel (±0.03e-2): data at 0.1 and 1 T ≈ 4.1e-2 (2 K), 1.51e-2 (30 K), 0.80e-2 (100 K), 0.33e-2 (295 K). Calculated 4 T curve ≈ 1.29e-2 (30 K), 0.87e-2 (100 K), 0.39e-2 (295 K); 0.4 T curve has a maximum ≈ 2.2e-2 near 5 K.
- **Fig. 3b** (p. 3): Cp/T, no sharp peak; maximum ≈ 2.16 J mol^-1 K^-2 near 60 K; minimum ≈ 0.50 near 4.5 K; ≈ 0.84 at 2 K. Debye–Einstein fit drawn above 100 K.
- **Fig. 3c** (p. 3): Cmag/T. Read from the inset (±0.03): data 0.78 (2 K), 0.49 (4.5 K), 1.38 (18–20 K), 0.94 (30 K), 0.24 (49.5 K), about 0 above 75 K. Calculated (N = 144): peak ≈ 3.7 at 2.5 K, 1.06 near 10 K, 1.30 at 20–25 K, 1.18 (30 K), 0.64 (50 K), 0.11 (103 K).
- **Fig. 4a** (p. 4): M(H). Data 1.3 K: ≈ 0.33 μB/Ti at 32 T, ≈ 0.645 at 62 T; 4.2 K: ≈ 0.60 at 62 T. Calculated 0 K (DMRG): points near 1/3 from about 33 to 46 T, near 2/3 from about 55 to 81 T, saturation (1.0 μB/Ti) from about 90 T (±2 T). cMC curve, field divided by √3.
- **Fig. 4b** (p. 4): dM/dH. Maximum near 50 T at both temperatures; minimum near 31–34 T; weak maximum near 23 T at 1.3 K.
- **Fig. 5** (p. 5): (a) chain; (b) ground-state correlations; (c) correlation decay, ξ = 8.1, N = 240; (d) gap against 1/Nuc, points 6.05, 5.42, 5.12, 4.95, 4.85 % of J10 at Nuc = 8–24, label "Δ∞ = 4.2 % of J10".
- **Eq. 1** (p. 4): H = Σ(i<j) Jij Si·Sj.
- **Supp. Table 1** (p. 9–10): P21/c, a = 10.16502(15), b = 24.2464(2), c = 10.24928(16) Å, β = 119.727(2)°, 34 sites.
- **Supp. Fig. 1** (p. 11): inverse susceptibility, "θ = −41.9 K, C = 1.14 emu K/Ti".
- **Supp. Table 2** (p. 11): couplings for U = 2–4.25 eV.
- **Eqs. S1–S4** (p. 10–11): Debye–Einstein model, n = 17, wD = 0.620, ΘD ≈ 251 K, ΘE ≈ 691 K, fitted for T ≥ 100 K with no magnetic term.
- **Supp. Figs. 2–3** (p. 12–13): classical order, q = (0, 0, 0.5); cMC bond angles.
- **Supp. Tables 3–4, Supp. Figs. 4–7** (p. 14–18): Wannier on-site energies, superexchange estimates, hoppings and bends.

## 4. Methods

- Sample: polycrystalline CsBaTi3F12 from CsF, BaF2, TiF3 in sealed Cu or Ni tubes, argon glovebox (p. 2). "A tiny single crystal found in the polycrystalline sample" for X-ray diffraction, room temperature, Mo Kα (p. 2).
- χ(T): MPMS-XL, 2–350 K, 0.1 and 1 T (p. 3). Cp: PPMS-14LHS (p. 3). M(H): pulsed field to 62 T, 1.3 and 4.2 K, induction method (p. 3); derivative from smoothing splines, tolerance 3e-4 μB/Ti (p. 4).
- DFT: FPLO, GGA+U, JH = 0.64 eV, 80 spin configurations (p. 4). DMRG up to N = 240, bond dimension 1600; MPS purification N = 144 (p. 4–5). cMC, Luttinger–Tisza (p. 4, 12). Wannier two-site ED (p. 14–16).
- Sample lists: one compound throughout; no batch, mass or number of samples is given.

Not stated: reaction temperature, time, stoichiometry and yield; powder diffraction or any other phase-purity check; X-ray refinement statistics, deposition number; sample masses; diamagnetic correction; specific-heat temperature range and field; calibration of the pulsed-field magnetization; g factor; bond dimension convergence, truncation error; boundary conditions of the DMRG chains.

## 5. Supplementary material

Supplied inside the same PDF. The main text's citation [33] gives a placeholder URL; the material it describes is present.

## 6. Data and code availability

"available from the authors upon reasonable request" (p. 6); no code statement.

## 7. Headline claims

1. CsBaTi3F12 is synthesized (abstract; p. 2). Tier 2.
2. Its Ti3+ S = 1/2 ions form a nearly perfect ruby lattice (abstract). Tier 2.
3. No magnetic order down to 2 K (abstract). Tier 2.
4. All nearest-neighbour couplings are antiferromagnetic (abstract). Tier 2.
5. The couplings reduce the lattice to triangle–square chains (abstract, p. 4). Tier 2.
6. The compound has a gapped ground state (abstract). Tier 2.
7. It features quantum plateaus at 1/3 and 2/3 (abstract). Tier 2.
8. Measured M(H) follows the calculated sequence (p. 5). Tier 2.
9. It shows how S = 1/2 fluctuations produce a nonmagnetic ground state on a nearly perfect ruby lattice (p. 6). Tier 2.

## 8. Open questions

- Q-1: Fig. 3a and Supp. Fig. 1 are labelled per Ti, but C = 1.14 emu K is three times the S = 1/2 value; is the normalisation per formula unit? (p. 3, 11)
- Q-2: Is the entropy under Cmag/T within 3R ln 2 per formula unit? (p. 3)
- Q-3: Do the calculated C(T) and χ(T) of Fig. 3 follow from Table I? (p. 3)
- Q-4: Does the calculated saturation field of about 90 T follow from Table I? (p. 4–5)
- Q-5: Is the polycrystalline sample single phase? (p. 2)
- Q-6: Is the gap 0.043 J10 (text) or 4.2 % (Fig. 5d)? (p. 5)
- Q-7: Does the 4 T calculation say anything about data taken at 0.1 and 1 T? (p. 5)
- Q-8: Does the neglect of J1 = 5.6 K, larger than the gap, leave the gap claim standing? (p. 6)
