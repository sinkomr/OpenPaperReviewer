# Phase 0: Extraction map

Page numbers are PDF pages of arXiv:2610.11331v2 (35 pages: main text pp. 1–11, figures and tables pp. 12–16, Supplementary Material pp. 17–35).

## 1. Bibliographic header

- **Title:** Residual diagnostics for detecting the breakdown of the single power-law approximation in photoelectron yield spectroscopy: application to doped silicon
- **Authors as printed:** Shinjiro Yagyu (NIMS, corresponding author), Takahiro Nagata (NIMS), Yoshiyuki Nakajima (RIKEN KEIKI Co., Ltd.)
- **Venue:** arXiv preprint, cond-mat.mtrl-sci (also physics.data-an, physics.ins-det). arXiv listing: "Submitted to Science and Technology of Advanced Materials: Methods (TSTM-2026-0073)".
- **Identifier and version reviewed:** arXiv:2610.11331v2 (v1 submitted 8 Oct 2026; v2 last revised 16 Oct 2026). Listing comment for v2: "restructured and retitled; the estimation part is condensed with citations to our previous papers, and the paper now centers on the residual diagnosis and its verification by a two-component fit". v1 was not read.
- **Publicly available:** yes (arXiv).
- **Notices on the paper:** the arXiv abstract page (opened 2026-12-19) shows no correction, expression of concern, withdrawal or retraction, and lists no ancillary files. The paper says the Supplementary Material (10 figures, 6 tables) is appended to the PDF; it was.

## 2. Abstract (verbatim, p. 1)

> Our automated analysis of photoelectron yield spectroscopy (PYS) estimates the threshold Ith and the exponent n of a single power law for every spectrum. When this model fits poorly, however, the analysis cannot tell whether the data or the model is at fault. Here we present residual diagnostics that separate the two causes. The exponent is scanned continuously on a 1/n-power fit with an Akaike information criterion (AIC) based on the mean absolute error (MAE), and the spread of the resulting Akaike weights (P × ∆n) quantifies the uncertainty of the estimate. The normalized MAE (NMAE) and the RMSE-to-MAE ratio (RMR) assess the data quality, the Durbin–Watson (DW) statistic assesses the model adequacy, and the three checks are reported in parallel. With criteria set from an Au reference, the diagnostics were applied to 60 continuous measurements in air of four HF-treated Si samples. For heavily doped p-type Si, DW fell below its criterion, whereas the means of NMAE and RMR remained within their criteria. Prompted by this flag, we fitted the spectrum with a two-component model with fixed exponents (n = 1 and 2.5); the AIC decreased by 56, DW increased from 0.86 to 1.99, and the two components set in at 4.70 and 5.28 eV. For heavily doped n-type Si, the change during air exposure was consistent with a single component. The diagnostics thus identify the spectra that require a multi-component analysis without assuming an emission mechanism.

The arXiv listing abstract is the same text (the arXiv page renders ∆n and the formulas in TeX). No difference found.

## 3. Figures, tables and equations

**Equations (p. 2–5).** Eq. 1: Y = Ybg (hν<Ith); A(hν−Ith)^n + Ybg (hν≥Ith). Eq. 2: exReLU, f = B′ below Ith, A′(hν−Ith)+B′ above. Eq. 3 (p. 3): AIC = 2N ln(2·MAE) + 2N + 2k, Laplace errors, k = 3 (Ith, A′, B′); the error scale is not counted in k. Eq. 4 (p. 3): Akaike weights w_i = exp(−ΔAIC_i/2)/Σ_j exp(−ΔAIC_j/2). P = 2^H with H the Shannon entropy of the weights; P×Δn is the "effective width"; criterion P×Δn ≤ 0.3, upper warning 0.5. Eq. 5 (p. 4): NMAE = MAE/Ȳ × 100 %. Eq. 6 (p. 4): RMR, RMSE/MAE normalised so that Gaussian noise gives 1.00 (Laplace 2/√π ≈ 1.13; text says RMR 2.0 ↔ unnormalised 2.5). Eq. 7 (p. 4): DW = Σ_{i≥2}(e_i − e_{i−1})² / Σ e_i², over all N points; criterion dL ≈ 1.46 (N ≈ 50, 5 % one-sided, [7, 8]). Eq. 8 (p. 4): ΔR² = |R²_RMSE − R²_MAE|, "auxiliary".

**Fig. 1 (p. 12).** Flow chart of the three parallel checks and the rule that DW is interpreted only if the data-quality check passed.

**Fig. 2 (p. 13).** Diagnostic output for spectrum 43 of HF-treated NL. Values stated in the caption: P×Δn = 0.19, NMAE = 2.95 %, RMR = 1.46, DW = 1.80, n = 1.71, Ith = 4.92 eV. From the panel (b) box: σ² = 0.002, H = 4.279, P×Δn = 0.194. The AIC, Ith and metric curves have jumps ("where the fitted threshold changes between local minima").

**Fig. 3 (p. 14).** 60 continuous measurements of HF-Si NL (left) and PL (right): n and Ith, DW, ΔR², RMR and NMAE, P×Δn, with linear trends. Values read from the 200 dpi page image (± about 0.03 in n, ± 0.02 eV in Ith): NL n rises from about 1.6 to about 1.75 (trend); NL Ith falls from about 5.13 to about 4.88 eV; PL n scatters between about 1.8 and 2.3 around 2.05 with no clear trend; PL Ith falls from about 4.64 to about 4.38 eV; PL DW is below about 1.4 throughout and mostly 0.3–1.1; NL DW scatters between about 0.8 and 2.3. Text values: NL DW trend 1.74 → 1.52, mean 1.63, 20 of 60 individual values below dL, moving median above dL throughout; PL DW trend 0.79 → 0.51, all 60 below dL, mean 0.65; PL P×Δn > 0.3 in 37 of 60 (0.18–0.59, mean 0.34); PL ΔR² trend 0.038 → 0.050 and 10 of 60 above 0.05; PL NMAE > 5 % in 13 of 60 (max 5.9 %); PL RMR > 1.7 in 1; NL RMR > 1.7 in 3 (max 1.92); NL P×Δn ≤ 0.3 in 52 of 60.

**Fig. 4 (p. 15).** The 30th PL spectrum with the single power law (n = 2.08, Ith = 4.39 eV in the legend; DW = 0.86, AIC = 434.0) and the two-component model (n1 = 1, n2 = 2.5, Ith1 = 4.70 eV, Ith2 = 5.28 eV; DW = 1.99, AIC = 378.4), with residuals. Residuals of the single fit run to about ± 45 (yield about 1200 at 6.2 eV); two-component residuals to about ± 20 except the last three points (about −55 and −45).

**Table 1 (p. 16).** Interpretation of combinations of the checks. Passed/passed: accept n and Ith. Passed/flagged (DW < dL): "Breakdown of the single power law (e.g., overlap of components)", multi-component analysis. Flagged data quality: DW not interpreted, repeat the measurement.

**Table 2 (p. 16).** Mean metrics. Au (10): P×Δn 0.27, NMAE 4.5 %, RMR 1.62, DW 2.15, ΔR² 0.042. Si NL (60): 0.22, 3.0, 1.46, 1.63 (note a), 0.028. Si PL (60): 0.34, 4.5, 1.34, 0.65, 0.044. Criteria: ≤ 0.3 (warning 0.5); ≤ 5.0; ≤ 1.7 (warning 2.0); > 1.46; ≤ 0.05.

**Supplementary items.**
- Table S1 (p. 18): the three methods and what they give. Table S2 (p. 18): XPS Si 2p BE, AS and HF: PL 99.41, PH 99.45, NH 99.50, NL 99.52 eV after HF (spread 0.11 eV); HF shift +0.35 to +0.53 eV; BE referenced to C 1s at 284.9 eV.
- Table S3 (p. 19): CPD work functions, series n1, n2, n5, n3, n4. HF series n5: PL 4.80, PH 4.18, NH 4.19, NL 4.11 eV at start; after 99 PYS (61 for NL): 4.02, 3.96, 3.91, 3.94. PL after one PYS scan (n1): 4.76 → 4.40; after five (n2): 4.62 → 4.25. Remounting error ± 50 mV. Au reference value assigned 4.88 eV (HF series).
- Table S4 (p. 19): Φ start/end and Ith start/end (eV): PL 4.80/4.02 and 4.60/4.40 (Ith − Φ −0.20 → 0.38); PH 4.18/3.96 and 5.10/4.78; NH 4.19/3.91 and 5.07/4.78; NL 4.11/3.94 and 5.14/4.87.
- S3 + Figs. S3, S4 (pp. 20, 28, 29): Au, 10 measurements. Read at 300 dpi from the cropped Fig. S3 panels (± 0.02 for n, ± 0.002 for ΔR², ± 0.2 % for NMAE, ± 0.02 for RMR, ± 0.01 for P×Δn): n = 1.90, 1.88, 1.76, 1.88, 2.02, 1.78, 1.86, 1.77, 1.65, 1.88 (mean 1.84, sample s.d. 0.10); ΔR² = 0.058, 0.030, 0.039, 0.053, 0.036, 0.040, 0.041, 0.044, 0.033, 0.043; NMAE ≈ 6.5, 3.2, 4.3, 5.8, 3.8, 4.4, 4.5, 4.7, 3.5, 4.6 %; RMR = 1.63, 1.69, 1.71, 1.49, 1.56, 1.55, 1.75, 1.53, 1.62, 1.63; P×Δn = 0.34, 0.14, 0.27, 0.28, 0.30, 0.22, 0.24, 0.36, 0.18, 0.38 (mean 0.27); DW = 2.10, 2.52, 2.07, 2.06, 1.93, 2.20, 3.19, 1.89, 1.82, 1.78. The text of S3 lists exceedances of NMAE (measurements 1, 4) and RMR (3, 7) only.
- S4, Figs. S5–S9: PH and NH series (DW below dL in 51 and 48 of 60; mean 1.15 and 1.17); band diagrams (Fig. S6, S7); AS samples (20 measurements). S4.3: a two-component fit of NL improves AIC by a median of 9 (more than 10 in 27 of 60 spectra), against a median of 53 for PL.
- S5, Fig. S10 (pp. 22–23, 35): free two-component fit (4.70/5.28 eV, ΔAIC ≈ 56; counting n as a parameter ≈ 58) and fit constrained to the Gobeli–Allen order (n = 2.5 at 4.10 eV, n = 1 at 5.85 eV, AIC 433.4, DW 1.08).
- S6, Table S5 (pp. 23–24): criteria derivation; shot-noise simulation (500 spectra, N = 49, n = 2, Ith = 5.0 eV, Ymax ≈ 700, NMAE ≈ 3 %): Gaussian: mean RMR 1.03, DW 1.98, P(DW < dL) 0.036, median of ten 4×10⁻⁷; shot: RMR 1.55, DW 1.97, 0.138, 9×10⁻⁴.
- S7, Table S6 (p. 25): exponents of Kane's Table I.

## 4. Methods (as stated)

**Samples (p. 5, S1 p. 17).** Four Si(100) wafers: p-type high resistivity (PH), p-type low resistivity (PL), n-type high resistivity (NH), n-type low resistivity (NL). PL and NL: < 0.02 Ω cm, "impurity concentrations on the order of 10¹⁸–10¹⁹ cm⁻³" from Irvin's curves [S1]. Abstract: "four HF-treated Si samples"; Results: PL, NL main text; PH, NH in S4; as-received (AS) surfaces in S4.4 (20 measurements each). Which samples carry data: Fig. 3 NL and PL; Fig. S5 NH and PH; Au in Figs. S3, S4; Figs. S8, S9 AS samples; Fig. 4 and S10 PL only (spectrum 30). Resistivity values for PH and NH are not stated; the dopant, wafer supplier and polish are not stated.
**Preparation.** Ultrasonic acetone and ethanol, 2 min HF, pure-water rinse; CPD and PYS started within 3 h (p. 5). HF concentration is not stated.
**PYS.** RIKEN KEIKI AC-5, in air, 3.8–6.2 eV, 0.05 eV steps, N = 49, about 8 min per spectrum (p. 5). PL, PH, NH 99 measurements, NL 61, "the first 60 measurements were analyzed". Au: rolled plate, 99.999 %, 10 measurements, same conditions. Laboratory temperature 23 ± 2 °C (S1). Lamp, monochromator, photon-flux normalisation, background and detector details are not stated; the instrument is cited only via [15].
**CPD.** RIKEN KEIKI FAC-2 Kelvin probe in air, before and after each PYS series; probe calibrated against the PYS threshold of rolled Au; repeatability a few mV, remounting ± 50 mV (S1). Absolute scale set by an Au "assigned" value per series (S2).
**XPS.** ULVAC-PHI Quantera, monochromated Al Kα; pass energy 140 eV (wide) and 55 eV (narrow); BE calibrated by C 1s at 284.9 eV; separately HF-treated samples (S1).
**Analysis.** 1/n-Scan: n scanned over [0.5, 4.0] with step 0.01–0.05, exReLU fit of Y^(1/n) by minimising MAE, AIC in original space (k = 3), initial values by piecewise linear regression, whole range fitted; about 4 s per spectrum (p. 3). Akaike weights, perplexity, P×Δn (p. 3). NMAE, RMR, DW, ΔR² (pp. 4–5). Series rule: moving median of DW over the last ten measurements below dL (p. 5). Criteria from Au means set "5–20 % above" (p. 6). Two-component fit: linear sum of two power laws, exponents fixed at 1 and 2.5, MAE minimised in original space, k = 5 (p. 7). Code: Python, on GitHub (stated, p. 10); the paper declares that Claude was used "to generate analysis code" (p. 9).
**Statistics and replication.** One wafer per sample type and one continuous series per sample for PYS (Au: 10 spectra). No repeat series on fresh surfaces for the main-text PYS results. Series n1–n5 in Table S3 are CPD series; how many distinct wafers or surfaces they used is not stated.

**Left unstated that a reader would need:** (a) the number of sampled energies below threshold in each spectrum and the yield level for Au against Si (it sets NMAE); (b) uncertainties on n, Ith, Φ and on the two-component thresholds; (c) whether the 49 points of one spectrum are acquired sequentially in time with a monotone energy sweep and how the lamp intensity is normalised (autocorrelated drift would raise DW's sensitivity); (d) the PH and NH resistivity and the HF concentration; (e) any simulated spectra with a known two-component truth; (f) the result of the two-component fit for PH, NH and for any PL spectrum other than the 30th beyond the medians given for AIC; (g) how spectrum 30 was chosen; (h) whether the criteria were fixed before looking at the Si data.

## 5. Supplementary material

Supplied: Supplementary Material S1–S7, Tables S1–S6 and Figs. S1–S10 are appended to the PDF (pp. 17–35). Every supplementary item that the main text cites is present. No ancillary files on arXiv. Not supplied: raw spectra beyond what is shown and the code (see 6).

## 6. Data and code availability (p. 10)

Python code on GitHub (https://github.com/s-yagyu/n-pys) with the raw Au spectra and measurements 1–60 of the HF-treated Si series as sample data; the remaining data "will be openly available in the NIMS Materials Data Repository … upon publication". The GitHub page could not be opened in this run (the session's network policy refused the host); availability is as stated by the paper and not checked.

## 7. Headline claims

| # | Claim (short) | Location | Tier |
|---|---|---|---|
| H1 | Residual diagnostics (NMAE, RMR, DW) separate a data cause from a model cause of a poor single power-law fit | Abstract; Sec. 1, 5 | 2 |
| H2 | The spread of Akaike weights (P×Δn) quantifies the uncertainty of the estimated exponent | Abstract; Sec. 2.2 | 2 |
| H3 | With Au-derived criteria, for heavily doped p-type Si DW fell below its criterion while the means of NMAE and RMR remained within theirs: breakdown of the single power law | Abstract; Sec. 4.2, Fig. 3, Table 2 | 2 |
| H4 | For heavily doped n-type Si the change during air exposure was consistent with a single component | Abstract; Sec. 4.2 | 2 |
| H5 | The two-component fit of PL (n = 1 and 2.5): AIC down by 56, DW 0.86 → 1.99, components set in at 4.70 and 5.28 eV | Abstract; Sec. 4.3, Fig. 4 | 2 |
| H6 | The two-component fit confirmed the breakdown for the p-type sample | Conclusions p. 9 | 2 |
| H7 | The diagnostics identify the spectra that require a multi-component analysis without assuming an emission mechanism | Abstract; Conclusions | 2 |
| H8 | The criteria can be set from a single-component Au reference | Sec. 4.1, S6 | 2 |

## 8. Open questions

- Q-1: Are the Akaike-weight widths (P×Δn, σ ≈ 0.07–0.08) consistent with the actual scatter of n between repeated Au spectra (s.d. 0.10 from Fig. S3)? (p. 6, S3)
- Q-2: The Au reference spectra, from which the criteria were set, exceed the criteria in more spectra than the text lists (P×Δn and ΔR² are not mentioned); what is the false-alarm rate on the reference? (p. 6, S3)
- Q-3: NL is called "consistent with a single component", yet S4.3 reports a two-component ΔAIC above 10 in 27 of 60 spectra and 33 % of individual DW values below dL (p. 6, S4.3, S6). Which statement governs?
- Q-4: Was any synthetic two-component spectrum, with known overlap and noise, run through the diagnostics to show detection power? Only one-component shot-noise simulations are given. (S6)
- Q-5: Can smooth serial residuals come from sample or lamp drift during the 8 min of one spectrum? PL's work function falls by about 0.36 eV after one PYS scan (Table S3, S2), and the abstract-level claims treat the DW flag as model mismatch. (pp. 5, 19)
- Q-6: How is the two-component fit sensitive to the fixed exponents (1, 2.5) and to the choice of spectrum 30? Thresholds 4.70 and 5.28 eV carry no uncertainty. (p. 7)
- Q-7: PH and NH have DW below dL in most spectra (means 1.15 and 1.17) yet the abstract mentions only PL; no two-component fit is shown for them. (p. 6, S4.1)
- Q-8: The ΔAIC > 10 criterion is attributed to [10]; AIC assumes independent errors, but the single-power-law residuals are serially correlated by the paper's own account. (p. 7)
- Q-9: For PL, Ith − Φ moves from −0.20 to +0.38 eV (Table S4) while for the other samples it stays within 0.1 eV; does "Ith ≈ Φ" for PL hold? (p. 8, S2)
- Q-10: Si 2p binding energies referenced to adventitious C 1s are used to infer a common surface Fermi level (0.11 eV spread); does that referencing carry the Φ differences between samples? (p. 7, S2)
- Q-11: Gap-state emission is argued to be weak (density 10¹²–10¹³ cm⁻² against 10¹⁵ cm⁻² for the valence band, S4.2), yet in PL the n = 1 component carries more than half of the fitted yield (Fig. 4); how are these reconciled for origin (ii)? (S4.2, S5)
- Q-12: Ref. [5] is listed as "In press" but its DOI record is dated 2026-11-30; and the paper says the RMR of [5] was unnormalised. (p. 10)
- Q-13: The reference "(Table S6 … full list)" gives n = 3/2 both for a surface band at EF and for specular volume emission; does the P×Δn criterion of 0.3 assume the 0.5 spacing of Kane's exponents, and is that a mechanism assumption? (p. 3)
- No text addressed to a reviewer or an AI system was found in the paper. The paper declares AI use for language and analysis code (p. 9).
