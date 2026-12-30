# Phase 0: Extraction

## 1. Bibliographic header

- Title: Probing the Rung-Mott Insulator in Bosonic Two-Leg Ladders
- Authors as printed: Christopher Parsonage, Lennart Koehn, Lorenzo Carfora, Ben Watson, Timon Hilker, Elmar Haller, Peter Kirton, Arthur La Rooij, Stefan Kuhr
- Server: arXiv:2611.32680v1 [cond-mat.quant-gas], 24 November 2026 (dated November 25, 2026 in the text). Publicly available.
- Notices: none found on https://arxiv.org/abs/2611.32680v1 (one version listed; no withdrawal).
- Text addressed to a reviewer or AI system: none found.

## 2. Abstract (listing; same wording as the PDF)

"Mott insulators typically appear at integer densities, but certain lattice geometries or non-local interactions can stabilise Mott insulators at fractional densities. In this work, we study strongly interacting two-leg ladders using ultracold bosonic atoms around half-filling, and identify the rung-Mott insulating (RMI) phase through its characteristic rung occupation in site-resolved measurements. We probe its excitation spectrum via lattice modulation spectroscopy, and interpret the observed spectra using numerical simulations that include the driven dynamics, coupling to multiple excited states, and energy offsets. As with other Mott insulators, the RMI phase is characterized through its incompressibility, which we probe via a site-resolved analysis of densities and chemical potentials. Our results provide direct insight into the excitation dynamics of a strongly correlated ladder system, and pave the way for studying transport and further dynamical properties in low-dimensional quantum systems with programmable lattice geometries."

## 3. Figures, tables and equations

- Fig. 1 (p. 1-2): ladder geometry; one reconstructed image (V⊥ = 5 Er, V∥ = 20 Er).
- Eq. 1 (p. 2): Bose-Hubbard ladder Hamiltonian.
- Fig. 2 (p. 2): (a) DMRG gap map; (b) R vs V∥, rising from 0.47-0.51 (5-10 Er) to 0.68-0.79 (20-30 Er), ±0.01 reading; band for kBT = 10.1-13.5 J∥; (c) R vs V⊥, 0.75 to about 0.53; points near 0.71, 0.625, 0.65 at 8, 11, 14 Er above the band; (d) R over the central eight rungs vs atom number, maxima 0.70, 0.68, 0.54 near 11 atoms for J⊥/J∥ = 27, 12, 1.
- Fig. 3 (p. 3): resonance vs J⊥/J∥ = 4, 6, 10, 16, 27: about 61, 90, 113, 153, 182 Hz (±5 Hz); bars are widths; band 30-130, 60-133, 90-150, 125-175, 165-200 Hz; gap line about 20, 38, 63, 97, 137 Hz. Inset (J⊥/J∥ = 27): baseline R 0.46-0.48, minimum 0.37.
- Fig. 4 (p. 4): (a) Var(R) maps; (b) κn² vs μ_loc: J⊥/J∥ = 27 maxima 0.027/0.028 at about -28/+18 J∥, minimum 0.021 near -9 J∥; J⊥/J∥ = 1 peak 0.066 near -1 J∥, 0.026 at 18 J∥.
- Table I (SM): V⊥ = 5, 7, 9, 11, 13 Er at V∥ = 20 Er: U = 548, 615, 673, 717, 754 Hz; J∥ = 5 Hz; J⊥ = 134, 80, 49, 31, 20 Hz; T/J∥ = 12(2); ΔE/J∥ = 27.0, 19.9, 13.0, 7.9, 4.5.
- Table II (SM): rung populations vs bias 0-150 Hz.
- Fig. S1: mean site occupations, about 1600 runs; confinement leg bias 0.23 J⊥.
- Fig. S2: (a) density fit, 8 atoms, μ/J∥ = -19.4(2), T/J∥ = 7.9(2); (b) μ vs atom number; (c) n(μ) for J⊥/J∥ = 27, n from 0.02 to 0.80, n = 0.5 near μ = -7 J∥; (d) n(μ) for J⊥/J∥ = 1, to about 0.9.
- Eqs. 2, 3 (SM): purification state; drive V∥(t).
- Figs. S3-S7: zero-temperature modulation simulations (S3: L = 16, ratios 10 and 16; gap lines near 64 and 99 Hz; caption says 0.75 J⊥ and 0.49 J⊥; S4: size scaling; S5: L = 2, 4 weak and strong drive; S6, S7: populations).

## 4. Methods as stated

- Sample: 87Rb, about 200-atom BEC, F = 1, mF = -1; five ladders of 2 × 16 sites; vertical lattice 25 Er, λ = 1064 nm; DMD barriers at 666 nm, about 3U, 18 × 18 pixels per site.
- Imaging: parity projection; Lucy-Richardson reconstruction.
- Selection: Fig. 2(b,c) 9-12 atoms; Fig. 3 6-16 atoms on 16 rungs.
- Modulation: 25% of V∥, 30-100 ms.
- Theory: DMRG (L = N = 10 for Fig. 2(a)), TEBD purification (L = 8, β = 30/Er and 40/Er), TEBD modulation (30 ms).
- Compressibility: centre from centre of mass; fit of n(ε_j) per atom number with isolated-rung grand-canonical model (μ, T free).
- Sample lists: abstract "strongly interacting two-leg ladders … around half-filling"; results give the lattice depths above; conclusions "two-leg ladder systems with near half-filling". Data shown match these.

Left unstated: number of runs per point in Figs. 2 and 3; rungs averaged in Figs. 2(b,c) and 3; hold times; four of the five spectra; fitted T per atom number and for J⊥/J∥ = 1; parity projection in the fit; uncertainties of resonance centres.

## 5. Supplementary material

Supplied within the PDF (Sections A, B; Figs. S1-S7; Tables I, II). No separate ancillary files listed. Nothing referred to is missing.

## 6. Data and code availability

No statement.

## 7. Headline claims

A-01 (tier 1), B-01 (2), B-02 (2), C-01 (2), C-02 (2), C-04 (2), C-05 (2), D-04 (2), D-05 (2), E-01 (2). Texts and locations in the registry.

## 8. Open questions

- Q-1: Why is the off-resonance R in Fig. 3 about 0.47 when Fig. 2(b) gives 0.75? (p. 3)
- Q-2: Is 1.1 J⊥ equal to 5% of 3U? (p. 4, Table I)
- Q-3: How does 5% leakage give Δ = 12.5 Hz? (Sec. A III)
- Q-4: Is the lower band edge ε_B = 0 or 0.56 J⊥? (Sec. B II 2, Fig. 3)
- Q-5: Do the Fig. S3 caption gaps match Table I?
- Q-6: T = 12(2) J∥ or 7.9(2) J∥? (p. 3, Fig. S2)
- Q-7: Does Fig. 4(b) integrate to the densities of Fig. S2(c,d)?
- Q-8: Is the dip in Fig. 4(b) at μ ≈ 0? (p. 4)
- Q-9: Is variance low above 20 atoms at all offsets? (p. 4)
- Q-10: The text cites a Fig. 4(c) (Sec. A V) that does not exist.
- Q-11: The introduction repeats a garbled sentence about hard-core bosons (p. 1).
