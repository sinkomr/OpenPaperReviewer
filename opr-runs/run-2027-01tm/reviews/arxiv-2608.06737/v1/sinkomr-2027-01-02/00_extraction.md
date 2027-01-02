# Phase 0: Extraction

## 1. Bibliographic header

- **Title:** Giant-exchange-driven Vectorial Control of a Minimal Topological Magnet in Eu3In2As4
- **Authors (as printed):** Haonan Chen, Xunkai Duan, Guangyi Wang, Yuhan Du, Huayao Li, Jiayu Wang, Wenbin Wu, Zixuan Xu, Yingchao Xia, Jiaming Gu, Pengliang Leng, Lin Miao, Fengfeng Zhu, Xiang Yuan, Tong Zhou, Cheng Zhang
- **Server:** arXiv (cond-mat.mtrl-sci), arXiv:2608.06737v1, submitted 7 Aug 2026; 26 pages, 5 figures. Publicly available.
- **Journal reference on the listing:** Advanced Materials (2026): e74504, doi:10.1002/adma.74504. The arXiv v1 is what is reviewed here.
- **Notices:** arXiv abstract page: none, no ancillary files. Crossref record of the published article: no update, correction or retraction listed. The publisher's page returned HTTP 403, so the published text and its supporting information were not seen.

## 2. Abstract (verbatim; listing and PDF agree)

The interplay between magnetism and band topology provides a route to controlling quantum states of matter, yet its realization in materials is often constrained by weak exchange coupling and complex electronic structures. Here, a giant exchange coupling is identified in the newly predicted topological magnet Eu3In2As4, giving rise to magnetization-dependent band shifts of up to 300 meV. Together with its intrinsically soft magnetic response, this strong coupling enables systematic tuning of topological phases by both the magnitude and orientation of applied magnetic fields. The magneto-topological phase diagram is mapped out in which an antiferromagnetic topological insulator ground state evolves, under modest fields, into a proposed intermediate 2/3-ferrimagnetic phase, and further into fully polarized ferromagnetic states predicted to host either Weyl or nodal-ring semimetals. Notably, the Weyl phase corresponds to a minimal model hosting a single pair of Weyl nodes. Quantum oscillations, anomalous Hall transport and magneto-infrared spectroscopy consistently reveal exchange-driven band reconstruction across these transitions. Rotation of the magnetization theoretically provides an efficient means to tune the momentum-space positions and separations of the Weyl nodes. These results establish Eu3In2As4 as a model system for exploring how strong exchange coupling can be used to control topological band structures with minimal complexity.

## 3. Figures, tables, equations

- **Fig. 1 (p. 22).** a structure; b C-type AFMa; c chi(T) at 50 Oe, TN ~ 4.5 K; d M(H) at 1.8 K; e chi(T) vs field; f M(H,T) for H//a; g H-T phase diagram; h DFT bands AFMa, 2/3-FiMa, FMa.
  - Fig. 1d, H//a, read from a 600 dpi render by tracing the curve (+-0.15 uB): M = 4.2 uB at 0.32 T, 4.9 at 0.40 T, 5.2 at 0.45 T, 5.5 at 0.50 T, 5.7 at 0.53 T, 7.0 at 2.0 T.
  - Fig. 1g: Hs1 ~ 0.32 T, Hc2 ~ 0.55-0.42 T, Hs2 ~ 0.70-0.39 T; FM-PM line from Hp at 4, 5, 6 K.
- **Fig. 2 (p. 23).** a Faraday (H//a), labelled "H // E"; b Voigt (H//c), "H ⊥ E"; c, d derivative maps; e, f energies of T_alpha, T_beta, T_gamma with fits 644-15.5M, 644+45.5M, 1178-13M (Faraday) and 644-19M, 644+51M, 1178-17.5M (Voigt), energies in meV; g level scheme (T_alpha: LB up to MB up; T_beta: LB up to MB down; T_gamma: LB up to UB up).
  - T_beta from Fig. 2e, f (+-20 meV): ~655 meV at the lowest field, ~940 (Faraday) and ~955 (Voigt) at 3 T, ~985 and ~1000 at 12 T. T_alpha at 12 T ~525 / ~505.
- **Fig. 3 (p. 24).** rho_xx(H, theta) at 2 K, I//c; MR and M/Ms on three axes; AMR. Fig. 3a: rho_xx(0) ~ 288 uOhm cm, minimum ~268, ~390 at 2 T. Fig. 3e: AMR max ~21 % near 0.27 T at 2 K.
- **Fig. 4 (p. 25).** a rho_xx to 12 T, inset rho_yx; b SdH; c F(theta) = 123.5-125 T, errors ~0.7 T; d calculated Fermi surfaces at E-EF = 0.155 eV; e, f Weyl nodes (kx = +-0.018 1/Å for M//a, ky = +-0.025 for M//b, +-0.003); g sigma_AHE(H); h sigma at 7 T with cos fit.
  - Fig. 4g, 0 deg curve (+-5 Ohm^-1 cm^-1): |sigma| ~40 at 1.2 T, ~28 at 5 T, ~48 at 12 T.
- **Fig. 5 (p. 26).** a compilation of Delta E / Delta B vs Delta E; Eu3In2As4 points at ~(230, 161) and ~(245, 162) (meV, meV/T), +-10; b schematic.
- **Eq. 1** H_ex = -2 J_ex sum s_i . S_i; **Eq. 2** E_ex = -J_ex S M/Msat, called "band splitting energy", branch shift E_ex/2; **Eq. 3** Delta E = -(1/2) J_eff S M/Msat.
- **Values in text:** n_e = 2.1e19 cm^-3, mu = 1015.1 cm^2/Vs (p. 8); F ~ 124 T, S_F = 1.18 nm^-2 (p. 8); sigma_AHE -28.62 measured, ~-10 calculated Ohm^-1 cm^-1 (p. 9); F rises ~15 % from 2 to 20 K (p. 10); Msat ~ 7 uB/Eu (p. 4); MB splitting ~500 meV at 12 T (p. 6).

## 4. Methods

- Samples: flux-grown Eu3In2As4 crystals (Eu:In:As:Sn = 3:15:4.2:15); needle-shaped, polished for transport; (100) surface for optics. Neither the abstract, results nor conclusions give a sample list or count.
- MPMS3 VSM (+-7 T); transport in a 12 T magnet, six-wire Hall, 17.777 Hz lock-in; magneto-reflectivity at ~6 K to 12 T, InSb detector; VASP PBE + U (Ueff = 7 eV), SOC, 8x4x12 k-mesh, Wannier90, WannierTools.
- Left unstated: number of crystals measured; whether the same crystal was used across techniques; sample dimensions and geometric-factor uncertainty; demagnetization correction; SdH background polynomial order; Landau-index convention; how IR peak energies were extracted; polarization of the IR beam; Hall fit range.

## 5. Supplementary material

Not supplied (arXiv has no ancillary files; publisher page refused, HTTP 403). Referred to: Notes S1, S2, S3, S8, S9; Figures S5-S8, S11-S19, S21, S25, S26, S29; Tables S3-S5. Headline claims resting partly on it: phase diagram (S6, S7), Weyl trajectories (S18, S19). Nobody could be asked to supply it (automated run).

## 6. Data and code availability

"available from the corresponding author upon reasonable request"; no code statement.

## 7. Headline claims

1. Giant exchange coupling identified (abstract) - tier 2.
2. Magnetization-dependent band shifts up to 300 meV (abstract) - tier 2.
3. Intrinsically soft magnetic response (abstract; ~1 T) - tier 1.
4. Strong coupling enables tuning of topological phases by field magnitude and orientation (abstract, title) - tier 3.
5. AFM topological insulator ground state (abstract) - tier 2.
6. Proposed intermediate 2/3-ferrimagnetic phase (abstract, conclusions) - tier 2.
7. FM states predicted to host a single-Weyl-pair or nodal-ring semimetal (abstract) - tier 2.
8. SdH, AHE and magneto-IR consistently reveal exchange-driven band reconstruction across the transitions (abstract) - tier 2.
9. Rotation of magnetization theoretically tunes the Weyl nodes (abstract) - tier 2.
10. Eu3In2As4 is newly predicted / introduced here as a model system (abstract, introduction) - tier 2.

## 8. Open questions

- Q-1: Does M(H) show a 2/3 plateau in the "FiM" window? (pp. 4, 22)
- Q-2: Does the Hall density agree with the SdH Fermi-surface volume? (p. 8)
- Q-3: Does sigma_AHE saturate? (pp. 9, 25)
- Q-4: Is T_beta, a spin-flip arrow in Fig. 2g, electric-dipole allowed? (pp. 6, 23)
- Q-5: Do three intercepts of 644, 644 and 1178 meV show "near-identical extrapolation"? (p. 6)
- Q-6: Fig. 2 shows monotonic curves; what is "distinctly non-monotonic"? (p. 5)
- Q-7: Faraday geometry labelled "H // E"? (p. 23)
- Q-8: An InSb detector and a feature at 600-800 cm^-1? (pp. 6, 13)
- Q-9: Is Eq. 2 the splitting or the one-branch shift? (p. 6)
- Q-10: What does ref. [94], cited for growth only, already report? (p. 12)
- Q-11: Fig. 5a plots ~230-245 meV while the text says ~300 meV? (pp. 10, 26)
- Q-12: How many samples, and which? (p. 12)
- No text addressed to a reviewer or an AI system was found.
