# Phase 0: Extraction

## 1. Bibliographic header
- Title: Energy- and momentum-resolved Cooper-pair emission from a cuprate superconductor
- Authors as printed: Henry Amir, Jack Zwettler, Ka Ho Wong, Genda Gu, Rafael M. Fernandes, Jorge Noronha, Dirk K. Morr, Fahad Mahmood
- arXiv:2611.09857v2 (cond-mat.supr-con); v1 6 Nov 2026, v2 23 Nov 2026. Publicly available. 22 pages.
- Notices (https://arxiv.org/abs/2611.09857v2, read 2026-12-22): no correction, withdrawal or retraction. Listing comment: "Added discussion and references on related two-photon in, two-electron out photoemission approaches. Corrected minor errors in Figs. 2b and 4e". No ancillary files.

## 2. Abstract (identical on listing and in the PDF, apart from line breaks)
> Superconductivity arises from Cooper pairing, but conventional photoemission probes electrons individually rather than as pairs. Here we report the observation of Cooper-pair emission from an optimally doped cuprate superconductor using two-electron angle-resolved photoemission (2e-ARPES). Below the superconducting transition, we observe a distinct two-electron emission peak at zero pair binding energy and zero pair momentum that disappears in the normal state, revealing the characteristic fingerprint of a Cooper pair. Unexpectedly, the joint energy distribution broadens markedly along the relative-energy axis as temperature decreases, while the total energy width remains nearly unchanged. This anomalous behavior cannot be explained by instrumental resolution, static disorder or thermal broadening, and instead points to scattering processes involving collective excitations of the superconductor. Our results establish 2e-ARPES as a probe of both Cooper-pair emission and the many-body dynamics of the superconducting state.

## 3. Figures, tables, equations
- Fig. 1 (p.1): geometry; (b) simulated joint distribution, peak at (0,0), elongated along the anti-diagonal.
- Fig. 2 (p.2): momentum regions; single-ARPES constant-energy maps. 2e regions 4, 5 are calculated, not measured.
- Fig. 3 (p.3): (a) 8.5 K and (b) 200 K joint maps over about ±0.17 eV, interpolated; (c) E+ cuts, points every 14 meV: 8.5 K central value 7.4 (68% band about 4 to 11), neighbours 2.9 and 2.5, floor about 0.5 to 1.3; 200 K 0.5 to 1.9 (read ±0.2); (d) pair-momentum map in a 75 meV x 75 meV window: central pixel 1.0, second pixel about 0.5 at (0.0, -0.36) per angstrom; pixels about 0.12 per angstrom.
- Fig. 4 (p.4): (a-c) contours 8.5, 30, 70 K; (d) E+ cuts, (e) E- cuts with Lorentzian fits, points about every 14-15 meV, no error bars; (f) E- FWHM: 23.1±2.0 (8.5 K), 16.2±2.2 (plotted at about 33 K), 13.7±1.2 meV (70 K) (read ±0.3).
- Fig. 4 drawn fit curves, FWHM measured from the PDF vector paths (axis 1.222 pt/meV from tick marks): (e) 25.9, 15.7, 14.5 meV and (d) 21.0, 17.8, 16.4 meV at 8.5, 30, 70 K.
- Text p.4: E- FWHM "approximately 12 meV at 70 K to 23 meV at 8.5 K".
- Methods p.6: Eqs. (1)-(5): accidentals from pulse offsets ±1; P(2) = (I - Iacc)^2 / (I + Iacc + eps).
- SI p.10: Eqs. (1)-(5) pair-emission simulation; SI Table 1 geometries (15 degree field of view).
- SI Fig. S1 (p.11): single-electron EDCs and gap at 33 K; fit function Eq. (7) includes a Gaussian width sigma that is not reported.
- SI Figs. S2, S3 (p.13): pulse matching; six-offset background.
- SI Eqs. (14)-(20), Fig. S4 (pp.14-15): statistics model. Fig. S5 (p.15): time-of-flight histogram; M_l for l = 1..10, about 67,300 to 68,100, reduced chi-squared 0.891.
- SI IV, Fig. S6 (pp.17-18): intermediate-state scattering (no computed linewidth). SI V, Eqs. (24)-(40) (pp.19-22): relative-time model.

## 4. Methods
- Sample: optimally doped Bi-2212, Tc = 93 K (abstract: "optimally doped cuprate"; introduction, results: Bi-2212). Single crystals, 1-4 mm^2, cleaved in situ; number of crystals and cleaves not stated. No transition-temperature measurement shown.
- Source: 525 kHz, 1030 nm, 120 µJ, HHG in Xe, 22.8 eV, 200 µm spot. Two ARTOF2 analyzers. Temperature 8-300 K.
- Temperatures with data: 8.5 K and 200 K (Fig. 3); 8.5, 30, 70 K (Fig. 4); 33 K (Fig. S1).
- Statistics: bootstrap resampling, 68% intervals.
- Left unstated: how "better than 15 meV" was measured; work function and how the 2e energy zero was set; acquisition time and total coincidence counts per temperature; M_0 and the excess M_0 - Iacc; bin size, interpolation or smoothing; value of epsilon; momentum resolution; number of cleaves or repeat runs; fit weighting and data errors for Fig. 4.

## 5. Supplementary material
Supplied within the PDF (SI Sections I-V). Referred to but not available: "Supplementary Information Source Data files" (p.16); no ancillary files on arXiv; no publisher version found.

## 6. Data and code availability
"available from the corresponding author upon reasonable request" (p.6); no code statement.

## 7. Headline claims (tier)
1. Zero-energy peak below Tc (B-01, 3). 2. Zero pair momentum (B-03, 3). 3. Disappears in the normal state (B-05, 3). 4. Fingerprint of Cooper pair (B-06, 3). 5. E- width grows on cooling (C-01, 3). 6. E+ width nearly unchanged (C-02, 2). 7. Not resolution, disorder or thermal (D-01, 3). 8. Points to collective excitations (D-02, 3). 9. Establishes probe of pair emission (E-01, 3). 10. Establishes probe of many-body dynamics (E-02, 3).

## 8. Open questions
- Q-1 (p.2): What measurement gives the energy resolution, and does it match the cited instrument paper?
- Q-2 (pp.3, 10): How was the energy zero of each analyzer set at about 7 eV kinetic energy?
- Q-3 (p.3): What is the excess of same-pulse over offset coincidences, in counts and in standard errors?
- Q-4 (p.3): Were the 200 K statistics equal to those at 8.5 K?
- Q-5 (p.4): Why do the text (12 meV), Fig. 4(f) (13.7 meV) and the curve drawn in Fig. 4(e) differ?
- Q-6 (p.4): What are the E+ widths and their uncertainties?
- Q-7 (p.4): Can widths near the bin size be fitted?
- Q-8 (p.3): Why does the text say the intensity lies along E- = 0 when Fig. 3(a) is elongated across it?
- Q-9 (abstract): Where is static disorder addressed?
- Q-10 (pp.4-5, 17): Does scattering off excitations leave E+ unbroadened?
- No text addressed to a reviewer or AI system was found.
