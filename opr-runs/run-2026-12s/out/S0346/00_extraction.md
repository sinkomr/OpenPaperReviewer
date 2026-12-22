# Phase 0: Extraction

## 1. Bibliographic header

- Title: Sign reversal of ST-FMR signals in CoFeB/Pt explained by contributions beyond spin-orbit torque
- Authors (as printed): Christian Berg, Ao Du, Durgesh Kumar, Sinan Shu, Sourabh Manna, Sachin Krishnia, Mathias Kläui
- Server: arXiv, cond-mat.mtrl-sci; arXiv:2610.39749v1 (submitted 29 Oct 2026; PDF dated 30 Oct 2026). Only version. Publicly available.
- Notices: the arXiv abstract page (https://arxiv.org/abs/2610.39749v1, read in this run) shows no correction, withdrawal or retraction notice.
- Ancillary files: none. The e-print source holds only the TeX file, the bibliography and Figures 1 to 4 (PDF).

## 2. Abstract (verbatim)

"Spin-orbit torques (SOT) provide an efficient route for electrical control of magnetization and is of central interest for low-power magnetic memory applications. Spin-torque ferromagnetic resonance (ST-FMR) is a widely used technique to quantify SOT efficiencies. However, the rectified voltage measured in ST-FMR can contain contributions that are not directly related to SOTs, which affects the accuracy of the extracted torque efficiencies. This may contribute to the large variation of reported SOT efficiencies in literature. In this study, we investigate the damping-like torque efficiencies in CoFeB/Pt heterostructures as a function of Pt thickness. Conventional ST-FMR analysis yields an apparent sign reversal of the extracted efficiency at a Pt thickness of approximately 10 nm. By combining complementary measurement geometries and analysis approaches, we separate the torque-induced signal from additional voltage contributions that share the same angular dependence. Our results show that non-torque voltage contributions can produce an apparent sign reversal in conventional ST-FMR analysis, highlighting the need to distinguish SOT-induced signals from parasitic contributions and we show how to reliably determine the SOT efficiencies."

The listing abstract matches.

## 3. Figures, tables and equations

Values marked (v) were read from the vector paths of the arXiv source figures, converted with pdftocairo and calibrated on the axis gridlines; reading uncertainty is below 0.001 in efficiency. They were cross-checked against 300 to 600 dpi renders of the PDF.

- Eq. 1 (p. 4): symmetric plus antisymmetric Lorentzian form of V_mix. Eq. 2 (p. 4): ξ_FMR = (S/A)(eµ0 Ms t_FM t_HM/ħ) sqrt(1 + µ0Meff/Hres).
- Eqs. 3, 4 (p. 5): angular fit of S_XX, A_XX. Eqs. 5, 6 (p. 5): angular fit of S_XY, A_XY.
- Eq. 7 (p. 6): η = −A^AHE/(S^AHE + Vnt) = (S^PHE + Vnt)/A^PHE or (S^AMR + Vnt)/A^AMR.
- Eq. 8 (p. 6): damping versus DC current density.
- Fig. 1b (p. 8), conventional ξ_FMR (v). CoFeB(4)/Pt(t), t = 3, 5, 7, 9, 13, 15, 18 nm: 0.081, 0.059, 0.035, 0.019, −0.039, −0.079, −0.149. Py(5)/Pt(t), t = 3, 5, 7, 9, 13, 18 nm: 0.043, 0.046, 0.048, 0.046, 0.037, 0.021.
- Fig. 2 (p. 9): angular dependence of S and A for Pt = 5 and 15 nm, longitudinal (b, c) and transverse (e, f). Least-squares fits of Eqs. 3 to 6 to the plotted points (v), in µV:

| t_Pt | S_XX^AMR | A_XX^AMR | S^PHE | S^AHE | A^PHE | A^AHE |
|---|---|---|---|---|---|---|
| 5 nm | −30.5 ± 0.3 | −85.0 ± 0.4 | −6.4 ± 0.4 | 29.3 ± 0.3 | −17.1 ± 0.9 | −21.9 ± 0.7 |
| 15 nm | 4.51 ± 0.12 | −30.96 ± 0.17 | 1.71 ± 0.09 | 13.65 ± 0.07 | −7.76 ± 0.16 | −4.30 ± 0.12 |

- Fig. 3a (p. 11), ξ_FMR (v). Conventional (blue), t = 3 to 18 nm: 0.079, 0.060, 0.036, 0.019, −0.071, −0.073, −0.172. AHE-AMR (orange): 0.088, 0.085, 0.084, 0.064, 0.067, 0.090, 0.070. AHE-PHE (green), only t = 7, 9, 13, 18 nm: 0.142, 0.098, 0.103, 0.130 (error bars about ±0.01).
- Fig. 3b (p. 11), Vnt/A_XX^AMR (v), t = 3 to 18 nm: 0.090, 0.152, 0.200, 0.146, 0.316, 0.327, 0.395.
- Fig. 4b (p. 12): α versus J_Pt for CoFeB(4)/Pt(5), both field directions. Fitted slopes (v): −4.57 and +4.63 × 10^-15 m²/A.
- Fig. 4c (p. 12), ξ_DL from DC linewidth modulation, t = 3, 5, 9, 13, 15, 18 nm (no 7 nm): about 0.080, 0.064, 0.056, 0.057, 0.036, 0.034.

## 4. Methods

- Samples (p. 4): magnetron sputtering (Singulus Rotaris) on Si/SiOx(300 nm); Co20Fe60B20(t)/Pt(t_Pt) and Ni81Fe19(t)/Pt(t_Pt); two-step optical lithography.
- Series as listed: Methods: "Sub.//Co20Fe60B20(tCoFeB)/Pt(tPt) and Sub.//Ni81Fe19(tPy)/Pt(tPt)". Results: "CoFeB(4)/Pt(tPt) and Py(5)/Pt(tPt), with Pt thicknesses ranging from 3 to 18 nm". A CoFeB thickness series is mentioned (p. 8, SI3). Abstract and conclusion name CoFeB/Pt and Py/Pt. Angular data are shown for CoFeB(4)/Pt(5) and /Pt(15); corrected values for CoFeB only.
- Analyses: conventional lineshape at φ = 45° (p. 4); angular longitudinal and transverse ST-FMR with lock-in detection (pp. 5, 9); DC-induced linewidth modulation (p. 6).
- Unstated: RF frequency and power; DC current range other than the Fig. 4b axis; device dimensions, including the ratio of current-channel length to Hall-voltage width; layer resistivities and the current-shunting model behind J_Pt; Ms, Meff, Hres values; field angle used for the DC measurement; how many devices per thickness; how error bars are defined; how the root of the quadratic in Eq. 7 is chosen.

## 5. Supplementary material

Referred to: SI1 (Meff and α versus thickness, p. 7), SI2 (representative lineshapes, p. 7), SI3 (CoFeB thickness series, self-torque, p. 8), SI4 (AMR ratios, p. 10). None supplied: not in the PDF, the arXiv ancillary files or the source; no published version found.

## 6. Data and code availability

No statement.

## 7. Headline claims

1. Conventional analysis gives an apparent sign reversal in CoFeB/Pt near 10 nm (Abstract; p. 7; Fig. 1b). Tier 1.
2. The torque-induced signal is separated from additional voltages of the same angular dependence (Abstract; pp. 8-10). Tier 2.
3. Corrected efficiencies stay positive at all thicknesses; the reversal is not an intrinsic DLT reversal (p. 10; Fig. 3a). Tier 2.
4. The AMR-based and PHE-based corrections give similar efficiencies (p. 10). Tier 2.
5. DC linewidth modulation gives positive efficiencies at all thicknesses (p. 11; Fig. 4c). Tier 2.
6. Non-torque voltages can produce an apparent sign reversal (Abstract; Conclusion). Tier 2.
7. "we show how to reliably determine the SOT efficiencies" (Abstract). Tier 2.
8. As Pt thickens, shunting reduces the torque signal and other contributions dominate (p. 10; Conclusion). Tier 2.

In the registry, items 4 (D-02) and 8 (F-03) are not marked as headline claims: item 4 is a supporting consistency statement in the body, and item 8 is a proposed mechanism that the main conclusions do not rest on.

## 8. Open questions

- Q-1: Why do the conventional values at 13 and 18 nm in Fig. 1b (−0.039, −0.149) differ from the "conventional" values in Fig. 3a (−0.071, −0.172)? (pp. 8, 11)
- Q-2: Do the AHE-PHE values (0.10 to 0.14) count as "similar" to the AHE-AMR values (0.06 to 0.09)? (p. 10)
- Q-3: Why does Fig. 3a have no AHE-PHE points at 3, 5 and 15 nm although transverse data for 5 and 15 nm are shown in Fig. 2? (pp. 9, 11)
- Q-4: Does Eq. 7 as printed reproduce Figs. 3a and 3b from the data of Fig. 2? (p. 6)
- Q-5: Where does the ratio of longitudinal to transverse non-torque voltage (device geometry) enter Eq. 7? (p. 6)
- Q-6: Does Fig. 3b carry information independent of Fig. 3a? (p. 10)
- Q-7: Do the DC-modulation magnitudes (0.034 at 18 nm) agree with the corrected values (0.07 to 0.13)? (pp. 11, 12)
- Q-8: Is the Py/Pt series a control for non-torque voltages when no angular or transverse data are shown for it? (pp. 8, 10)
- Q-9: What happened to the 7 nm point in Fig. 4c? (p. 12)

No text addressed to a reviewer or an AI system was found.
