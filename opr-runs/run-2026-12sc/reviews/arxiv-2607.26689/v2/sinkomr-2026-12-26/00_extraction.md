# Phase 0: Extraction

## 1. Bibliographic header

- Title: Scanning Gate Microscopy Modulation of Supercurrent in Graphene Josephson Junctions
- Authors as printed: Ivan Villani, Samuele Fracassi, Niccolò Traverso Ziani, Maura Sassetti, Matteo Carrega, Vaidotas Mišeikis, Camilla Coletti, Fabio Beltram, Kenji Watanabe, Takashi Taniguchi, Sergio Pezzini, Stefan Heun
- arXiv:2607.26689v2 (v2 of 24 Nov 2026; reviewed here), public. 24 pages, supplement included.
- Landing page https://arxiv.org/abs/2607.26689v2 lists journal reference Appl. Phys. Lett. 129, 162601 (2026), doi:10.1063/5.0354810. No correction, concern or retraction on the arXiv page; the Crossref record of the DOI shows no update. The published version was not opened.

## 2. Abstract (PDF)

"Graphene Josephson junctions represent an excellent platform for quantum technologies, thanks to the combination of high carrier mobility, ballistic transport, and gate-tunable critical currents, preserved even under quantizing magnetic fields. Investigating the spatial distribution of supercurrent flow could be crucial for elucidating transport mechanisms and advancing the engineering of these devices. In this work, we employ a scanning gate microscope to investigate supercurrent transport in hexagonal boron nitride-encapsulated graphene Josephson junctions. We study the supercurrent modulation as a function of tip voltage bias and tip-to-sample distance and provide a complete characterization of the tip-induced modulation. Our experimental results are quantitatively consistent with numerical simulations and pave the way toward local mapping and manipulation of gate-tunable superconducting phenomena with unprecedented spatial resolution."

The arXiv listing differs only in writing "Graphene Josephson junctions (JJs)" and "graphene JJs".

## 3. Figures, tables, equations

Values marked (r) were read from 300-600 dpi crops or from pixel colours against the figure's colour bar.

- Fig. 1 (p. 3): schematic; optical image of J1; R(VBG) at 2.7 K; V(Ibias, VBG) with Isw points. R at -3 V ≈ 300 ± 10 Ω (r). Inset Isw(-3 V) ≈ 0.42 ± 0.02 µA (r). βBG,n = 118 ± 3 nA/V.
- Fig. 2 (p. 4): a-e J1 Isw maps (16 × 16 pixels over 3.2 µm) at Vtip = -10, -5, 0, 5, 10 V; f maximum Isw vs Vtip with simulation; g,h simulated maps. Blue points (r, ±5 nA): 74, 118, 183, 208, 283, 335, 381, 403, 437 nA for -10 to +10 V in 2.5 V steps. Red (r): about 115, 126, 147, 189, 281, 345, 380, 404, 424 nA. βtip,n = 18.8 ± 0.8; βsimul,n = 18.0 ± 1.4 nA/V.
- Fig. 3 (p. 5): J2 image; Isw(d) at ±10 V, tip at centre (red) and "from grids" (blue); insets maps at d = 100 and 300 nm. At d = 100 nm (r): red 180 (-10 V) and 521 (+10 V); blue 172 and 527.
- Eq. (1) = (S3), p. 6, 16: Ic(dvac) = A arcsinh[L/(2(dvac+δ))] + Ic,0, δ = dhBN/εhBN.
- Fig. S1 (p. 9): conductance maps and the Isw maps of Fig. 2.
- Fig. S2 (p. 10): J1, tip at centre, d = 100 nm: V-I curves and Isw(Vtip). (r) 123 nA (-10 V), about 280 nA (0 V), 405 nA (+10 V). βcentre = 14.1 ± 0.3 nA/V.
- Fig. S3 (p. 10): J1 hole side, VBG = -10.6 V: βBG,p = -17 ± 2, βtip,p = -3.2 ± 0.3 nA/V.
- Fig. S4 (p. 11): J2: R(VBG), Isw(VBG), maps (25 × 25 over 5 µm), Isw(Vtip). h points (r): 97 nA (-10 V), 400 (0 V), 525 (+10 V). βtip,n = 22.9 ± 1.7, βtip,p = -2.8 ± 0.2.
- Table S1 (p. 12): the β values. Table S2 (p. 15): simulation parameters, a = 14 nm, t = 67.5 meV, α = 27 meV V^-1/2, γ = 0.945 meV/V, RLor = 436 nm.
- Fig. S5, S6 (p. 13, 16): simulation geometry; tip schematic.
- Fig. S7 (p. 18): J1 Isw(d), tip at centre, to 1500 nm. (r) at d = 100 nm: 101 nA (-10 V), 370 nA (+10 V); at 1500 nm: 240 and 247 nA.
- Table S3 (p. 18): A = -66 ± 11 / 62 ± 7 nA (J1), -94 ± 5 / 64 ± 6 (J2); Ic,0 = 254 ± 10 / 241 ± 6 (J1), 399 ± 6 / 370 ± 8 (J2), for -10 / +10 V.

## 4. Methods as stated

- Samples: "The investigated sample comprises two JJs of different length L and width W. Junction J1 has L = 600 nm, W = 3 µm, junction J2 L = 800 nm, W = 4 µm." (p. 2). Abstract and conclusion name "GJJs" without count. J1 data: Figs 1, 2, S1-S3, S7; J2: Figs 3, S4.
- CVD graphene, hBN (30 nm) / graphene / hBN (30 nm), SiO2 300 nm, sputtered Nb edge contacts (p. 2). 300 mK, Attocube AFM on tuning fork, filtered lines. VCNP = -6.3 V (J1), -7.6 V (J2).
- R(VBG): lock-in, 100 nA, 2.7 K. Isw: DC sweep from 0, threshold 1.5 µV (p. 3-4).
- Tip height: dvac = 70 nm, d = 100 nm (p. 4). p. 2: "no AFM topographic images were acquired during this experiment". p. 8: "at T = 300 mK tip position relies only on topography maps".
- Simulation: Kwant tight-binding BdG, Lorentzian tip, Gaussian disorder (p. 13-15).
- Not stated: sweeps per pixel, sweep rate, noise, filtering of V; how tip height and lateral registry were set at 300 mK; value of εhBN; fit windows for βBG; time order and cooldowns of the datasets; how simulation parameters were fixed; number of disorder realizations.

## 5. Supplementary material

Included in the PDF (sections S1-S4). No ancillary files; nothing referred to is missing.

## 6. Data and code availability

"The data that support the findings of this study are available within the article and its supplementary material." No code statement.

## 7. Headline claims

1. Tip bias reduces (negative) or enhances (positive) Isw (p. 4), tier 1.
2. Modulation of hundreds of nA (p. 2, 6), tier 2.
3. βtip,n = 18.8 ± 0.8 nA/V (p. 5), tier 2.
4. Simulations quantitatively consistent (abstract, p. 5), tier 2.
5. Modulation decays with distance (p. 6), tier 1.
6. The analytical model describes Isw(d) (p. 6-7), tier 2.
7. GJJs as ideal platform / unprecedented spatial resolution (abstract, p. 2, 7), tier 2.

## 8. Open questions

- Q-1: Why is Isw at VBG = -3 V about 420 nA in Fig. 1d and 283 nA in Fig. 2 and S2 (p. 3-4)?
- Q-2: Why do J1 centre values at d = 100 nm differ between Fig. S2b (123/405) and Fig. S7 (101/370) (p. 10, 18)?
- Q-3: Why do J1 far-field values (240-247 nA) differ from the Vtip = 0 value (283 nA) (p. 18)?
- Q-4: How were tip height and map registry set without topography (p. 2, 8)?
- Q-5: Do the Fig. 2f points (map extremes, map mean at 0 V) measure the same quantity as S2b (p. 5, 9)?
- Q-6: Does Fig. 3b's "from grids" point at d = 100 nm match its inset map (p. 5)? (Resolved in Phase 7: yes, with the inset's own colour bar.)
- Q-7: How were β, γ, δµb,0, RLor, µleads, Vdis chosen (p. 15)?
- Q-8: Does µg = α sgn(Vbg)√|Vbg| refer to VBG or to VBG - VCNP (p. 14)?
- Q-9: Do a = 14 nm and t = 67.5 meV keep vF at the graphene value (p. 13, 15)?
- Q-10: How large is the error of arctan ≈ π/2 over the fitted distances (p. 16-17)?
- Q-11: Is the sign-dependent left-right asymmetry consistent with a static potential (p. 6)?
- Q-12: References [36]/[39] and [11]/[66] appear to be duplicates (p. 19-23).
