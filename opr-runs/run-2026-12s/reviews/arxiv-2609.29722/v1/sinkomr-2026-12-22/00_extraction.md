# Extraction: arXiv:2609.29722v1

## Bibliographic header

- Title: Cavity–waveguide coupling in phononic crystals
- Authors as printed: Jakub Rosiński, Benjamin Mayer, Hubert J. Krenner, Paweł Machnikowski
- Server: arXiv (cond-mat.mes-hall; physics.app-ph), arXiv:2609.29722v1, dated September 28, 2026 in the PDF; 16 pages, 12 figures
- Publicly available: yes (https://arxiv.org/abs/2609.29722v1)
- Notices: none found on the arXiv listing (only v1; no withdrawal; no ancillary files).

## Abstract (verbatim, from the arXiv listing)

Phononic crystal platforms provide a promising route toward scalable on-chip quantum networks, where mechanical excitations mediate interactions between solid-state qubits. A key building block of such architectures is the cavity-waveguide system, in which localized mechanical modes couple to propagating phononic modes. However, a quantitative understanding of the mechanisms governing this coupling remains incomplete. In this work, we investigate the interaction between localized modes of snowflake-type phononic crystal cavities and a phononic crystal waveguide using finite-element simulations and experimental measurements. We show that the coupling strength is primarily governed by the spatial overlap between the displacement fields of the corresponding isolated cavity and waveguide modes. After accounting for the effective-mass dependence of the normalized cavity displacement amplitude, we establish a strong correlation between the spatial overlap and the interaction strength across a wide range of mode combinations. Deviations from this leading-order behavior are associated with Bloch-phase effects, variations in waveguide group velocity, and intrinsic hybridization of waveguide modes. Furthermore, we provide experimental evidence for cavity-waveguide coupling in a GaAs phononic crystal membrane by observing a clear resonance in the spectral broadening of the photoluminescence emission from an embedded quantum dot, which serves as a local probe of the mechanical field. The observed resonance at approximately 398 MHz is in good agreement with the corresponding cavity resonance near 395 MHz predicted by finite-element simulations. Our results identify spatial mode overlap as a leading-order design parameter for cavity-waveguide coupling and provide practical guidelines for controlling interactions between localized and propagating modes in phononic crystal structures.

## Figures, tables, equations

- Fig. 1 (p. 3): (a) L0, L1, L2 cavity designs; (b) mirror planes; (c) W1m waveguide, M1–M3 positions, yellow islands = overlap region V_OR (drawn for M1).
- Fig. 2 (p. 5): (a) localized mode frequencies: L2 lists 23, L1 lists 13 (SSS 3, SSA 1, SAS 1, SAA 2, ASS 3, ASA 1, AAS 1, AAA 1), L0 lists 7; (b) waveguide dispersion; (c) group velocity, SS up to ≈4.5 km/s.
- Fig. 3 (p. 5): AAS anticrossings, 2g = 2.164 MHz (AA) and 1.069 MHz (AS).
- Table I (p. 5): 16 anticrossings of L0: cavity mode, waveguide mode, k, folded k, v_g, 2g, η. AAS: AS 1.067 MHz/η 1.058, AA 2.164/2.057. AAA: AS 1.792/0.717, AA 5.488/1.775. SAA–SA: 3.527/0.357 (k 0.063, v_g 1425), 1.286/0.247 (k 0.579, v_g 2839). ASS–AS: 0.042/0.536, 0.111/0.282. ASA: 1.775/6.279, 1.547/5.129, 0.947/2.171. The table does not name the separation (values agree with M1 in Fig. 6).
- Fig. 4 (p. 6): 2g vs η√m_eff, 13 anticrossings (ASA excluded); r = 0.93 (σz symmetric, 6 points), 0.99 (antisymmetric, 7 points).
- Fig. 5 (p. 7): two AS branches and |u| maps; panel labels k = 0.2, 0.33, 0.46; caption says 0.1, 0.25, 0.4.
- Table II, Fig. 6 (p. 7): fits 2g(d) = A exp(−d/aλ) over d/a ≈ 1.30, 2.17, 3.03. AAS: A = 1.27e4 MHz, λ = 0.1497; SSA: 98.82, 0.4458. Read from Fig. 6(a): AAS marker at d/a ≈ 3.03 is 1.5e-3 MHz (±0.3e-3); the AAS fit line there is 2e-5 MHz.
- Fig. 7 (p. 7): L1 spectra; (b) SSS anticrossing, 2g = 22.050 MHz.
- Fig. 8 (p. 9): (a) waveguide dispersion of the fabricated design; (b) SEM and simulated volumetric strain of the cavity mode "at approximately 395 MHz"; (c) QD emission vs SAW frequency, 390–405 MHz; (d) ΔE(f) with Lorentzian fit, Q = 620, T = 8 K; peak 397.7 ± 0.3 MHz (read), off-resonance level ≈0.035 ± 0.005 meV (read). The caption ends mid-sentence.
- Fig. 9 (p. 9): FEM, SSS cavity mode near 394.4 MHz; 2g = 0.209 MHz (SS), 0.075 MHz (SA).
- Figs. 10, 11 (pp. 12–13): |u| and Re(u) of the seven L0 modes; ASA (g) spread over the lattice.
- Table III (p. 11): m_eff 16.8–169.1 fg; x_zpf 3.9–13.5 fm.
- Fig. 12 (p. 14): (a) SEM with PhC and waveguide QD positions; (b) dispersion; (c) PhC QD, 325–450 MHz; (d) waveguide QD. In (d) broad modulation is visible below ≈360 MHz as well as inside the gap.
- Eq. (1) 2g = f+ − f−; Eq. (2) η = |∫_VOR ũcav·ũ*wg dV|; Eqs. (3),(4) energy normalization and m_eff; Eqs. (5),(6) phase decomposition; Eq. (7) DOS ∝ 1/|v_g|.

## Methods

- Simulation (pp. 2–3, 11): FEM eigenfrequencies; (001) GaAs plate; "parameter values are the same as those used in Ref. [43]"; W1m with Δ = √3a/4; isolated-cavity supercell 11a × 10a√3/2, periodic; waveguide cell a × 10a√3/2; coupled supercell 11a long with Bloch k_x; cubic-spline interpolation (s = 0) of branches, minimum separation.
- Experiment (pp. 8, 11, 14): MBE heterostructure, InGaAs QDs at membrane mid-plane; d = 220 nm, a = 4 µm, r = 1800 nm, w = 600 nm; L2 cavity, M2 separation; chirped split-52 IDT 300–550 MHz; SG382 + ZHL-2010+; 27 dBm (cavity), 25 dBm (PhC, waveguide); 2 µs pulses every 20 µs; 0.25 MHz steps; 8 K; 660 nm, 90 ps, 80 MHz pulsed laser; 0.5 m spectrometer, Si CCD.
- Samples: abstract "a GaAs phononic crystal membrane ... an embedded quantum dot"; methods "For each measurement, an individual QD was selected"; results/conclusion one cavity–waveguide device; figures show three QD positions (cavity, PhC, waveguide). One device, one QD per position.
- Left unstated: numerical a, r, w, h of the simulated structure; FEM mesh, solver tolerance and convergence; elastic constants and in-plane crystal orientation; piezoelectricity on/off; whether the laser is synchronized to the SAW pulses; the line-shape formula and fixed linewidth used to get ΔE; uncertainty on f_res and Q; number of QDs and devices measured; simulated cavity-mode list of the fabricated design; software.

## Supplementary material

None referred to; appendices A–F are in the PDF.

## Data and code availability

No statement.

## Headline claims

1. Coupling strength is primarily governed by spatial overlap (abstract; tier 2).
2. After the m_eff rescaling, overlap and coupling strength correlate strongly (abstract, Sec. III.B; tier 2).
3. Experimental evidence for cavity–waveguide coupling (abstract; tier 2).
4. Resonance in QD linewidth broadening near 398 MHz (abstract; tier 1).
5. Good agreement with the simulated cavity resonance near 395 MHz (abstract; tier 1).
6. Overlap is a leading-order design parameter giving practical guidelines (abstract, Sec. V; tier 2).

## Open questions

- Q-1: Does the correlation of Fig. 4 survive inclusion of the ASA anticrossings, and what rule excludes ASA but keeps AAA and SSS? (p. 6, 11)
- Q-2: Does the AAS point at M3 lie on the plotted exponential? (p. 7)
- Q-3: Is L1 mode count 13 or 14? (pp. 4, 5)
- Q-4: Is the phase difference between adjacent islands at k = 0.579 π/a really near π? (p. 6)
- Q-5: Which k values are shown in Fig. 5(b)? (p. 7)
- Q-6: Is ΔE a modulation amplitude or a fitted linewidth, and what sets its off-resonance value? (pp. 9, 14)
- Q-7: How much of the measured width is the 2 µs pulse bandwidth? (p. 11)
- Q-8: Is the simulated 2g large enough to affect the measured resonance? (p. 9)
- Q-9: Are other cavity modes of the fabricated L2 design near 398 MHz? (p. 9)
- Q-10: Are 2g values independent of the supercell length? (p. 3)
- Q-11: Ref. 43 uses Δ = 0.6a for its analysis; this paper uses √3a/4 without comment. Why? (p. 2)
- Q-12: Why is the L1 SSS value compared with the L0 ASA value? (p. 8)
- No text addressed to a reviewer or AI system was found.
