# Phase 0: Extraction

## Bibliographic header

- Title: Domain Formation across a Para-Ferromagnetic Quantum Phase Transition
- Authors as printed: Giacomo Guarda, Elena Poli, Diego Andreoni, Killian Guerrero, Franco Dalfovo, Alessio Recati, Gabriele Ferrari, Alessandro Zenesini, Giacomo Lamporesi
- Server and identifier: arXiv:2612.07724v1 [cond-mat.quant-gas], 4 Dec 2026; CC BY 4.0; publicly available; 7 pages, 4 figures
- Scope check: experimental paper with new measurements (Figs 2, 3a-b, 4a). In scope.
- Notices: the arXiv abstract page (fetched 2026-12-26) shows no withdrawal or correction, no journal reference, no ancillary files, and only v1. The listing abstract was obtained only as a paraphrase by the fetch tool; it matches the PDF abstract in content, and a verbatim comparison was not made.

## Abstract (verbatim from the PDF)

"As a system dynamically passes through the critical point of a second-order phase transition, spatial domains characterized by different values of the order parameter may form. Here, we experimentally investigate the para- to ferromagnetic quantum phase transition in an elongated flat atomic superfluid spin mixture driven by an interconversion term. We perform linear ramps on the coupling strength across the critical point with different speeds and measure the resulting domain wall density. Our experiment provides a comprehensive description of domain formation covering both slow quenches, where the Kibble–Zurek scaling applies, and fast quenches, where dynamical instabilities dominate, leading to saturation of the domain density. The agreement with Gross-Pitaevskii simulations supports the observations and confirms that coherently coupled atomic mixtures are powerful platforms for the study of non-equilibrium phenomena and phase transitions."

## Figures, tables, equations

- Eq. (1), p.1: mean-field energy density in Z, Ω, δeff.
- Fig. 1, p.2: theory. (a) Z_min vs Ω/Ωc; (b) spectrum at Ω=0.5Ωc; (c) spectrum at Z=0, Ω not stated, imaginary part peaks at kξs≈0.7; (d) Egap and Ed for τq=0.5 and 32 ms at Ωc/2π=1 kHz.
- Fig. 2, p.3: patterns at τq≈0.25, 8, 64 ms; 1D simulation and three experimental images each; lowest row Z(x). The plotted Z(x) reaches about +1.3 and −1.35 (±0.05, read from the 300 dpi crop) in the 8 and 64 ms columns.
- Fig. 3, p.4: Z(x,t) and Z_rms(t), experiment (a,b) and simulation (c,d). Experimental slow-ramp Z_rms reaches 1.16 and is 1.04–1.13 after the ramp (vector coordinates of the markers, axis 0 and 1 ticks; ±0.01). Error bars: "statistical averages over around 10 repetitions".
- Fig. 4, p.4: n_d vs τq, log-log. Values below are computed from the vector coordinates of the markers in the PDF (precision about 1 %).
  - Experiment (21 points): τq (ms), n_d (µm⁻¹): 0.113, 0.130; 0.216, 0.131; 0.304, 0.137; 0.447, 0.128; 0.642, 0.123; 0.859, 0.116; 1.28, 0.108; 1.49, 0.093; 1.78, 0.057; 2.36, 0.036; 2.91, 0.038; 3.56, 0.027; 4.85, 0.026; 6.99, 0.022; 9.68, 0.017; 14.1, 0.016; 19.6, 0.015; 28.5, 0.012; 37.6, 0.0107; 52.6, 0.0114; 97.3, 0.0095. Drawn fit line spans 3.56–97 ms, slope −0.367.
  - Simulation (24 points): 0.094–0.47, about 0.25; 0.563, 0.233; 0.656, 0.227; 0.75, 0.220; 0.844, 0.209; 0.937, 0.191; 1.17, 0.148; 1.41, 0.123; 1.64, 0.101; 1.87, 0.083; 3.75, 0.063; 7.5, 0.050; 15, 0.039; 30, 0.032; 60, 0.028; 120, 0.023. Drawn fit line starts at 1.87 ms, slope −0.322.
  - Caption: "Each point is obtained by averaging over about 100 realizations."
- Eq. (2), p.6: DMD feedback update.

Text values: L≈300 µm; a↓↓=54.5 a0, a↑↑=a↑↓=64.3 a0 (p.1); Ω initial 2π×1.6 kHz ≈2Ωc (p.2); tw=10 ms (p.3); α_exp=0.37(3), α_sim=0.34(2) for τq ≳ 2 ms (p.3); crossover τq ~ 2π/Ωc (p.4); ωr/2π=2 kHz, imaging resolution 1 µm (p.6); Ωc=2π×750(50) Hz, B_res variation ~10 µG, atom-number fluctuations ≲10 % (p.7).

## Methods (as stated)

- Sample: 23Na BEC, |1,−1⟩ and |2,−2⟩, quasi-1D box 300 µm (DMD-flattened), ωr/2π=2 kHz.
- Preparation: |↓⟩, microwave ramp to Ω=2π×1.6 kHz, detuning sweep to δeff=0 (p.7).
- Quench: Ω(t)=Ωc(1−t/τq), t∈[−τq,τq].
- Imaging: in-situ phase-contrast; 2D signal integrated transversely to Z(x).
- Defect count: peaks in dZ/dx above a threshold, after tw=10 ms.
- Post-selection: shots with |δeff| below a set threshold.
- Ωc calibration: oscillating to self-trapped transition from |↓⟩ (theory at Ωc/2).
- Sample sizes: "about 100" realizations per Fig. 4 point; about 10 for Fig. 3 Z_rms; 8 per DMD feedback step.
- Simulation: two coupled 1D GP equations, white-noise seeding, box 300 µm.
- Sample list: one system throughout.
- Unstated: DW threshold value; post-selection threshold and fraction rejected; PCI-to-Z calibration and normalization; density and atom number; simulation n0, noise amplitude, number of realizations and DW criterion; fit range actually used, weighting; the k-window around k* for the green curves.

## Supplementary material

None supplied and none referred to. The End Matter is part of the PDF.

## Data and code availability

No statement. An AI-use note says ChatGPT assisted with experimental analysis and figure code (p.5).

## Headline claims

1. DW density measured against linear ramp speed (B-01), tier 1.
2. Slower ramps give larger domains (B-05), tier 1.
3. Fast ramps: n_d nearly independent of τq (C-01), tier 2.
4. Slow ramps: power-law scaling agreeing with KZ (C-02), tier 2.
5. α_exp=0.37(3) (C-03), tier 2.
6. Experiment and simulation behave the same (C-06), tier 2.
7. Agreement with GP supports the observations (C-07), tier 2.
8. Dynamical instabilities dominate fast quenches and cause saturation (D-01), tier 2.
9. Coherently coupled mixtures are powerful platforms (E-03), tier 1.

## Open questions

- Q-1: Can |Z_rms| exceed 1 and Z reach ±1.35 given Z=(n↑−n↓)/n? (Figs 2, 3, pp.3-4)
- Q-2: Which τq window gives α_exp=0.37(3), and how much does α move with the window? (p.3, Fig. 4a)
- Q-3: Do the plotted simulation points give α=0.34(2)? (Fig. 4b)
- Q-4: Why do n_d values differ between experiment and simulation by factors of about 2? (Fig. 4)
- Q-5: Where is the energy-balance check? (p.4)
- Q-6: Is n_d steady at tw=10 ms? (p.3, Fig. 3a)
- Q-7: What is the DW threshold, and does the plateau depend on it? (p.3)
- Q-8: What is the δeff post-selection threshold and rejected fraction? (p.7)
- Q-9: At what Ω is Fig. 1(c) computed? (p.2)
- Q-10: How is the Fig. 3 instability contribution extracted? (p.3)
