# Phase 0: Extraction

## 1. Bibliographic header

- Title: Defect-induced optical magnons and local magnetic correlations in MnSb2Te4
- Authors as printed: Dhurba R. Jaishi, Bing Li, Tianxiong Han, S. X. M. Riberolles, D. M. Pajerowski, Jiaqiang Yan, R. J. McQueeney
- Server: arXiv:2608.12505v1 [cond-mat.str-el], submitted 12 Aug 2026 (PDF dated August 14, 2026). Publicly available. 9 pages.
- Landing page https://arxiv.org/abs/2608.12505v1: only v1 listed; no withdrawal, correction or journal reference seen; no ancillary files listed.
- Scope check: the paper reports new inelastic neutron scattering (INS) measurements, so it is in scope.

## 2. Abstract (verbatim)

"Magnetic defect engineering offers a route to manipulate and control magnetic and electronic states in quantum materials. In the Mn(Bi,Sb)2Te4 family of topological magnetic insulators, Sb substitution facilitates site mixing between Mn and Sb atoms that affects magnetic order and band topology. Here we directly probe these defect-induced magnetic interactions using inelastic neutron scattering on single crystals of MnSb2Te4. We find that antisite mixing generates inequivalent and disordered magnetic sublattices where strong defect-induced antiferromagnetic coupling produces an optical magnon with a large gap. Semi-classical spin-dynamics simulations accurately capture magnetic excitations in the ordered and paramagnetic states and identify that linear Mn-Te-Mn bonds mediate coupling to antisite magnetic defects."

The arXiv listing's abstract is the same text.

## 3. Figures, tables and equations

- Fig. 1 (p.2): (a,b) constant-energy maps near 2 meV (ΔE = ±0.5), strong at L ≈ 5.5, weak at L ≈ 11. (c,d) dispersions, caption L = [9,12]; (e,f) caption L = [3,9]. The extra weight at 1.5–2.5 meV near zero in-plane Q is seen in (e,f), not in (c,d) (read from the 300 dpi crop). (g,h) LLD at 2 K: low-energy ridge turns over near |K| ≈ 0.12 at ≈ 0.7 ± 0.1 meV; weak weight near 1.4 meV at zero Q. (i,j) MBT: gap ≈ 0.6 meV, top ≈ 2.8–3.4 meV. (k) Brillouin zone. (l) magnetic structure and J0, J', Jc. A sharp line at ≈ 2.5 meV is called spurious.
- Fig. 2 (p.3): (0,0,L) data at 2 K (a) and 30 K (c), LLD (b, d). (a) has maxima near L ≈ 5 and 7.5 below 0.6 meV; (b) is nearly flat in L at low energy with a weak band near 1.3–1.5 meV. (d) is narrower in L than (c).
- Fig. 3 (p.4): 30 K. (a) data, (c) LLD along (-K,K,0); (b) constant energy 1 meV map, maxima at (0, ±5.5); (d) LLD.
- Fig. 4 (p.5): (a,b) data with fitted peak centres (optic points ≈ 1.75–1.85 meV at Γ, acoustic points down to 0.1–0.3 meV); (c,d) LSWT curves: E1 acoustic, E2 optic (≈ 1.87 meV at Γ), E3 flat ≈ 3.3 meV.
- Fig. A1 (p.6): LLD order parameter vanishes near 12 ± 1 K; measured Bragg intensity (reproduced from Ref. [27]) vanishes near 19 ± 1 K.
- Fig. A2 (p.7): calculated dimer structure factors, (a) nearest-neighbour, (b) next-nearest-neighbour bond, 30 K, 1 meV.
- Eq. 1 (p.4): spin Hamiltonian with J0, Jc, J', D. Eq. 2 (p.5): stochastic Landau-Lifshitz. Eqs. C1–C3 (pp.7): tri-layer LSWT.

Values in the text:
- p.2: TN = 19 K; τ = (0,0,3/2); a = 4.2543(1) Å, c = 40.899(2) Å; composition (Mn0.588(2)Sb0.412(2))(Sb0.871(2)Mn0.129(2))2Te4, "about 13% MnSb".
- p.3: d = c/L- ≈ 3.7 Å; Hc ≈ 0.2; peff ≈ (2Hc)^2 = 0.16; Δ' ≈ 1.5 meV; Msat ≈ 1.5 μB; J' ≈ 0.7 meV.
- p.5: J0 = -0.075(1) meV, J' = 0.75(3) meV; SMn ≈ 1.47, SSb ≈ 0.32; A/A0 = (3p^2 + 8pq|J'/J0|)/6(p - 2q) ≈ 3.6; data "A/A0 ≈ 3". LLD: 40×40×4 cells, 1-p = 0.42, q = 0.13, J' = "10×J0", Jc = 0.002 meV, D = -0.002 meV, 24 samples.
- p.8: Δ' ≈ 1.9 meV.

## 4. Methods

- Samples: p.1–2, "single-crystal samples of nominal MnSb2Te4" grown from Sb-Te flux; AFM ground state, TN = 19 K. p.2, "Refinement of neutron diffraction data finds significant Mn-Sb site mixing for the AFM sample" [27]. p.2, "co-aligned single-crystal samples with a total mass of 503.7 mg". Abstract and conclusions say "single crystals of MnSb2Te4" / "of the A-type AFM MST". One composition throughout; all INS figures show this one co-aligned sample set. MBT panels are earlier data [40].
- INS: CNCS at SNS, Ei = 3.32 meV, 2 K and 30 K, two orientations, (H,H,L) and (-K,K,L) planes; sample rotated about vertical axis.
- Analysis: constant-Q cuts fitted with a Gaussian; peak centres fitted to the tri-layer LSWT model with D = Jc = 0.
- Simulations: Sunny.jl stochastic LLD.

Left unstated: number of crystals and mosaic; whether the INS crystals are from the batch refined in [27]; energy resolution at Ei = 3.32 meV; background subtraction or empty-can run; absorption or normalization corrections; intensity normalization between data and simulation; spin length, energy broadening and temperature rescaling used in LLD; which line cuts, their widths, and fit quality; how A/A0 ≈ 3 was estimated.

## 5. Supplementary material

None supplied; none referred to. Appendices A–C are in the paper.

## 6. Data and code availability

"The data that support the findings of this article are openly available here [49]"; Ref. [49] ends "[Link Here]". No code statement.

## 7. Headline claims

| # | Claim | Location | Tier |
|---|---|---|---|
| H1 | Antisite mixing generates inequivalent, disordered magnetic sublattices | Abstract; Concl. | 2 |
| H2 | An optical magnon with a large gap is observed | Abstract; Sec. III.A; Concl. | 2 |
| H3 | Defect-to-layer coupling is strongly AFM, nearly ten times the intrinsic FM exchange | Abstract; Concl. | 2 |
| H4 | Correlations persist above TN | Sec. III.B; title | 1 |
| H5 | Linear Mn-Te-Mn bonds mediate the coupling | Abstract; Concl. | 2 |
| H6 | LLD accurately captures excitations in ordered and paramagnetic states | Abstract | 2 |
| H7 | Defects form a second magnetic subsystem that changes the Hamiltonian | Concl. | 2 |

## 8. Open questions

- Q-1 (p.3): Do Fig. 1(c,d) and (e,f) match the L values the text assigns to them?
- Q-2 (p.3, p.8): Is Δ' 1.5 or 1.9 meV?
- Q-3 (p.5): Does the A/A0 formula give 1 for p = 1, q = 0?
- Q-4 (p.5): How was the experimental A/A0 ≈ 3 obtained?
- Q-5 (p.6, Fig. A1): Is the simulated TN "comparable" with 19 K?
- Q-6 (Fig. 1g,h): Do the LLD dispersions follow the data?
- Q-7 (p.5): Is 1 - p ≈ 3q "pure antisite mixing"?
- Q-8 (p.3): Is the gap the field on the minority spin or the net exchange field?
- Q-9 (p.4): Does the Q map exclude other bond vectors, and does it show isolated dimers?
- Q-10 (p.5): Is J' = 10×J0 with J0 < 0 the intended sign?
- Q-11 (p.6, p.9): Is the data link a placeholder?
- Q-12 (p.3): What justifies peff = (2Hc)^2?
- Q-13 (p.3): Is "MBT much less stiff" borne out by Fig. 1?
- Q-14 (p.4): Is the dimer factor cos(Q·R) or 1 - cos(Q·R)?

No text addressed to reviewers or AI systems was found.
