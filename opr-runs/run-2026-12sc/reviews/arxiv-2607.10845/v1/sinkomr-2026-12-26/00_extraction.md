# Extraction

## 1. Bibliographic header

- **Title:** GroundBIRD: First On-Sky Responsivity Calibration at the Teide Observatory
- **Authors (as printed):** Alessandro Fasano, Yonggil Jo, Ricardo Tanausú Génova-Santos, Makoto Hattori, Shunsuke Honda, Kenichi Karatsu, Chiko Otani, Michael Peel, José Alberto Rubiño-Martín, Yoshinori Sueno, Junya Suzuki, Osamu Tajima, Tomonaga Tanaka, Miku Tsujii, Eunil Won
- **Venue:** arXiv astro-ph.IM; listing comment "To appear in Proceedings of SPIE, Astronomical Telescopes + Instrumentation 2026. 13 pages, 6 figures, 1 table"
- **Identifier / version:** arXiv:2607.10845v1 (submitted 12 Jul 2026). Publicly available: yes.
- **Notices:** none found on https://arxiv.org/abs/2607.10845v1 (no withdrawal or comment of correction; no ancillary files).

## 2. Abstract (verbatim, from the PDF)

"GroundBIRD is a cosmic microwave background (CMB) experiment located at the Teide Observatory (altitude ∼ 2 400 m, Spain) that is designed to measure large-angular-scale intensity and polarization anisotropies (ℓ ≳ 6 up to ℓ ∼ 300) with the goal to constrain the optical depth to reionization, τ . The instrument employs a rapidly rotating telescope with the elevation fixed at 70 deg and is equipped with 161 lenslet-coupled kinetic inductance detectors (KIDs): 138 KIDs at 145 GHz dedicated to CMB observations and 23 KIDs at 220 GHz for thermal dust characterization. All detectors are operated at a temperature of ∼ 280 mK. This scan strategy provides daily coverage of approximately 40% of the Northern Hemisphere sky. We present the first on-sky responsivity calibration model for GroundBIRD, derived from repeated observations of Jupiter using the most stable subset of twelve KIDs from GroundBIRD array 6 (GB06). The analysis focuses on developing and validating a calibration methodology on this restricted subset of detectors and yields the first empirical characterization of detector responsivity as a function of precipitable water vapor (PWV). We find that the detector responsivity decreases by approximately 30% across the sampled PWV range and is well described by a linear PWV-dependent model under typical observing conditions. A comparison with observations of the Moon reveals the existence of distinct detector operating regimes associated with different optical loading conditions. This analysis demonstrates that the detector responsivity is governed by the total optical load, rather than exclusively by the atmospheric contribution to the optical load. The Jupiter-based calibration achieves a precision better than 20% under typical observing conditions and exhibits a relative stability better than 20% over a one-month timescale. These results underscore the critical importance of accounting for atmospheric effects in responsivity calibration and provide the foundation for extending the calibration methodology to the full GroundBIRD focal plane."

The arXiv listing abstract differs in wording: it is a condensed version that drops the sentence "This analysis demonstrates that the detector responsivity is governed by the total optical load, rather than exclusively by the atmospheric contribution to the optical load." and the clause "under typical observing conditions" after "linear PWV-dependent model", and ends "These results establish the basis for extending the calibration methodology to the full GroundBIRD focal plane."

## 3. Figures, tables, equations

- **Fig. 1 (p. 5):** Jupiter map, fit and residual for GB06 KID 0, 27 Feb 2024; colour in mrad; SNR 17.8; fitted FWHM 0.524 deg.
- **Eq. 1 (p. 5):** R_k = A_k^corr / T_A,k; T_B(Jupiter) = 170.7 K.
- **Fig. 2 (p. 6):** relative response F_k for 12 KIDs; dashed lines 1 ± 0.29.
- **Eq. 2 (p. 6):** array R(t) = median of R_k/F_k; uncertainty scaled MAD over KIDs.
- **Fig. 3 (p. 6):** array R against PWV, 8 Jupiter points; line fitted to 5 with PWV ≤ 4.4 mm: 40.8 ± 2.4 + (−3.4 ± 1.0) PWV. Points read from the embedded raster (PWV mm, R mrad/K, error), reading ±0.02 mm, ±0.1 mrad/K: (1.81, 34.65, 1.05), (2.07, 32.5, 3.05), (2.75, 29.35, 4.45), (3.60, 30.7, 3.05), (4.40, 24.85, 2.55), (5.15, 27.35, 2.4), (5.33, 26.85, 2.3), (6.85, 25.65, 1.85).
- **Fig. 4 (p. 7):** median beam FWHM per date, 8 dates; mean 30.1, standard deviation 0.5 arcmin.
- **Fig. 5 (p. 8):** Moon R against PWV, 16 points, two illumination fits (p. 9 values: high 84.4 ± 3.5, −4.2 ± 0.9; low 50.0 ± 3.5, −1.6 ± 1.0). Points (PWV, R), ±0.03 mm, ±0.2 mrad/K. High: (0.0, 84.8), (0.5, 87.0), (0.6, 94.4), (1.6, 76.2), (1.8, 70.0), (2.2, 65.2), (2.4, 69.8). Low: (0.2, 51.4), (0.8, 43.5), (2.0, 53.1), (2.2, 50.7), (2.5, 37.2), (4.8, 46.0), (5.0, 42.7), (5.0, 36.8), (5.1, 41.7).
- **Eq. 3 (p. 9):** T_A,tot = T_A,atm + T_A,source^obs.
- **Fig. 6 (p. 10):** R against T_A,tot; Jupiter fit −0.4 ± 0.1 mrad/K², 44.2 ± 2.1; Moon fit 0.3 ± 0.1, −1.0 ± 14.3; dotted line at 181 K (PWV = 0, f_illum = 0.5). 15 Moon points visible, (T in K, R), ±0.5 K, ±0.2 mrad/K: (143, 40.3), (151, 31.3), (152, 33.2), (155, 48.0), (156.5, 48.1), (160, 35.3), (170, 39.2), (181, 46.1), (183, 36.3), (201, 64.4), (208, 37.4), (212, 62.7), (224, 58.6), (227, 69.4), (242, 79.9). Jupiter ordinates equal those of Fig. 3, at T ≈ 25.2, 26.5, 30.0, 34.2, 38.2, 41.8, 42.6, 49.9 K (±0.5 K).
- **Table 1 (p. 11):** F_k, median R_k, FWHM for KIDs 0, 1, 5–11, 14–16. F_k 0.42–1.20; R_k 13.1–35.4 mrad/K.

## 4. Methods (as stated)

- Instrument: 161 KIDs (138 at 145 GHz in six arrays, 23 at 220 GHz), ~280 mK, fixed elevation 70 deg (p. 2). Fixed-frequency phase readout; tuning every 10 min in survey, 1 h for calibration sources (pp. 3–4).
- Data: eight Jupiter observations, 1, 6, 7, 20, 21, 22, 23, 27 February 2024 (p. 4). Array GB06, 12 of 23 KIDs, detectable in at least three scans.
- Maps: circular 2D Gaussian plus constant; aperture-photometry SNR, mean 15.5 ± 3.9 (p. 4).
- PWV: Furuno 22 GHz zenith radiometer, ~40 m away, every ~17 s. Opacity: am model. Bandpass from manufacturer curves (pp. 4–5).
- Sample lists: abstract "twelve KIDs" of GB06; Sect. 3.2 and Table 1 the same twelve; conclusions "twelve KIDs selected for their consistently repeatable detections". Figures 1–4 and 6 (Jupiter) use these; the KIDs behind the Moon data are not stated.
- Moon: responsivities taken from Ref. 28 (thesis), opacity-corrected; lunar temperature model Ref. 29 for responsivities, Ref. 30 for T_A (p. 8–9). Gaussian beam integrated over a uniform disk. Single-layer atmosphere at 283 K (p. 9).
- Not stated: dates, number and detector set of the Moon observations; how the Moon signal amplitude was measured; the fitting method and which errors enter the fits; how the PWV systematic is combined into the band; whether radiometer PWV was corrected to an external reference; Jupiter T_B conversion (RJ or thermodynamic); the "simple resonator model".

## 5. Supplementary material

None supplied and none referred to.

## 6. Data and code availability

No statement.

## 7. Headline claims

A-10 (month-scale relative stability, tier 1), B-01 (first on-sky calibration model, tier 2), B-03 (~30% decrease, tier 2), B-04 (linear PWV model, tier 2), B-07 (precision better than 20%, tier 2), B-09 (methodology validated, tier 2), C-08 (two operating regimes, tier 2), C-10 (total optical load governs, tier 2), D-02 (Jupiter suitable primary calibrator, tier 2).

## 8. Open questions

- Q-1: Do the Moon values in Fig. 6 equal those in Fig. 5 (pp. 8, 10)?
- Q-2: Why does Fig. 6 show fewer Moon points than Fig. 5?
- Q-3: Is the Moon antenna temperature consistent with a 30 arcmin beam and published lunar brightness temperatures (pp. 9–11)?
- Q-4: Is a phase amplitude equal to R × T_A,Moon physically possible?
- Q-5: Do the three points above 4.4 mm depart significantly from a line (p. 7)?
- Q-6: Can the Moon linear fits be reproduced from the plotted points (p. 9)?
- Q-7: Is "40% of the Northern Hemisphere sky" the intended quantity (p. 1)?
- Q-8: Which lunar model (Ref. 29 or 30) enters which quantity?
- Q-9: Is the ±0.29 of Fig. 2 a MAD or a standard deviation?
