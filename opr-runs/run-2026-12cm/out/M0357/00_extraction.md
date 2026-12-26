# Phase 0: Extraction

## 1. Bibliographic header
- Title: Extreme Longitudinal Thermal Conductivity and Non-Diffusive Heat Transport in Isotopic hBN
- Authors as printed: Cléophanie Brochard-Richard, Gaia Di Berardino, Etienne Herth, Chen Wei, Federico Panciera, Thomas Poirier, James H. Edgar, Bernard Gil, Guillaume Cassabois, Maria Luisa Della Rocca, Suman Sarkar, Nedjma Bendiab, Laëtitia Marty, Fabrice Oehler, Abdelkarim Ouerghi, Julien Chaste
- Venue: arXiv cond-mat.mes-hall, arXiv:2612.01446v1 (1 Dec 2026), 47 pages (main text, figures, supplementary notes). Publicly available.
- The arXiv listing gives a journal reference, Nat Commun 17, 3352 (2026), doi:10.1038/s41467-026-69907-x. The version reviewed here is the arXiv v1; the journal version was not opened. The Crossref record of the DOI showed no correction or retraction when looked up in this run; the arXiv abstract page shows no notice.

## 2. Abstract (verbatim, from the PDF)
"We measure the temperature profile and investigate the thermal conductivity of suspended monoisotopic hexagonal boron nitride (h10BN) heterostructures by combining suspended microbridge technique and Raman spectroscopy. The thermal conductivities exceed 1650 W·.m-1·K-1 at room temperature, significantly higher than in previous reports, highlighting the crucial influence of the measurement conditions on the experimental results. By including more data points, we refine our models beyond the accuracy of conventional approaches. Our results show a striking deviation of thermal transport from the classical diffusion regime described by Fourier's law: while the temperature profiles are linear above 300 K, they become clearly nonlinear below this temperature, indicating a strong non-diffusive heat transport regime. This behavior underscores the need for a new theoretical framework to fully account for heat transport in two-dimensional materials. Ultimately, our findings pave the way for innovative heat dissipation technologies and challenge conventional paradigms in nano-heat engineering. This study establishes a practical framework linking Raman-based temperature mapping, the number of measurement points, and thermal simulations to reliably determine the in-plane thermal conductivity of 2D materials."

The arXiv listing's abstract differs only in typography (units, "Fourier law").

## 3. Figures and key values (PDF page numbers)
- Fig. 1 (p.12-13): set-up, HS1 optical image (10 µm bar), thermal circuit, Si Raman vs voltage, WSe2 vs hBN peak positions (HS3, hBN E2g ≈ 1353-1357 cm-1).
- Fig. 2 (p.13): graphite Gr1. a,b) calculated profiles with two data points T1 ≈ 250 K, T2 ≈ 220 K; d) literature comparison (graphene, supported and suspended).
- Fig. 3 (p.14): HS1. a,b) Si temperature maps, measured and simulated; c) profile: Si ≈ 235-236 K (hot), 219 K (cold); WSe2 233 to 222 K with error bars about ±4 to ±12 K (read ±1 K from the 300 dpi crop); d) hBN literature comparison.
- Fig. 4 (p.14): HS2, V = 8, 7.5, 7, 6.5, 6, 4, 0 V. a) 8 V: Si ≈ 400 K hot, ≈ 180 K cold (±5 K), WSe2 near-linear. b) 0 V: WSe2 ≈ 115-185 K. e) 6.5 V: Si ≈ 265 K hot, ≈ 175 K cold, WSe2 minimum ≈ 145 K (±5 K). f) 7 V: Si ≈ 290 K and ≈ 170 K.
- Fig. 5 (p.15): a) reversed heat flow; b) three Tbath: Si ends ≈ 265/170, 345/210, 392/235 K (±10 K); c) HS3 transverse profiles, 315-450 K.
- Supplement: S2-3 simulation geometries (p.18); S2-4 raw profiles (p.18): HS1 P = 4.6 mW, Tbath = -109 °C; HS2 P = 6.2 mW, Tbath = -116 °C; Gr1 P = 5.6 mW, Tbath = -127 °C. S3 Raman calibration. S4-11 laser-power series; S4-12 three-point temperatures on HS1 at 0 and 6 V (p.23). S5-15 strain/temperature separation, HS3 (p.25). S6-16 zero-bias temperature profiles (p.26); S6-17 bath; S6-18 heating without 2D material: cold Si 191 to 196 K, hot Si to 277 K (p.27). S7-19 Si conductivities (p.28); S7-20 k(T) of HS2 with reference curve (p.29). S8-21 Gr1 phase space (p.30). S9-22 HS2 with and without k(T) (p.31). S10-23 HS2 vs out-of-plane k = 2, 5, 10, 20 (p.32). S11-24 HS1 vs interface conductivity 1, 1.4, 2 (p.34). S12 literature compilation (p.35-38). S13 modulated thermoreflectance, supported isotopic hBN, 91 nm: k = 470 W/m/K (p.39). S14 spectra. S15 reversed temperature bias (p.41). S16 number of sampling points (p.42).
- Equations: T(x) for k = cT^α (p.31); Stokes/anti-Stokes thermometry (p.22); σSi(T) (p.28).

## 4. Methods
- Samples. Abstract: "suspended monoisotopic hexagonal boron nitride (h10BN) heterostructures". Methods: "thin graphite flakes or a vertical WSe2/hBN heterostructure". Results: HS1 ("hBN flake is 126 nm thick"), HS2 ("22 nm thick"), HS3 (third sample; hBN identified as h11BN in the Fig. 1e text), Gr1 (graphite; 97 nm, Fig. S2-5). Supplement also uses LMM1, LMM2, LMMGr. Data shown: Gr1 (Fig. 2), HS1 (Fig. 3), HS2 (Figs. 4, 5a,b), HS3 (Figs. 1e, 5c), one supported 91 nm flake (S13).
- Instruments: Linkam cell, 10-4 mbar, liquid-nitrogen cooling; Horiba HR Evolution, 532 nm. Si microheaters 3.5 µm thick; 9 µm gap.
- Thermometry: Raman coefficients WSe2 -0.0106, Si -0.0192, graphite -0.0105, h10BN -0.0157 cm-1/K.
- Modelling: COMSOL; free parameters kSi, k2D, (kinterface); least squares with |Tmes - Tsim| < δT; kinterface = 1.4 W/m/K over 100 nm; out-of-plane k = 5 W/m/K.
- Stated noise: δTSi = 3 K, δTWSe2 = 5-8 K, δTGr = 3.5 K.
- Left unstated: flake widths and suspended dimensions as numbers (HS1 and Gr1 geometries are drawn to scale in Fig. 2-3); laser power and spot size used for the maps; which part of the electrical power P is dissipated where and how P was measured; uncertainty budget of k; how the k uncertainty was obtained; number of devices; which Raman mode and calibration were used for HS2 offsets.

## 5. Supplementary material
Included in the PDF (notes 1-16). No ancillary files listed. No referenced item found to be missing.

## 6. Data and code availability
"available from the corresponding author"; "The Comsol simulation are provided in the supplementary information section" (no COMSOL files are in the arXiv version).

## 7. Headline claims
1. Fitted k of HS1 = 1650 +550/-350 W/m/K (Results p.5, Discussion p.8). Tier 3.
2. k exceeds 1650 W/m/K at room temperature (Abstract). Tier 3.
3. Significantly higher than previous reports (Abstract). Tier 3.
4. Profiles linear above 300 K, clearly nonlinear below (Abstract). Tier 3.
5. Non-diffusive transport deviating from Fourier's law (Abstract, Discussion). Tier 3.
6. A practical framework to reliably determine in-plane k (Abstract). Tier 2.

## 8. Open questions
- Q-1: At what sample temperature is the 1650 value determined (p.5, Fig. 3c vs "room temperature")?
- Q-2: Is Tbath for HS1 109 K (main text, p.5) or -109 °C (p.18)?
- Q-3: Is P = 4.6-6.2 mW consistent with 26 mW at 6 V (p.3) and with the heat flow that the fitted k implies?
- Q-4: Why do zero-bias "temperatures" differ between supported and suspended parts (Fig. 4b, S6-16)?
- Q-5: Does the ΔT2D of 140 K at 6.5 V agree with Fig. 4e?
- Q-6: Is ΔT2D the same in the three panels of Fig. 5b?
- Q-7: How were the 2D temperature offsets of up to 15 K in Fig. 4c-g chosen (p.6)?
- Q-8: Is the α ≈ -1 reading of a linear profile (p.31) consistent with the formula given there?
- Q-9: Which isotope is HS3 (h10BN in methods, h11BN at p.4)?
- Q-10: Is kinterface determined independently (p.42) or from the same fit (p.34)?
- Q-11: Supplementary note 15 is written as a reply to a concern about the second law; it is part of the paper's text and carries no instruction to a reviewer.
