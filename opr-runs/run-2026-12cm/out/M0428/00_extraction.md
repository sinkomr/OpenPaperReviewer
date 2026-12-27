# Phase 0: Intake and extraction

## 1. Bibliographic header

- Title: X-ray induced structural and dynamical changes in supramolecular polymer networks
- Authors as printed: Niels C. Gießelmann, Yasothaa Thavayogarajah, Tobias Eklund, Louisa E. Kraft, Isabell Zick, Yizhi Liu, Fiona Berner, Felix Lehmkühler, Fabian Westermeier, Mostafa Ahmadi, Sebastian Seiffert, Katrin Amann-Winkel
- Venue: arXiv preprint (cond-mat.soft), arXiv:2611.32349v1, dated 24 Nov 2026; 10 pages. Publicly available.
- Notices: the arXiv abstract page (https://arxiv.org/abs/2611.32349v1) shows only v1, no withdrawal, correction, journal reference or ancillary files.

## 2. Abstract (verbatim)

"Beam-induced effects are key considerations in X-ray scattering studies of soft matter. Because these experiments typically aim to probe the unperturbed system, the structural and dynamic changes induced by the beam often remain underexplored. In the study at hand, the influence of X-rays on metallo-supramolecular tetra-arm poly(ethylene glycol) (tetra-PEG) networks is studied in dependence of the dose rate. Based on their transient interlinkage, such materials have the ability to reconnect and self-heal mechanical damage. Here, wide- and small-angle X-ray Scattering were employed to understand the effect of X-rays on the micro- and mesoscale structure of such polymer networks. Dynamical effects were probed using X-ray photon correlation spectroscopy. A restructuring of the polymer chains in the network is observed over several length scales, indicating a pre-crystallization step induced by the ionizing radiation, accompanied by expulsion of water from the network. In conjunction, a complex dynamical behavior is observed, consisting of an initial fast process, followed by an overall slow-down during the restructuring process. The two-time correlation functions exhibit an oscillatory behavior related to the development of multiple dynamic populations in the polymer network."

## 3. Figures, tables, equations

Values marked (vector) were read from the path coordinates of the vector figures (pdftocairo -svg), so reading error is far below the data scatter.

- Fig. 1 (p3): sketch of setup.
- Eq. 1 (p2): transmission 0.7^N. Eq. 2 (p3): dose rate = 1000·E·t·f/(ρ_m·A·L)·[1 - exp(-(μ/ρ)ρ_m L)], with E = 1.13e-15 J "at a photon energy of 8.05 keV", initial flux 1e11 /s, L = 0.1 cm, A = 1e-4 cm², μ/ρ = 8.245 cm²/g, ρ_m that of water. Text (p2): beam 200×200 µm.
- Table 1 (p4): N = 16, 12, 8, 6, 4; transmission 0.3, 1.3, 5.8, 11.8, 24.0 %; dose rate 24±4, 98±15, 409±61, 835±124, 1704±253 Gy/s.
- Eqs. 3-4 and unnumbered equations (p3-4): TTC, q, Siegert relation, one- and two-component stretched exponential (minus sign missing in the two-component form).
- Fig. 2 (p5): WAXS (1.22-2.27 Å^-1) and SAXS (5.6e-4 to 1.4e-2 Å^-1), ten 100 s averages, at 98, 409, 1704 Gy/s. (vector) WAXS main-peak height change first to last block, in units of the first block's height of the 1.85-1.95 band above the 1.22-1.28 level: +0.001 (98), -0.22 (409), -0.26 (1704); change of the 1.22-1.55 band: +0.003, +0.008, +0.085. SAXS intensity ratio last/first block at q = 1.45e-3 Å^-1: 1.37 (98), 1.16 (409), 1.28 (1704); at q = 1e-2 Å^-1: 1.78, 1.37, 2.73.
- Fig. 3 (p6): A, FDM shift Δq vs time (100-1000 s) for five rates; B, linear slope m vs dose rate; inset m/Ḋ on an axis of order 1e-5 Å^-1 Gy^-1. (vector) Δq(1000 s) = -0.0027 (24), -0.0003 (98), -0.0224 (409), -0.0324 (835), -0.0327 (1704) Å^-1. m from panel B (1e-5 Å^-1 s^-1) = -0.22, 0.00, -2.36, -3.41, -3.39.
- Fig. 4 (p7): TTC at q = 0.00145 Å^-1 and cuts at t_w = 10, 300, 500, 700 s for 98, 409, 835, 1704 Gy/s; caption gives rates "1.3, 5.8, 11.8 and 1704 Gy/s". (vector) Cuts extend to Δt ≤ 700 s. 409 Gy/s, t_w = 300 s: C = 1.168 (Δt 1-3 s), 1.180 (8-12 s), 1.183 (28-33 s). 835 Gy/s: C(95-105 s) = 1.136, 1.116, 1.117, 1.137 for t_w = 10, 300, 500, 700 s. 1704 Gy/s: C(290-310 s) = 1.138, 1.146, 1.143, 1.140.
- Fig. 5 (p8): A, cuts of the 1704 Gy/s TTC at t_w = 100-700 s with fits, curves offset; B, fast τ ≈ 3.7-15.5 s; C, slow τ 4250 to 3360 s; D, slow KWW exponent 1.60-1.74. (vector) Delays in panel A run from 1 s to 701 s (t_w ≤ 350 s), falling to 350 s at t_w = 700 s. Fit drop from Δt = 40 s to the end: 0.028 (701 s) to 0.011 (350 s).

## 4. Methods

- Samples (p2): one composition, tetraDMPhen20k/tetraPhen20k + CuBr (8 mM ligand ends, 4 mM Cu+), 40 g/L in water; "96 % water by weight" (p3). Sealed cell between two polyimide windows. Abstract: "metallo-supramolecular tetra-arm poly(ethylene glycol) (tetra-PEG) networks"; Fig. 2 caption: "a tetraDMPhen/Phen 20k polymer network"; Summary: "an initially stable and homogeneous system [3]". Figures show data for this one composition.
- Beamline P10, 8.05 keV, 200×200 µm beam, EIGER X 4M at 21 m, PILATUS for WAXS; 1 s frames, 1000 patterns; Si absorbers 25 µm; new spot per measurement; pyFAI, XPCSGUI.
- Conditions: five in Table 1 and Fig. 3; three in Fig. 2 (98, 409, 1704); four in Fig. 4 (no 24); Summary says "four different conditions with a dose rate from 24 to 1704 Gy/s".
- Unstated: number of spots or samples per condition; background (empty cell, buffer) subtraction; WAXS normalization; the FDM fit range and baseline; q-bin width; fit function baseline and contrast β; how the dose-rate uncertainty of 15 % was obtained; basis of the initial flux; temperature.

## 5. Supplementary material

None supplied; none among arXiv files. The text refers to "see SI" (p7, oscillations at 1704 Gy/s) and has a truncated "Supporting information" sentence (p9): "The supporting information contains a magnified image of the".

## 6. Data and code availability

"freely available at [INSERT ZENODO LINK]" (p9).

## 7. Headline claims

1. The dose-rate scale 24-1704 Gy/s (Table 1; Summary). Tier 1.
2. Intensity rises at 1.2 < q < 1.6 Å^-1 (p4; Summary). Tier 2.
3. The q-shift is directly correlated with dose rate (p5). Tier 2.
4. SAXS intensity increases with X-ray intensity (Summary). Tier 2.
5. Restructuring of polymer chains over several length scales (Abstract). Tier 2.
6. Pre-crystallization induced by ionizing radiation (Abstract). Tier 2.
7. Expulsion of water from the network (Abstract). Tier 2.
8. Fast process followed by overall slow-down (Abstract). Tier 2.
9. Oscillations related to multiple dynamic populations (Abstract). Tier 2.

## 8. Open questions

- Q-1: Is E = 1.13e-15 J the energy of an 8.05 keV photon? (p3)
- Q-2: Is the exposed area 1e-4 cm² when the beam is 200×200 µm? (p2-3)
- Q-3: Do the stated inputs of Eq. 2 give Table 1? (p3-4)
- Q-4: Does m/Ḋ vanish in dependence, as the inset is said to show? (p5-6)
- Q-5: Why does the 98 Gy/s SAXS intensity rise with time? (Fig. 2)
- Q-6: Is the low-q WAXS rise present at 409 Gy/s? (p4-5, Fig. 2)
- Q-7: Can water moving locally within the beam lower the water peak? (p5)
- Q-8: Has radiolytic gas formation been excluded? (p5-6)
- Q-9: Can slow relaxation times of 3000-4000 s be found from delays of 350-700 s? (p7-8)
- Q-10: Do the Fig. 4 cuts at 409 Gy/s show a seconds-scale decay? (p6)
- Q-11: Is the lowest dose rate 24 or 98 Gy/s? (p4, p8)
- Q-12: Where is the SI, and the data link? (p7, p9)
- Q-13: The Fig. 4 caption mixes transmissions with dose rates. (p7)
- Q-14: Is the crystalline PEG reflection at 1.35 Å^-1 (210) or (120)? (p5)
