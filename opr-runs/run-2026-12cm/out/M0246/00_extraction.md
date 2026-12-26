# Phase 0: Extraction

## 1. Bibliographic header

- Title: AI-Guided Discovery of Magnetism in a Trinuclear Fe2Ni Metal-Organic Framework
- Authors (as printed): Thilini M. Dinamithra, Avinash Pathapati, Raman Mishra, J. N. Hohman, Menka Jain, Alexander V. Balatsky
- Venue: arXiv preprint, cond-mat.mtrl-sci (cs.AI). Identifier: arXiv:2612.14927v1, submitted 9 Dec 2026. Publicly available.
- Notices: the arXiv abstract page (https://arxiv.org/abs/2612.14927v1), read in this run, shows one version and no withdrawal or comment. No ancillary files listed.

## 2. Abstract (verbatim, from the PDF)

We report the synthesis and magnetic characterization of a mixed-metal Fe2Ni terephthalate metal–organic framework (MOF), Fe2NiH12(C8O5)3, that was proposed by the Doublet Labs AI materials-discovery platform as a magnetic candidate and selected by the Hohman group for experimental testing. The compound was prepared solvothermally from Fe(III) and Ni(II) salts and terephthalic acid in DMF, with and without HCl modulation. No magnetic data have previously been reported for this framework, and the measurements presented here are the first characterization of its magnetism. Magnetometry (1.8–400 K, ≤5 T), corrected for a separately measured empty-holder background, shows a strongly reduced paramagnetic moment and no long-range order or intrinsic hysteresis above 1.8 K. A joint fit of the susceptibility and of magnetization isotherms at 1.8, 2 and 10 K with an exact 108-state model of isolated Fe(III)2Ni(II)(μ3-O) trimers gives antiferromagnetic J1(Fe–Ni) = −143 ± 15 K and J2(Fe–Fe) = −72 ± 8 K. The ratio J2/J1 = 0.503 places each cluster at a spin-frustration crossover: the ground state is a spin singlet with a triplet only Δ ≈ 1.5 K above it, instead of the S = 4 ferrimagnetic state expected from collinear moment counting. Symmetry-allowed Dzyaloshinskii–Moriya exchange, which would mix the singlet and triplet, does not improve the description and is bounded to |D| < 0.12 K. Following the classification of MOF magnets by Thorarinsdottir and Harris, we discuss why this framework is a gapped cluster paramagnet rather than an ordered magnet, predict a field-induced singlet–triplet crossing near 1.1 T, and identify near-degenerate, field-switchable trimer states as a new target for AI-guided screening.

The arXiv listing abstract has the same content.

## 3. Figures, tables, equations

- Fig. 1 (p. 3): rendering of the AI-proposed cell (P1, a = 6.827, b = 21.215, c = 21.190 Å, α = 119.64°). No atomic coordinates.
- Fig. 2 (p. 4): sketch of the isosceles trimer.
- Fig. 3a (p. 5): χT vs T, 500 Oe, ZFC and FC, raw and holder-subtracted. Read from the embedded 2000×1520 image (±0.02): FC 1.29, 1.65, 1.79, 2.11, 2.77, 3.53, 4.22, 5.41 at 2, 10, 20, 50, 100, 150, 200, 300 K; ZFC 1.46, 1.82, 1.90, 2.05, 2.42, 2.94, 3.71, 5.49.
- Fig. 3b: 96 binned FC points with the joint fit. At 2 K data 1.27 ± 0.02, fit curve ≈ 1.43; at 30 K data 1.91, curve ≈ 1.80.
- Fig. 3c: isotherms 1.8, 2, 10 K with fit curves; at 5 T 3.13, 3.06, 1.24 μB (p. 6).
- Fig. 3d: Δχ² vs D_z on Fe–Ni bonds.
- Table 1 (p. 6): χT 6.2 (400 K), 5.4 (300 K), 1.8–2.1 (20–50 K), 1.43 (2 K, ZFC 1.54); θ ≈ −390 K.
- Table 2 (p. 7): J1 −142.7 ± 2.5 K, J2 −71.7 ± 1.3 K (systematic −113 to −157, −57 to −79), ρ 0.5027 (0.502–0.505), gap 1.51 K (0.3–1.6), c 0.108 (0.07–0.21), n 0.726 (0.66–1.0), s 1.068, M0 8.6e-6 emu, |D1| < 0.12 K, reduced χ² 1.28.
- Fig. 4 (p. 9): Zeeman diagram (Bc = 1.13 T) and F-manifold minima vs ρ for 0.1 < ρ < 0.8.
- Eqs. 1–10 (pp. 4–11): nominal χ and μeff; spin Hamiltonian (2); Kambe levels (3); data model (4); E_min(F) (5); gap (6); Curie–Weiss (7); mean-field Tc (8); z|J′| ≳ Δ (9); Bc (10).
- Fig. S1 (pp. 16–17): PXRD. Upper figure: "72 h" and "HCl, 72 h" samples against simulated MIL-88B(Fe); sample peaks near 8.8, 9.0, 10.1, 11.1, 14.0, 15.7, 17.7, 18.1° (first), 8.8, 14.0, 15.7, 17.8° (HCl). Lower figure: "24 hours" (peaks 9.0, 11.0°) and "72 hours" (8.8, 14.0, 15.7, 17.8°), HCl condition not stated. No simulated pattern of the AI cell; wavelength not stated.
- Fig. S2 (p. 17): SEM, without and with HCl, 72 h.
- Table S1 (multiplets), S2 (two bases agree), S3 (fit variants, p. 22: main χ² 861 = 635 χT + 226 M(H); n = 1: J1 −156.6, gap 0.28, c 0.212, χ² 1832; M0 = 0: J1 −112.8; ZFC: J1 −439), S4 (DM profile), S5 (free-spin alternatives).
- Fig. S3 (p. 23): triplet energies and trimer χT vs |D1|.

## 4. Methods

- Synthesis (pp. 2–3, 15–16): Fe(NO3)3·9H2O 0.667 mmol, NiCl2·6H2O 0.333 mmol, H2BDC 1.0 mmol, DMF 15 mL, 160 °C, 24 or 72 h, with or without 1 equivalent HCl; yield ≈ 100 mg.
- Samples, every listing: abstract "with and without HCl modulation"; Section 2 products at 24 h and 72 h, without and with HCl; magnetometry "A 3.5 mg portion of the polycrystalline product"; Section 7 "a 3.5 mg powder sample"; SI S1 same four conditions; conclusion "synthesized by a simple solvothermal route". Data shown: PXRD for 72 h both conditions and one 24/72 h pair; SEM 72 h both; magnetometry for one sample of unstated condition.
- Magnetometry (p. 13): VSM, DynaCool; M(T) 500 Oe ZFC 2→400 K, FC 400→2 K, 1 K steps; loops 1.8, 2, 10 K to ±5 T; empty holder 187.2 mg.
- Reduction (pp. 13, 21): linear fit of holder M(T) subtracted; 2 K holder loop subtracted from all loops; bins; σ model Eq. S17; M(H) |H| ≥ 200 Oe, weight 1/2.
- Fit (pp. 7, 13, 20–21): weighted least squares; 7 parameters; starts J1 −145 to −160 K, ρ 0.503–0.51, c 0.10–0.15, n 0.65–0.85; bounds 0 ≤ |D1,2| ≤ 80 K.
- Left unstated: which synthesis product was measured; elemental composition; guest or solvent content; thermal analysis; IR; X-ray wavelength; sample environment and holder type; instrument calibration; origin of the abstract's ± 15 and ± 8 K.

## 5. Supplementary material

Supplied in the same PDF (S1–S4). Nothing referred to is missing. Atomic coordinates, data and scripts are not supplied.

## 6. Data and code availability

"Data, fits and parameters extraction are available from authors upon reasonable request."

## 7. Headline claims

1. The compound Fe2NiH12(C8O5)3 proposed by the AI platform was synthesized (abstract, conclusion). Tier 2.
2. Strongly reduced paramagnetic moment; no long-range order or intrinsic hysteresis above 1.8 K (abstract). Tier 2.
3. Joint fit gives J1 = −143 ± 15 K, J2 = −72 ± 8 K (abstract). Tier 2.
4. J2/J1 = 0.503, a frustration crossover (abstract, conclusion). Tier 3.
5. Spin-singlet ground state, triplet ≈ 1.5 K above, not S = 4 (abstract). Tier 3.
6. DM exchange does not improve the fit and |D| < 0.12 K (abstract). Tier 2.
7. Gapped cluster paramagnet (conclusion). Tier 2.
8. Predicted singlet–triplet crossing near 1.1 T (abstract). Tier 2.
9. First magnetic characterization (abstract). Tier 2.
10. The data are reproduced by the exact trimer model (conclusion). Tier 2.
11. AI screening already identifies synthesizable magnetic frameworks (conclusion). Tier 3.

## 8. Open questions

- Q-1 (pp. 3, 16): Do any measured PXRD peaks match the AI-predicted cell?
- Q-2 (p. 3): Is the Fe:Ni ratio or the composition measured anywhere?
- Q-3 (p. 3): Which of the four synthesis products gave the magnetic data?
- Q-4 (p. 11): What accounts for a moment 1.38 times that of the weighed compound?
- Q-5 (p. 6, Fig. 3): Do the 2 K χT values in Table 1 match the plotted data?
- Q-6 (p. 21): Were minima away from ρ ≈ 0.5 searched?
- Q-7 (pp. 8, 21): Is |D| bounded for both relative signs of D1 and D2?
- Q-8 (p. 3, ref 14): Does ref 14 report a stability or magnetism prediction for this compound?
- Q-9 (p. 7): Do the χT residuals in Fig. 3b fit the stated uncertainties?
- Q-10 (p. 3): Is M3O(BDC)3(OH2)2 consistent with three octahedral metals each with a terminal ligand?
- Q-11 (p. 15): The SI author line contains "[Graduate student, TBD]"; is the SI a final version?
- Q-12 (p. 7): The sentence ending "alternatives improves on the fit of Table 2" is incomplete; what was meant?
