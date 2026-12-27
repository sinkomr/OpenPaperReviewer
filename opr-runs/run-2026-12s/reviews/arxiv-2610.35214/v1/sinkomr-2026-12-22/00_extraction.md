# Phase 0: Extraction

## 1. Bibliographic header
- **Title:** Optical Thermometry in Monolayer WS2: Raman and Photoluminescence Spectroscopy from 5 K to 1273 K
- **Authors as printed:** G. Lee, A. Borel, T. Taniguchi, K. Watanabe, F. Sirotti, F. Cadiz
- **Venue:** arXiv preprint, cond-mat.mtrl-sci. **Identifier:** arXiv:2610.35214. **Version:** v1, 26 Oct 2026. Public.
- **Notices:** none on https://arxiv.org/abs/2610.35214v1 (one version, no withdrawal or comment notice seen). No ancillary files (https://arxiv.org/src/2610.35214v1/anc returns 404).

## 2. Abstract (verbatim, from the PDF)
"Reliable temperature measurement is essential for characterizing and engineering two-dimensional (2D) semiconductor devices, yet optical thermometry of 2D materials has so far been demonstrated only over narrow temperature windows spanning a few hundred kelvin. Here, we establish a comprehensive optical thermometry framework for monolayer WS2 from 5 K to 1273 K. We show that: (i) the out-of-plane A1g Raman mode shifts linearly with temperature above 100 K, with a slope of −0.0138 cm−1/K in non-encapsulated WS2 (fitted over 298–1223 K) and a measurably smaller slope of −0.0121 cm−1/K in an hBN-encapsulated sample (fitted over 100–1273 K); (ii) photoluminescence spectra measured over the same 5–1273 K range provide an independent optical indicator of the temperature: the neutral-exciton XA0 emission redshifts continuously with temperature and is well described by the semi-empirical Pässler model. The two indicators probe distinct physical mechanisms, lattice anharmonicity and bandgap renormalization, and together provide contact-free thermometry for monolayer WS2 from 5 K to 1273 K, an approach applicable to 2D semiconductors more broadly."
The arXiv listing abstract is the same text in plain form.

## 3. Figures, tables and equations
- **Fig. 1 (p. 4).** (a) setup schematic; (b) optical image of encapsulated flake on SiC membrane; (c) RT Raman, bare sample, 1 mW: E2g1 350.8, 2LA(M) 344.7, A1g 414.1 cm−1 (labels); (d) 5 K PL, encapsulated, 10 µW, XA0 2.052 eV.
- **Fig. 2 (p. 6).** (a) Raman map, bare, 298–1223 K, colour scale 0 to ~340; (b) Raman map, encapsulated, 5–1273 K, colour scale 0 to 3000; dashed line at room temperature; (c) A1g position vs T. Read from the embedded 3784×2670 image (±0.05 cm−1, ±2 K): bare, 20 points every 50 K from 298 to 1223 K, 414.14 to 401.63 cm−1; encapsulated, about 30 points, a maximum near 418 cm−1 at 60–125 K, about 417.1 at 5 K, no points between 373 and 923 K, 404.40 at 1273 K. Encapsulated scatter at repeated temperatures ≈0.7–0.85 cm−1.
- **Fig. 3 (p. 8).** (a) ten normalized PL spectra 5–1273 K with arrows at fitted XA0; (b) E0 vs T with Pässler curve, α = 0.374 meV/K. Read from the embedded image (±2 meV): 1.9998 eV at 298 K, 1.983 at 348 K, 1.855 at 623 K, 1.763 at 873 K, 1.648 at 1273 K; (c) FWHM vs T, linear fit 250–1000 K, 0.129 meV/K; values ≈ 110 ± 15 meV near 973–1023 K, ≈ 143 meV at 1173–1273 K with error bars up to ±35 meV.
- **Eq. (1) (p. 3).** ω(T) = ω0 + (dω/dT) T. **Eq. (2) (p. 7).** Pässler: E0(T) = E0(0) − (αΘ/2)[(1+(2T/Θ)^p)^(1/p) − 1].
- **Text values.** Bare: slope −0.0138 ± 0.0002 cm−1/K, ω0 = 417.95 cm−1, R² = 0.995 (p. 3). Encapsulated: −0.0121 ± 0.0001, ω0 = 419.55, R² = 0.997 (p. 5). Pässler: E0(0) = 2.0491 ± 0.0036 eV, α = (3.741 ± 0.069)×10−4 eV/K, Θ = 280.1 ± 28.8 K, p = 4.04 ± 2.23, R² = 0.9964, RMSE 7.9 meV; ~21 K (p. 7). FWHM 5.3 → 140 meV; rms 1.7 meV, ~13 K (p. 7). Above 900 K: ~12 K (PL), ~13 K (Raman) (p. 9). No tables in the main text.

## 4. Methods
- **Samples.** "For the non-encapsulated sample (Experiment 1), monolayer WS2 was mechanically exfoliated..." and "For the encapsulated sample (Experiment 2), hBN/WS2 /hBN heterostructures were assembled..." (p. 2), "placed onto a second membrane chip". One sample of each type (p. 4: "With a single sample of each type"). Abstract, results and conclusion name the same two; figures show data for both.
- **Heater.** EDEN Instruments SiC membrane, 120 nm; current-to-temperature calibration by the manufacturer [7].
- **Temperature stages.** 5 K–RT: He-flow cryostat, Cernox on holder. RT–1273 K: membrane Joule heating at ~1e-3 mbar, cryostat cooling off. Bare sample: RT–1223 K only, Raman only.
- **Optics.** 514.5 nm CW; Raman ~1 mW; PL (encapsulated) ≲10 µW; ~1 µm spot; NA 0.82; volume Bragg notch filters; grating spectrometer; Peltier CCD.
- **Analysis.** Voigt fits of PL (SI); Lorentzian Raman fits (Fig. 1c caption); linear, Pässler fits.
- **Not stated.** Spectrometer resolution and grating; integration times; wavenumber calibration; uncertainty of the membrane temperature calibration; laser-power dependence; meaning of the error bars; whether spectra were repeated or re-taken on cooling; hBN thicknesses.

## 5. Supplementary material
None supplied. The text refers to Sec. S1–S7, Fig. S3(a), Fig. S5, Table S1. Not in the PDF, no arXiv ancillary files, no published version found. The Zenodo record (10.5281/zenodo.23396397) could not be reached (zenodo.org is blocked by this session's network policy).

## 6. Data and code availability
"The data that support the findings of this study is available at https://doi.org/10.5281/zenodo.23396397." (p. 10); not reached. No code statement.

## 7. Headline claims
Registry ids: E-01 (narrow windows so far, tier 2), E-03 (5–1273 K thermometry, tier 3), B-01 (A1g linear above 100 K, tier 2), B-02 and B-03 (slopes, tier 2), C-01 (XA0 redshift, tier 1), C-02 (Pässler description, tier 2), C-06 (PL thermometer, tier 2), B-07 (calibration not transferable, tier 2), C-08 (~21 K, tier 2), C-10 (linewidth indicator ~13 K, tier 2).

## 8. Open questions
- Q-1: Raman at ~1 mW and PL at ≲10 µW are called simultaneous and "identical laser conditions" (pp. 2, 4, 6): which is right?
- Q-2: How hot is the spot at 1 mW, for each sample and temperature (p. 2)?
- Q-3: What supports linearity between 100 and 298 K for the bare sample and between 373 and 923 K for the encapsulated one (Fig. 2c)?
- Q-4: Does the Raman shift or PL energy resolve temperature at 5–40 K (p. 9)?
- Q-5: Are the Pässler residuals random (Fig. 3b)?
- Q-6: How large is the error from a transferred calibration: 12%, 120 K, or something else (p. 8)?
- Q-7: Is the encapsulated signal weaker than the bare one, given Fig. 2a,b colour scales (p. 4)?
- Q-8: Were the calibrations reproduced after cooling (p. 9)?
- Q-9: How does this work differ from ref. [7], which reports a Raman calibration to 1223 K (p. 3)?
- Q-10: Ref. [19] is dated 1968; a catalogue summary seen in search gives April 1969 (unverified).
No text addressed to a reviewer or AI system was found.
