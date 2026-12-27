# Phase 0: Extraction

## 1. Bibliographic header

- Title: Charge-Transfer Energy Governed by f–d Coulomb Interaction in Rare-Earth Systems
- Authors (as printed): Norimasa Sasabe, Shinji Watanabe, Akira Yasui, Naomi Kawamura, Kojiro Mimura, Takayuki Uozumi, Masaichiro Mizumaki, Hitoshi Sato
- Venue: arXiv preprint, cond-mat.str-el. arXiv:2611.19781v1, submitted 15 Nov 2026 (title page dated November 17, 2026). 7 pages.
- Publicly available: yes. Landing page https://arxiv.org/abs/2611.19781v1 opened in this run: no correction, withdrawal or retraction notice, no journal reference, no ancillary files.
- Scope (batch rule): experimental. The XPS spectra are attributed to ref. [29]. The YbInCu4 HERFD-XAS spectra are attributed to no YbInCu4 source (ref. [44] is a β-YbAlB4 study) and the acknowledgments report SPring-8 experiments, so they are treated as this paper's own measurements. In scope.

## 2. Abstract (verbatim)

"The f–d Coulomb interaction (Ufd) plays a central role in low-energy theories describing valence fluctuations and quantum valence criticality in rare-earth systems. In contrast, core-level spectroscopies have conventionally been analyzed using the phenomenological charge-transfer energy (∆), and the relationship between these two descriptions has remained unclear. Here, we develop a spectroscopic framework demonstrating that the charge-transfer energy contains an f–d Coulomb contribution Ufd nd arising from the d-electron occupation (nd), leading to the charge-transfer energy ∆′. We apply this framework to the prototypical valence-transition compound YbInCu4 and demonstrate, from combined analyses of core-level photoemission and L-edge x-ray absorption spectroscopy, that the observed spectroscopic evolution across the first-order valence transition is consistently interpreted in terms of the variation of ∆′."

The arXiv listing abstract is the same text.

## 3. Figures, tables, equations

- Fig. 1 (p. 2): schematic energy levels of initial state, core-hole final state and 2p→5d final state.
- Eq. (1) (p. 2): ∆(0) = εf + nUff − εL.
- Eqs. (2), (3) (p. 2): Eav(f^n) gets +Ufd nf nd; Eav(f^(n+1)L) gets +Ufd (nf+1) nd.
- Eq. (4) (p. 2): ∆′ = ∆(0) + Ufd nd.
- Fig. 2(a) (p. 3): Yb 3d5/2 XPS, data at 10 K and 75 K [29] with IAM calculations for LT, HT. Yb2+ peak near 1519.6 eV, Yb3+ main near 1526.7 eV. Measured 10 K spectrum lies above the LT calculation between about 1521 and 1525 eV.
- Fig. 2(b) (p. 3): peak shifts vs T and δXPS. Read from the 400 dpi crop (±0.003 eV): Yb2+ shift at 10, 20, 30, 50, 75, 100, 120, 220 K = −0.164, −0.144, −0.145, −0.046, −0.052, −0.022, 0.000, 0.000 eV. Yb3+ shift = +0.011, +0.059, +0.035, −0.002, −0.005, +0.002, +0.003, 0.000 eV. δXPS = 6.981, 7.009, 6.986, 6.850, 6.853, 6.830, 6.809, 6.806 eV. TV dashed line drawn near 46 K (±2 K). No error bars.
- Fig. 2(c) (p. 3): schematic of initial state, pseudogap, EF(LT), EF(HT).
- Fig. 3(a) (p. 4): HERFD-XAS, data at 10 K and 70 K with calculations LT, HT, HT with 0.5 eV EF shift. Resolution 0.68 eV FWHM. Calculated curves lack the edge continuum; the calculated peak near 8964 eV is much stronger than any measured structure there.
- Fig. 3(b) (p. 4): WIEN2k Yb 5d partial DOS, LT and HT, nearly identical; minimum of the pseudogap near +0.5 eV.
- Fig. 3(c) (p. 4): calculated HERFD-XAS for Ufd = 0, 1, 2, 3, 4 eV and 2.8 eV (shaded). No measured spectrum in the panel. The lowest-energy peak moves about +1 eV per eV of Ufd (≈ −19.2 to −15.2, ±0.2); main peaks near −10, −5, +7 do not move.
- Text values: TV = 42 K; nf(LT) − nf(HT) ≈ 0.12 (p. 3); (∆′, Vcf) = (0.6, 0.275) LT, (0.7, 0.24) HT eV (p. 3); valences 2.803 LT, 2.924 HT (p. 3); "abrupt change of approximately 0.15 eV" (p. 3); Ufd ≈ 2.8 eV (p. 4); δ∆ ≈ 0.1 eV, δnd ≈ 0.04 (pp. 4–5).

## 4. Methods

- Samples: not described anywhere (no composition, growth, characterisation, or TV measurement).
- XPS: spectra from [29]; photon energy, resolution and fitting of peak positions for Fig. 2(b) not stated. Convolution: Gaussian 0.3 eV HWHM, Lorentzian 0.3 eV HWHM (Fig. 2 caption).
- HERFD-XAS: 10 K and 70 K; resolution 0.68 eV FWHM (Fig. 3 caption). Beamline, emission line, analyzer, normalisation, self-absorption handling: not stated. SPring-8 proposals listed in acknowledgments.
- IAM: |f14⟩ and |f13 C⟩; rectangular conduction band W = 2 eV, N = 50 states; Ufc = 10.2 eV (3d); Vcf reduced to 80% with core hole; full multiplets, HFS, Slater integrals at 80%; convolution for XAS Gaussian 0.3, Lorentzian 0.5 eV HWHM.
- DFT: WIEN2k Yb 5d partial DOS; structures I-4m2 (LT) and F-43m (HT) after [45].
- Unstated: position of the conduction band relative to EF; how Vcf is normalised; values of ∆(0); core-hole potential for the 2p hole; Coulomb interaction between core hole and 5d; how the 5d DOS enters the XAS calculation; DFT functional, k-mesh, treatment of 4f states, lattice parameters; fit criterion and uncertainties of ∆′, Vcf, Ufd.

## 5. Supplementary material

None supplied, none referred to.

## 6. Data and code availability

No statement.

## 7. Headline claims

1. The charge-transfer energy contains an f–d Coulomb term Ufd nd, ∆′ = ∆(0) + Ufd nd (abstract, p. 2, p. 5). Tier 1.
2. This framework is new and links core-level spectroscopy to the low-energy f-level parameter of FKM/EPAM (p. 1–2, 5). Tier 2.
3. The spectroscopic evolution of YbInCu4 across the transition is consistently interpreted by the variation of ∆′ (abstract, p. 5). Tier 2.
4. IAM with the stated parameters reproduces the XPS evolution including the Yb2+ shift (p. 3). Tier 2.
5. HERFD-XAS analysis yields Ufd ≈ 2.8 eV (p. 4, 5). Tier 2.
6. δ∆′ ≈ 0.1 eV, consistent with HERFD-XAS (p. 4). Tier 2.
7. δnd ≈ 0.04 (p. 4). Tier 2.
8. The evolution of ∆′ is governed by changes in 5d occupation associated with the pseudogap (p. 3, 5). Tier 3.

## 8. Open questions

- Q-1: Is the Yb2+ step across TV really about 0.15 eV? Fig. 2(b) shows about 0.10 eV between 30 and 50 K (p. 3).
- Q-2: What is the uncertainty of the peak positions, given that the Yb3+ position varies by 0.05 eV among 10, 20 and 30 K (p. 3)?
- Q-3: How is Ufd fitted when Fig. 3(c) shows no measured spectrum (p. 4)?
- Q-4: What 2p core-hole potential was used, and is Ufd separable from it (p. 4)?
- Q-5: How much of the calculated Yb2+ shift comes from Vcf rather than ∆′ (pp. 3, 5)?
- Q-6: Where does the statement that the HERFD-XAS analysis is consistent with δ∆ ≈ 0.1 eV come from, when ∆′ for XAS was taken from XPS (p. 4)?
- Q-7: Do the quoted valences agree with those of [29], from whose spectra they are extracted (p. 3)?
- Q-8: Is [44] a source for YbInCu4 HERFD-XAS (p. 3)?
- Q-9: Is the LT phase I-4m2, as [45] is said to show (p. 4)?
- Q-10: How is ∆′ different from the Hartree-renormalised f level already used in the extended periodic Anderson model [6–8] (p. 2)?
- Q-11: Had Ufd not been treated in the initial state of impurity-model analyses before (p. 1)?
- Q-12: Does TV = 42 K match the dashed line in Fig. 2(b) (p. 3)?
