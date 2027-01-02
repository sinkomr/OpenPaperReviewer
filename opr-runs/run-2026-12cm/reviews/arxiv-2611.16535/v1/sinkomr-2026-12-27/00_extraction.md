# Phase 0: Extraction

## 1. Bibliographic header
- Title: Bulk CMSX-4 Single-Crystal Builds via Laser-Directed Energy Deposition: Epitaxial Stability and Microstructure Evolution
- Authors as printed: Divya Nalajala, Swapnil Bhure, R. Ajithkannan, Shubhang Galagali, Abhik Choudhury
- arXiv:2611.16535v1 [cond-mat.mtrl-sci], submitted 12 Nov 2026; publicly available; 38 pages.
- Landing page https://arxiv.org/abs/2611.16535v1 (opened in this run): no correction, withdrawal or retraction notice; no ancillary files listed.

## 2. Abstract (verbatim)
"Single-crystal processing of Ni-based superalloys using laser-directed energy deposition (L-DED) is extremely challenging, given the interplay of a number of processing parameters. In this work, we develop strategies to maintain single-crystal growth in long cylindrical rod geometries by combining dynamic adjustment of laser power, informed by in-situ infrared thermal feedback, with a simulation-guided external cooling system. This combined approach ensures optimal heat extraction during additive manufacturing, maintaining near-steady-state conditions at the solidification interface and extending continuous epitaxial growth to nearly twice the build height achievable through process control alone. The developed strategy results in continuous single-crystal growth, as validated by electron backscatter diffraction (EBSD). The steady-state nature of solidification is revealed through the near-constant primary dendritic arm spacing. Further, the heat-treatment is optimized by reducing the solutionizing time (by 47%), resulting in faster eutectic dissolution. Comparison of the aged microstructures reveals a similar distribution of precipitates between the classical Bridgman- and L-DED-processed samples."

The listing abstract is the same.

## 3. Figures, tables
- Fig. 1 (p.7): scan strategy schematic; substrate dendrite orientation.
- Fig. 2 (p.10): (a) abrupt power steps 1200/1000/800 W; (b,c) gradual ramp, no cooling; (d) optical, (e) IPF along build direction with colour key (001 red, 101 green, 111 blue). Uniform core to about 48 mm (stated); 10 degree grain averaging.
- Fig. 3 (p.11): 1000 W constant, no cooling; overflow near the top (about 40 mm; scale bar 12 mm).
- Fig. 4 (p.12): IR-derived peak temperature, melt-pool depth, average gradient, no cooling. Read: depth about 1.6-1.9 mm at 15-35 mm, maximum about 2.15 mm at 39 mm, falling to about 1.7 mm at 55 mm and 1.0 mm at 90 mm (+/-0.1 mm). Gradient between about 0.25 and 2.3 x 1e5 K/m below 50 mm (+/-0.1 x 1e5).
- Fig. 5 (p.15): mesh. Fig. 6 (p.16): simulation. Read for h=270: depth about 2.48 mm at 9 mm, 1.42 mm at 22 mm (+/-0.05); PDAS about 33 um at 10 mm, 29 um at 22 mm; G about 0.68 to 0.81 x 1e5 K/m and V about 2.35 to 2.75 mm/s from 10 to 22 mm. h=150 and 400 runs cover about 7.4-8.5 mm and 7.7-11 mm only.
- Fig. 7 (p.18): cooling rig (Ar through liquid N2); a camera labelled FLIR is visible.
- Fig. 8 (p.19): cooled builds, (a) 1000-950 W, height 99.65 mm; (b) 1000 W constant, 98.16 mm; macro-etch and IPF; no colour key; maps are orange (median RGB about 255,115,28) where Fig. 2e is red (255,29,94).
- Fig. 9 (p.20): IR traces for three builds. Read: traces overlap to about 60 mm; above 70 mm cooled peak temperature about 1750-1830 C against 1600-1750 C uncooled; cooled depth about 1.45-1.8 mm against 0.95-1.4 mm; gradients of all three fluctuate between about 0.4 and 4 x 1e5 K/m with no consistent ordering, the uncooled highest above about 90 mm.
- Fig. 10, 11 (pp.22-23): as-printed and DS microstructures. DS PDAS stated 300 um.
- Table I (p.24): dendrite / interdendrite wt% and k (e.g. Ta 3.01 / 4.66; Co 11.45 / 11.32; Al k = 0.96 +/- 0.11; Cr k = 0.77 +/- 0.1).
- Fig. 12 (p.24): composition against height, cooled 1000 W build. Read (+/-0.2 wt%): Co 10.0-10.3, Ta 6.5-7.2, Al 5.4-6.0 (step between 40 and 50 mm), W 6.8-7.4, Re 2.9-3.3.
- Fig. 13 (p.25): PDAS. Cooled: 35, 56, 57, 62, 60 um at 5, 21, 45, 71, 85 mm. Uncooled: 35, 57, 62, 76 um at 5, 21, 30, 45 mm.
- Table II (p.26): samples I-V. Table III (p.31): reduced cycle.
- Fig. 14 (p.26): aged gamma prime, samples I and II. Fig. 15 (p.28): samples III, IV, V. Fig. 16 (p.29): line scan, 10 points over about 257 um after solutionizing (Ta about 4.6, Co 10.8, Re 2.7 wt%). Fig. 17 (p.30): Re and Ta maps, as-built average 3.1 and 2.9 %, heat-treated 2.6 and 3.5 %.

## 4. Methods
- Samples: 10 mm diameter, "100 mm in height" rods on SX CMSX-4 substrates 11.5 x 11.5 x 4 mm; gas-atomized powder; FormAlloy L-DED; 1400 mm/min; layer height about 0.7 mm; bidirectional scan, 180 degree rotation per layer; working distance 9 mm (pp.7-8).
- Builds shown: abrupt-step (Fig. 2a); ramp 1000-850 W uncooled (2b); 1000 W uncooled (3); 1000-950 W cooled (8a); 1000 W cooled (8b). One of each. Microstructure and heat treatment: cooled 1000 W build; DS crystals.
- Heat-treatment samples: Table II lists I (L-DED), II (DS), III (L-DED), IV (L-DED), V (DS). Abstract and conclusion name "Bridgman- and L-DED-processed samples" without numbers.
- IR: Optris PI05M, 500-540 nm, 382 x 288 pixels, 10 Hz (pp.8-9). Cooling: Ar at 6 bar, nozzles about 38 mm from laser nozzle axis, initiated at 22 mm (p.18).
- Simulation: OpenFOAM-8, fluid flow off, 8 mm rod, box 9.6 x 9.6 x 44 mm, h = 150/270/400 W/m2K, to about 22 mm (pp.14-17).
- gamma prime size: 280-300 precipitates, equivalent circular diameter (pp.8-9). Vacuum 2.5e-5 mbar, Ar quench.
- EBSD: TSL OIM 8; 10 degree grain averaging in the IPF maps.
- Not stated: powder feed rate, spot size, hatch spacing, powder composition; whether preheating (1000 C) and remelting scans, used in prior work, were used in these builds; emissivity, calibration and the way depth and gradient are obtained from the IR camera; cooling gas flow rate or temperature; EBSD step size, indexing rate, misorientation statistics; EPMA standards and the instrument behind Figs. 12 and 16; PDAS counting method and meaning of error bars; volume-fraction method; number of builds per condition.

## 5. Supplementary material
None supplied and none referred to.

## 6. Data and code availability
"All data related to paper can be provided upon request"; codes "can be provided upon request" (p.32).

## 7. Headline claims
1. Continuous single-crystal growth validated by EBSD (abstract). Tier 2.
2. Epitaxy extended to nearly twice the height reachable by process control alone (abstract). Tier 2.
3. Near-steady-state solidification conditions maintained (abstract). Tier 2.
4. Uniform conditions evidenced by near-constant temperature, depth and PDAS (conclusion). Tier 2.
5. Simulations confirm a steady-state condition (conclusion). Tier 2.
6. Solutionizing time 47% shorter (abstract, conclusion). Tier 2.
7. Aged precipitates similar to Bridgman material (abstract, conclusion). Tier 1.

## 8. Open questions
- Q-1: What angle does the IPF colour in Fig. 8 correspond to, and why does it differ from Fig. 2e? (p.19)
- Q-2: How much of each cooled section is stray grain? (p.19)
- Q-3: Would grains rotated about the build axis be visible in a build-direction IPF map with 10 degree averaging? (pp.10, 19)
- Q-4: How are melt-pool depth and gradient obtained from the camera images? (pp.8, 12)
- Q-5: Do Figs. 4c and 9c show the gradient behaviour the text describes? (pp.12-13, 20-21)
- Q-6: Does melt-pool depth in Fig. 4b start to fall at 50-60 mm? (p.12)
- Q-7: Is the h = 270 simulation steady between 5 and 22 mm? (p.16)
- Q-8: Which camera was used (Optris in the text, FLIR in Fig. 7)? (pp.8, 18)
- Q-9: Why do Co and Ta differ between Table I, Fig. 12 and Fig. 16? (pp.24, 29)
- Q-10: Text lists PDAS at 5, 21, 45, 71 mm; Fig. 13 also has 85 mm. (pp.22, 25)
- Q-11: Uncooled and cooled IR traces overlap to 60 mm, yet PDAS differ at 45 mm; why? (pp.20, 25)
