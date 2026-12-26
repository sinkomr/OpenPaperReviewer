# Phase 0: Extraction

## 1. Bibliographic header

- Title: Three-dimensional imaging of oxygen dopant distribution in Sr2CuO3+δ by electron ptychography
- Authors as printed: Hongbin Yang, Jinkwon Kim, Desheng Ma, Dasol Yoon, Darrell G. Schlom, David A. Muller
- Server: arXiv (cond-mat.mtrl-sci), arXiv:2608.20199v1, submitted 20 Aug 2026; 6 pages; CC BY 4.0
- Public: yes. Landing page https://arxiv.org/abs/2608.20199v1: no correction, withdrawal or journal reference; no ancillary files.
- Scope check: experimental (new 4D-STEM ptychography data plus simulations). In scope.

## 2. Abstract (verbatim; listing agrees)

"Oxygen dopants play a critical role in tuning the properties of cuprate superconductors, yet it is challenging to visualize them at the atomic scale. Here, we use multislice electron ptychography to directly image oxygen dopants in a Sr2CuO3+δ film. We observe oxygen dopants at interstitial sites between the Cu-O chains, with a strong preference for clustering in tensile-strained regions, which are often associated with dislocations and interfacial steps. These findings indicate that the oxygen dopant distribution in cuprates is not random but rather sensitive to strain field, suggesting strain as a doping tuning parameter."

## 3. Figures and tables (no tables, no numbered equations)

- **Fig. 1 (p.2).** a: schematic. b: MEP x-y projection, [010] zone axis, scale bar 5 Å, two Oi arrowed. c: depth profile of five Cu/O columns, x 0–1.7 nm, z 0–~21 nm; two faint Oi features near z ≈ 8–14 nm (read, ± 1 nm). All five Cu/O streaks are wavy.
- **Fig. 2 (p.2), simulation.** a: image, 0–5 Oi per column. b: depth profile, z 0–10 nm (slab about half the experimental thickness); Oi contrast near z ≈ 5 nm. c: line profile, Cu peaks ≈ 0.65–0.75 rad, 5-Oi peak ≈ 0.145 ± 0.01 rad. d: IOi/IOap versus number of O for dz = **5, 8, 10 Å**: 1 → 0.19, 0.135, 0.07; 5 → 0.79, 0.65, 0.55 (± 0.01). Inset (diagonal profile): Oap ≈ 0.95–1.0, 5-Oi peak ≈ 0.8.
- **Fig. 3 (p.3), experiment.** a: MEP image of film on SrTiO3, ≈ 9.6 nm wide, five film layers; blocks coloured by in-plane spacing (3.2–3.9 Å); green dots = Oi (opacity = intensity). Counted on the enlarged panel (± 2 for faint dots): layers from top 8, 13, 5, 7, 5 (first layer, nearest substrate) = 38. b: Number of Oi versus spacing for **dz = 4, 6, 8 Å** reconstructions overlaid; one fit line with band; open = first layer (about 9–11 symbols per dz), filled = above (roughly 30–35 per dz); Oi values 1.2–5.0; spacing 3.45–4.04 Å. Filled symbols cluster at 3.47–3.65 Å, open ones mostly 3.72–4.04 Å. Sites with no Oi are not plotted. c–e: 0, 3, ~5 Oi sites; depth profiles z 0–20 nm.
- **Fig. 4 (p.4).** a: 3D rendering of SrTiO3 surface. b: map of substrate surface height (0 or ≈ 4 Å), x 0–9.6 nm, z 0–18 nm, dislocation cores (green) in three pairs at x ≈ 1–2, 4.4–5, 8–8.8 nm (± 0.3). c, d: MEP slices at z = 3, 12 nm with red line along the film–substrate gap.

Values stated in text: beam 300 kV (p.1); dose 1.2 × 10^5 e/Å^2 (p.5); 1 × 10^7 e/Å^2 "ideal" for one Oi (p.5); minimum detectable Oi = two per column (p.5); depth resolution 2–3 nm (p.2); δ ≈ 0.005 away from interface (p.5); Sr2CuO3+δ a = 3.928 Å, b = 3.512 Å; SrTiO3 3.905 Å (p.4); tensile "moderate" defined as spacing below 3.6 Å (p.4).

## 4. Methods

- Sample: Sr2CuO3+δ film on SrTiO3 by MBE, Al2O3 cap of a few nm, FIB cross-section lamella (p.1). One film, one lamella, and as far as stated one 4D-STEM dataset ("the same 4D-STEM dataset", p.4).
- Microscope: 300 kV STEM, EMPAD G2, overfocused probe (p.1).
- Reconstruction: multislice, fold_slice (p.1); slice thickness 4, 6, 8 Å (experiment, Fig. 3b); 5, 8, 10 Å (simulation, Fig. 2d).
- Oi identification: above noise after slice-dependent background subtraction; minimum lateral and depth size; near the midpoint between two Cu/O columns; near-surface atoms excluded (p.3–4). No thresholds given.
- Counting: from IOi/IOap calibrated on simulation (p.3–4).
- Strain, step and dislocation mapping: atom spacing; iFFT of (001) and (200) reflections, geometric phase (p.4; Figure S2).
- Sample list: abstract "a Sr2CuO3+δ film"; methods "Sr2CuO3+δ films on a SrTiO3 substrate"; results and conclusion: one film. Figures 1, 3, 4 show it.
- Left unstated: film and lamella thickness; convergence angle, defocus, probe current, scan step, dwell; number of fields of view, specimens, datasets; probe modes, iterations; regularization; detection thresholds; how Cu–Cu spacing was measured and its uncertainty; how Oi counts are fitted; any uncertainty on counts, spacings or δ; how δ was computed; X-ray or transport characterization of the film.

## 5. Supplementary material

Ref. [33] is a Supplemental Material with "[URL will be inserted by publisher]". Figures S1 (simulation model), S2 (gap and dislocation extraction), S3 (dose dependence) and details of growth, experiments, simulations and image analysis are referred to and were **not available**: no arXiv ancillary files; a Crossref title search found no published version of this paper (only a 2025 meeting abstract with a different title). The run is automated, so it could not be requested.

## 6. Data and code availability

No statement.

## 7. Headline claims

1. MEP directly images oxygen dopants in the film (tier 2; abstract).
2. Oxygen dopants sit at interstitial sites between Cu–O chains (tier 2; abstract, p.2).
3. Strong preference for clustering in tensile-strained regions (tier 2; abstract, summary).
4. Those regions are often associated with dislocations and steps (tier 2; abstract).
5. Dopant distribution in cuprates is not random but strain-sensitive (tier 3; abstract).
6. Strain suggested as a doping tuning parameter (tier 3; abstract).
7. Quantification of Oi by reference to apical oxygen (tier 2; p.1, summary).
8. Oi amount correlates with local lattice spacing (tier 2; p.1, p.4, summary).
9. MEP resolves dislocations and interface roughness in 3D (tier 2; summary).

## 8. Open questions

- Q-1: Fig. 2d calibrates dz = 5, 8, 10 Å; Fig. 3b uses dz = 4, 6, 8 Å. What converts the 4 and 6 Å intensities to counts? (p.2–4)
- Q-2: Does δ ≈ 0.005 follow from the sites and counts in Fig. 3? (p.3, p.5)
- Q-3: Detection limit "two per column", but Fig. 3b shows 1.2–1.9 and the text "between 1 and 3". (p.4–5)
- Q-4: Fig. 3a has 5 dots in the first layer; Fig. 3b has about twice as many open symbols per dz. Same data? (p.3)
- Q-5: Are the sites at ≈ 3.9 Å rotated (twin) domains whose chain oxygen appears at the midpoint? (p.5)
- Q-6: Spacing below 3.6 Å is near b = 3.512 Å; in what sense is it tensile? (p.4)
- Q-7: Zone axis [010] with x along b: consistent? (p.1, p.4)
- Q-8: "Five Oi appears as strong as apical oxygens" versus Fig. 2d ratios of 0.55–0.79. (p.2–3)
- Q-9: Are Oi sites co-registered with dislocations and steps anywhere? (p.3–5)
- Q-10: Is the Ruddlesden–Popper gap a van der Waals gap? (p.3–4)
- Q-11: Calibration slab 10 nm, experiment ~20 nm: effect? (p.2–3)
