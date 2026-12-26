# Phase 0: Extraction map

## 1. Bibliographic header
- Title: Nanodiamond Sensing of Stray Fields during Domain Reversal
- Authors as printed: Kin On Ho, Hamza Abudayyeh, Andrew Perez, Hui-Ping Chang, Liang Juan Chang, Junwei Tong, Can Cui, Jean Anne C. Incorvia, Xiaoqin Li
- Server and version: arXiv:2609.31950v1 [cond-mat.mes-hall], submitted 25 Sep 2026. Public: yes.
- Listing gives journal reference Nano Lett. 26, 12527 (2026), doi:10.1021/acs.nanolett.6c03535. Reviewed here: the arXiv v1.
- Notices: none found on the arXiv abstract page (https://arxiv.org/abs/2609.31950v1) or in the Crossref record of the journal DOI (no update relation). The publisher page itself returned HTTP 403, so it was not read.

## 2. Abstract (verbatim, PDF)
"Quantitative measurement of nanoscale stray magnetic fields during domain reversal is important for understanding and optimizing magnetic memory and logic devices. Yet, achieving high spatial resolution with minimally invasive probes remains challenging. Here we demonstrate nanodiamonds (NDs) hosting an ensemble nitrogen vacancy (NV) centers as local quantum sensors of domain-reversal stray fields in a CoFeB strip. During magnetic-field-driven reversal, the ND sensors resolve three distinct local responses depending on their positions relative to the strip: a positive frequency jump at the edge, an unexpected negative jump just outside the strip, and a negligible change near the center. These contrasting signals are quantitatively explained by magnetostatic boundary fields from micromagnetic simulations. We further implement a fully constrained fitting procedure for optically detected magnetic resonance spectra, enabling robust field extraction even when resonances are partially resolved. Together, these results establish NV-ND magnetometry as a simple, transferable, and quantitative approach for characterizing spatially heterogeneous magnetic fields in thin-films and spintronic devices."
The listing abstract is the same text.

## 3. Figures, tables, equations
- Fig. 1 (p. 19): (a) setup sketch; strip 5 um x 83 um x 1 nm (caption). (b) MOKE loop; Hc = 21.0 +/- 0.4 mT. (c) NV level scheme.
- Fig. 2 (p. 20): (a) confocal map, strip outline dashed, ND1-ND5. Read at 600 dpi: ND1 (16.3, 11.1 um) lies on the right outline; ND2 (10.3, 9.0 um) on the left outline; ND4 on the right outline; ND5 (14.7, 25.1 um) inside, about 1.7 um from the left outline; ND3 about 5.5 um outside. Outline spacing about 5.4 um. Reading uncertainty about one image pixel (about 0.35 um). (b, c) ND1 ODMR maps, negative and positive sweeps; Hc = 22.9 +/- 0.3 mT (caption). (d) ND1 lines: lower resonance at about 2316, 2304, 2293, 2279, 2250, 2237, 2225, 2213 MHz (+/- 4 MHz) for 21.3 to 24.7 mT: it moves DOWN, with an extra step of about 16 MHz between 22.8 and 23.2 mT.
- Fig. 3 (p. 21): (a, b) ND2 maps; the lower resonance steps UP by about 34 MHz at |H| near 22.3 mT (ridge fit, +/- 2 MHz statistical). Panel (a) shows negative H although the caption calls it the positive sweep. (c, d) ND5 maps, |H| 17-27 mT, lower-branch slope about 28 MHz/mT; no step visible by eye.
- Fig. 4 (p. 22): (a) field-line sketch; (b) loop sketch; (c) simulated Bz at z = 70 nm, strip edge at x = 2.5 um, sampled every 0.1 um: peaks about +/-1.42 mT at x = 2.4 and +/-1.34 mT at x = 2.6; Bz about 0.167 +/- 0.005 mT at x = 0; about 0.45 mT at x = 2.0; arrows at x about 1.76 um.
- Eq. (1) (p. 5): H = D Sz^2 + E(Sx^2 - Sy^2) + gamma_e B.S, gamma_e = 28 MHz/mT.
- Eq. (2) (p. 7): Bx = (mu0 Ms t / 2 pi) z / [(|x|-w)^2 + z^2]; Bz = -(mu0 Ms t / 2 pi) x / [(|x|-w)^2 + z^2]; strip width 2w.

## 4. Methods
- Sample (p. 11): substrate/SiO2(100 nm)/Ta(10 nm)/Co20Fe60B20(1.2 nm)/MgO(~1 nm); strip about 5 um x 83 um; notches. Fig. 1 caption: thickness 1 nm. One device.
- Sensors: Adamas NDNV140nmHi, drop-cast at 10 ug/mL. NDs: ND1-ND5 selected (abstract: three responses; results and Figs. 2-3 show ND1, ND2, ND5; ND3 used for calibration; ND3 and ND4 data in the SI). Conclusions: "NDs at different locations", three responses.
- Laser about 11 uW; MW via Pt wire (diameter about 70 um, about 80 um from strip), +24 dBm; field out of plane swept between about -35 and +30 mT; sensitivity about 20 uT/sqrt(Hz) near 20 mT (p. 11); applied H calibrated with ND3.
- Fit (pp. 4-6): ten parameters (D, E; |B|, theta, phi; y0, C, linewidth; two contrast modulations); five calibrated, five free.
- Simulation (p. 8): OOMMF, cell 2 x 2 x 1 nm^3; Ms = 1.3e6 A/m, alpha = 0.008, A = 1.8e-11 J/m; z = 70 nm.
- Not stated: anisotropy constant; simulated thickness, length and magnetization state; MOKE spot position and sweep rate; ODMR dwell time and field step; sweep repetitions; fit uncertainties; NV-axis angles of each ND; how lateral positions were determined.

## 5. Supplementary material
Referred to (pp. 6, 8, 12): description of the fully constrained fit, extended data for ND3 and ND4, extended micromagnetic data. Not supplied. The arXiv record has no ancillary files (https://arxiv.org/src/2609.31950v1/anc returned 404). The publisher SI page returned HTTP 403. The run is automated, so it could not be requested.

## 6. Data and code availability
No data or code availability statement.

## 7. Headline claims
1. NDs act as local sensors of domain-reversal stray fields in a CoFeB strip (abstract). Tier 1.
2. Three position-dependent responses (abstract, conclusions). Tier 2.
3. Negligible change near the centre (abstract, conclusions). Tier 2.
4. Signals quantitatively explained by simulations (abstract). Tier 2.
5. Independent simulations validate interpretation and robustness (conclusions). Tier 2.
6. Constrained fit gives robust field extraction with partially resolved resonances (abstract). Tier 2.
7. Probing domain flips beyond the diffraction limit (p. 3). Tier 2.
8. A simple, transferable, quantitative approach (abstract). Tier 2.

## 8. Open questions
- Q-1 (p. 6): Do Hc = 22.9 +/- 0.3 mT (ND) and 21.0 +/- 0.4 mT (MOKE) agree?
- Q-2 (p. 6, Fig. 2d): In which direction does the plotted resonance jump, given the text says "frequency increase"?
- Q-3 (p. 7): Is the numerator of Bz in Eq. (2) consistent with the stated extrema at x = +/-w +/- z?
- Q-4 (Fig. 4c, p. 8): Do the simulated values follow from the stated Ms and thickness?
- Q-5 (p. 6): Is ND5 free of a step at the level the simulation predicts at its position?
- Q-6 (Fig. 2a, p. 8): Can the lateral positions inferred (740 nm, 300 nm) be checked against an independent position measurement?
- Q-7 (p. 8): Where does Ms = 1.3e6 A/m come from, and what anisotropy was used?
- Q-8 (pp. 5-6): What are the uncertainties of the fitted fields?
- Q-9 (p. 11): How was the 20 uT/sqrt(Hz) sensitivity obtained?
- Q-10 (p. 9): Are refs 39-41 nanodiamond studies?
- Q-11 (p. 19 vs p. 11): Is the CoFeB 1 nm or 1.2 nm thick?
No text addressed to a reviewer or AI system was found.
