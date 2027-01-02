# Phase 0: Extraction

## 1. Bibliographic header
- Title: A Solid-Solid Phase Transition Reverses Carrier Selectivity in the Molecular Crystal Electrolyte (Adpn)2LiI
- Authors as printed: Shujit Chandra Paul, Giselle de Araujo, Phillip Stallworth, Steven Greenbaum, William A. Goddard III, Prabhat Prakash, Stephanie Wunder, Michael Zdilla
- Server and identifier: arXiv:2611.35418v1 [cond-mat.mtrl-sci], submitted 26 Nov 2026. Public.
- Landing page https://arxiv.org/abs/2611.35418v1: no withdrawal, correction or comment notice seen; one version.

## 2. Abstract (PDF, p. 1)
"Understanding and controlling temperature-dependent phase transitions in molecular solid electrolytes is essential for achieving high lithium-ion conductivity. Here we show that thermally induced structural reorganization in the adiponitrile–lithium iodide (Adpn)2LiI molecular crystal drastically enhances Li+ transport and can be kinetically trapped using 5% isostructural (Adpn)2LiPF6. The low-temperature (LT), lower conductivity phase (5 x 10-5 S/cm at 25 0C) adopts an orthorhombic structure with channels with relatively large (6.1 Å) Li+···Li+ distances and where Li+ ions are blocked by anions. Upon heating, blocked channels in alternate layers reorganize via translation in opposite directions, transforming the LT to a tetragonal high-temperature (HT) phase with shorter (5.2 Å) Li+···Li+ distances in unblocked channels and an order of magnitude higher conductivity (3.5 x 10-4 S/cm at 25 0C), and a rise in the Li+ self-diffusion coefficient from 5.15 × 10-11 to 8.1 × 10-11 m2 s-1 near the transition temperature. The Li+ transference number increases from 0.10 to 0.65 in the unblocked channels, confirming a shift from anion-dominated to cation-dominated transport."

The arXiv listing abstract is worded differently: the last sentence reads "... while the Li+ transference number increases from 0.10 to 0.65, demonstrating a switch from anion-dominated to cation-dominated transport" (no "in the unblocked channels").

## 3. Figures, tables, equations
- Fig. 1 (p. 4): LT and HT structures, hand-built glide model.
- Fig. 2 (p. 6): (a) PXRD at 100 and 373 K for 2:1, 2.4:1, 3:1 with simulated LT, HT; (b) Raman: 2:1 LT ≈ 2272 cm-1 with shoulder ≈ 2279, HT ≈ 2267 (± 1, read); (c) DSC, heating peaks point down; (d) PXRD 100, 298, 313, 333, 343, 373 K. HT reflections near 10° and 14° visible at 333 K and above, not at 313 or 298 K; 298 and 313 K show a reflection near 32° that is weak or absent at 100 K (read at 600 dpi). Heating or cooling not stated.
- Fig. 3 (p. 8): (a) conductivity, heating and cooling. 2:1 heating: log σ ≈ -3.37 at 70 °C, -3.01 at 80 °C, -4.15 at 25 °C (± 0.05). Printed Ea (kJ/mol) heating 2:1 35.6/23.3, 2.4:1 34.1/16.0, 3:1 34.8/15.4; cooling 35.9/24.3, 36.0/19.0, 30.7/18.8. (b) tLi+ = 0.12 (25 °C), 0.17 (65 °C), 0.66 (85 °C), no error bars. (c) σ against time for 5 % LiPF6-doped sample after quench: 4.5e-4 at 0 min, 3.5e-4 from ≈40 to 80 min, falling from 90 min to 0.3e-4 at ≈170-190 min. (d) static 7Li spectra of (Adpn)3LiI at 62 and 72 °C. (e) T2 of the mobile species: ≈0.072 s (22 °C), 0.108 (62), 0.145 (72), 0.21 (92) (± 0.005).
- Fig. 4 (p. 11): NEB in HT phase: Li+ 0.43 eV, I- 0.42 eV (text p. 10).
- Fig. 5 (p. 14): solid-state NEB of LT→HT: concerted 0.96 eV/f.u. (DFT), rod-by-rod 0.68 eV/f.u. (MLIP).
- Eq. 1, 3 (SI S3): Stejskal-Tanner; Bruce-Vincent.
- Fig. S1 (S6): structures. Fig. S2 (S7): DSC rate dependence (cooling peaks ≈32, 39, 51 °C at 10, 5, 1 °C/min) and doped against undoped.
- Fig. S3 (S8): (a-c) current against time, insets impedance before and after. Read (± 5 %): RT I0 ≈ 1.13 µA, Is ≈ 0.33 µA, R before ≈ 38-41 kΩ, after ≈ 92-95 kΩ; 65 °C 1.51, 0.44, 27-30, 80-83 kΩ; 85 °C 2.52, 0.93, 11-13, 42-44.5 kΩ. (d) initial spectra overlaid.
- Fig. S4 (S9): CV; LT currents ±2 µA, HT to -530 µA with an anodic peak near 0.5 V.
- Fig. S5 (S10): (a) static spectra labelled (Adpn)2LiI, 50-100 °C; (b) 85 °C experiment and simulation; (c) MAS at 50 and 80 °C.
- Figs. S6-S18, Tables S1-S8: conformers, classical MD, MLIP training, NEB bands, grain-boundary MD (Table S8: D(boundary)/D(grain) 43-86, tLi+(NE) 0.53-0.57).

## 4. Methods
- Samples: LiI in Adpn at 160 °C, Adpn:LiI = 2, 2.4, 3 (SI 1.1). Conductivity, DSC, PXRD, Raman shown for all three; tLi+, CV for 2:1; static NMR Fig. 3d for 3:1 and Fig. S5a labelled 2:1; doped sample 2:1 with 5 % (Adpn)2LiPF6. Abstract, conclusions: (Adpn)2LiI and the 5 % doped crystal only.
- SCXRD (Mo Kα, Bruker D8 Venture); DSC 10 °C/min; Raman 532 nm; EIS 0.1 Hz-1 MHz as printed "0.1-1MHz", 0-110 °C, 2032 coin cells; tLi+ by Vincent-Bruce, Li|electrolyte-in-glass-fiber|Li; NMR 9.4 T; PFG 300 MHz, "carried out at 10 °C"; T1 at 50 and 85 °C; DFT (QE), MD (Gromacs), MLIP (MACE), SS-NEB.
- Not stated: DC polarisation voltage; electrode area and thickness; number of cells or repeats; uncertainties; CV cell, scan rate, temperatures; PFG temperatures of the two D values; SCXRD refinement statistics; fit used for the 7Li line shape and the 5-10 % fraction.

## 5. Supplementary material
Supplied inside the PDF (SI, pp. S1-S28). Referred to but not present: supplementary movie 2; Figure S5d (absolute integrals); ΔH values per composition. No ancillary files on the arXiv page. The CIF "will be made available upon publication".

## 6. Data and code availability
No statement beyond the CIF sentence above.

## 7. Headline claims
B-02 (order-of-magnitude higher conductivity, tier 2), B-08 (kinetic trapping, 2), B-10 (tLi+ 0.10 to 0.65, 3), B-12 (reversal of carrier selectivity, 3), C-01 (D rise, 2), A-02 (HT tetragonal structure, 2), A-04 (LT structure with blocked Li+, 1), A-05 (shorter Li+ distance in unblocked HT channels, 1), D-03 (computation confirms lower barrier and higher cation transference, 2).

## 8. Open questions
- Q-1: Do the 4.2e-3 and 9.6e-3 S/cm in the text (p. 8) match Fig. 3a?
- Q-2: What polarisation voltage gives the tLi+ values (p. S3, S8)?
- Q-3: Is the bulk resistance large enough against the interfacial resistance for Bruce-Vincent to apply?
- Q-4: 0.10/0.65 (abstract) against 0.12/0.66 (Fig. 3b) and 0.17 to 0.66 (p. 9)?
- Q-5: At what temperatures, and in which figure, are the PFG D values (p. 1, p. S3)?
- Q-6: Do equal NEB barriers (0.43, 0.42 eV) support cation selectivity?
- Q-7: Is the LT b-axis Li+ channel blocked (p. 1, 2, 5)?
- Q-8: Is the DSC heating peak exothermic (p. 7)?
- Q-9: Does the HT phase persist to 40 °C in Fig. 2d (p. 7)?
- Q-10: Where is Fig. S5d (p. 10)?
- Q-11: Is the quenched doped sample HT phase, given no diffraction on it (p. 9)?
- Q-12: Does a rod-by-rod path spanning c show growth along c (p. 14)?
No text addressed to a reviewer or an AI system was found.
