# Phase 0: extraction

## 1. Bibliographic header
- Title: Unconventional superconductivity in ScIr2 chiral crystal with a kagome lattice
- Authors: Keqi Xia, Jianzhou Zhao, Igor Plokhikh, Marisa Medarde, Yang Xu, Qingfeng Zhan, Dariusz Jakub Gawryluk, Toni Shiroka, Tian Shang
- arXiv:2607.16689v1 (18 Jul 2026), public. The listing gives journal reference Advanced Materials 38, e74399 (2026), doi:10.1002/adma.74399; the published version was not opened (publisher page answered 403, a browser challenge).
- Notices: none on the arXiv abstract page. The publisher page could not be checked.

## 2. Abstract (verbatim, arXiv listing; matches the PDF)
"Materials with a kagome lattice host exotic quantum phenomena driven by the interplay between band topology, spin-orbit coupling, magnetism, and electronic correlations. While magnetism of kagome materials has been widely investigated, their unconventional superconductivity (SC) remains largely unexplored due to the limited availability of suitable materials. Here, we report evidence of unconventional SC in the ScIr2-xSix family by combining muon-spin spectroscopy measurements with band-structure calculations. The parent ScIr2 undergoes a structural phase transition from a high-T cubic- to a low-T rhombohedral phase, while the Ir kagome layer remains, albeit slightly distorted. Although the structural transition is suppressed by Si substitution, the superconducting pairing of ScIr2-xSix remains well described by a two-gap model. Since at least one of the gaps has nodes, this indicates an unconventional SC. Its unconventional nature can be explained by the distinct flat bands occurring near the Fermi level, leading to strong electronic correlations in the ScIr2-xSix family. Moreover, the low-T phase of ScIr2 exhibits an Ir chiral chain; therefore, it can be classified as a topological chiral crystal. Overall, the unusual properties of the ScIr2-xSix family make it an interesting, albeit rare, system for studying the interplay between unconventional SC, flat bands, and chirality."

## 3. Figures, tables, equations
- Fig. 1 (p. 17): a) Tc(x) (Cp diamonds from Ref. 51; x=0 diamond ≈2.4 K against 1.5-1.8 K for this work's rho, M, muSR; rho point at x=0.18, M and muSR at x=0.25). b) normalised rho; ScIr2 rho(low T)/rho(300 K)≈0.45, doped ≈0.98; weak feature in drho/dT near 190 K. c-e) Fobs/Fcalc at 80 K: ScIr2 Fd-3m RF 10.5%, RwF 39.3%, chi2 19.7; R32 RF 2.2%, RwF 5.48%, chi2 1.02; doped Fd-3m RF 1.31%. f,g) structures.
- Fig. 2 (p. 18): a) normalised chi(T), Tc 1.8 K and 3.3 K, 1 mT. b) Hc2 with GL fits; 0.65(3) T and 4.8(1) T; inset rho(T,H) with rho≈2.3 µΩ cm.
- Fig. 3 (p. 19): TF-30 mT spectra, FFT, 1/lambda^2(T/Tc) (ScIr2: 14 points below Tc, lowest T/Tc≈0.18; doped: 24 points, lowest ≈0.09), diamagnetic shift.
- Fig. 4 (p. 20): Ce/gamma_n T (data from Ref. 51), six model curves.
- Fig. 5 (p. 21): ZF-muSR, 0.3 K vs 2 K (ScIr2) and 4 K (doped).
- Fig. 6 (p. 22): bands, DOS, Fermi surfaces: cubic ScIr2, cubic doped, R32 ScIr2.
- Fig. 7 (p. 23): Ir chain; (001) surface spectral map over kx,ky = ±0.4 1/Å.
- Table 1 (p. 24): lambda0, Delta0, w, reduced chi2 for six models. ScIr2 muSR chi2: s 7.0, p 8.2, d >20, s+s 4.4, s+p 8.0, s+d 5.4; Cp: >20, 6.9, >20, >20, >20, 3.1. Doped muSR: 2.5, 6.1, >20, 3.1, 2.4, 2.4; Cp: >20, 16.0, >20, >20, >20, 2.64.
- Eqs. 1-4 (pp. 9-10): TF signal, ZF Kubo-Toyabe, superfluid density, BCS entropy. Stated in text p. 9: sigma_sc^2/gamma_mu^2 = 0.00371 Phi0^2/lambda_eff^4.

## 4. Methods
- Samples: Experimental Section (p. 9): polycrystalline ScIr2-xSix, x = 0, 0.1, 0.25, arc melted. Results (p. 3): ScIr2 and ScIr1.75Si0.25, the latter renamed ScIr1.82Si0.18. Data shown: x=0 and 0.25/0.18 only; no x=0.1 data in the main text. Conclusion: "ScIr2-xSix family".
- Single-crystal XRD 80-280 K, ~20 µm crystals, Mo Kα, JANA2020. Powder XRD Cu Kα.
- muSR: VMS, PSI; TF 30 mT field cooled; ZF with field compensation; musrfit.
- Cp: taken from Ref. 51; phonons from C/T = gamma_n + beta T^2 + delta T^4. ScIr2: gamma_n 14.8(2), beta 1.6(4), delta 0.03(2); doped: 16.6(1), 0.20(3), 0.016(2) (mJ/mol-K^n).
- DFT: VASP, PBE, SOC, 15^3 mesh, 400 eV; Wannier90.
- Unstated: how Si substitution was modelled; which Tc normalises each T/Tc axis; fit ranges, weights and number of points behind chi2; the Hc2 treatment in the TF analysis; mol definition for gamma_n; refined structural parameters (in the SI); muon statistics.

## 5. Supplementary material
None supplied; no arXiv ancillary files; publisher page refused access. Missing: Figs. S1-S9, Tables S1-S2.

## 6. Data and code availability
"All raw data generated during the current study are available from the corresponding authors upon reasonable request." No code.

## 7. Headline claims
A-03 structural transition (tier 2); A-04 low-T phase noncentrosymmetric (tier 2); A-06 topological chiral crystal (tier 3); C-06 solid evidence for unconventional s+d pairing (tier 3); C-07 at least one gap is nodal (tier 3); C-12 two-gap description in both compounds (tier 2); E-01 flat bands explain the unconventional SC (tier 3).

## 8. Open questions
- Q-1 (p. 3): Was a centrosymmetric rhombohedral model (R-3m) refined against the 80 K data?
- Q-2 (p. 20): Do the borrowed Cp samples have the same Tc and preparation as the muSR samples?
- Q-3 (p. 24): Why do gaps and weights differ between muSR and Cp when the text says they are the same?
- Q-4 (p. 24): How can nested two-gap fits have larger reduced chi2 than the one-gap fit by more than the degrees-of-freedom ratio?
- Q-5 (p. 9): Is the field-independent sigma-lambda relation valid at 30 mT with mu0Hc2 = 0.65 T?
- Q-6 (p. 5): Would an s+s model with unequal gaps fit Ce/T?
- Q-7 (p. 6): Is the 260-275 meV splitting antisymmetric SOC when the centrosymmetric phase shows it too?
- Q-8 (p. 6): DOS of doped cubic and R32 parent are 2.66 and 2.65; how does DOS explain Tc 3.3 vs 1.6 K?
- Q-9 (p. 3): Text says Fig. 1c is R32 and 1d is Fd-3m; caption and figure say the reverse.
- Q-10 (p. 3): Tc of the doped sample is given as 3.2 and 3.3 K; ZF normal state as 4 K in text and 2 K in Fig. 5 for ScIr2.
- No text addressed to a reviewer or AI system was found.
