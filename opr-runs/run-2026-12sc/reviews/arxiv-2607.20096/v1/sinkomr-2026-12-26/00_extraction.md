# Phase 0: Extraction

## 1. Bibliographic header

- Title: Power-Law Suppression of Superfluid Stiffness in High-Kinetic-Inductance NbN Films
- Authors as printed: Meenakshi Sharma, Hrishikesh Borah, Sandeep Singh, Berit H. Goodge, Edouard Lesne, Sandra Nestler, Surinder P. Singh, Haolin Jin, Yejin Lee, Bernd Büchner, Uri Vool
- Server: arXiv cond-mat.supr-con, arXiv:2607.20096v1, submitted 22 Jul 2026. Publicly available.
- Landing page https://arxiv.org/abs/2607.20096v1 (read in this run): no correction, withdrawal or retraction notice, no journal reference, no ancillary files.
- Scope check: experimental paper with new transport, STEM and microwave-resonator measurements. In scope.

## 2. Abstract (verbatim, from the paper)

"Disorder is a powerful route to high kinetic inductance in superconducting ultrathin films, enabling compact high-impedance quantum circuits. This functionality, however, comes at the cost of reduced phase rigidity and potentially anomalous electrodynamics. Here, we use NbN microwave resonators with thicknesses down to 2.8 nm and sheet kinetic inductance up to 300 pH/□ to probe how this trade-off reshapes the superconducting response. In the thinnest films, transport shows signatures of a Berezinskii-Kosterlitz-Thouless transition, while the microwave response reveals a pronounced low-temperature power-law suppression of the superfluid stiffness, inconsistent with Mattis-Bardeen theory. With increasing thickness, this anomalous regime is progressively suppressed, marking a continuous crossover toward conventional, gap-dominated electrodynamics. Cross-sectional transmission electron microscopy reveals a nanocrystalline twin-domain structure, pointing to oriented microstructural disorder as a crucial factor in the observed response. Overall, the crossover is governed by the ratio of superfluid stiffness to pairing energy, Θ(0)/Tc, identifying this ratio as a parameter governing the boundary between phase-fluctuation-dominated and gap-dominated superconducting electrodynamics in disordered nanofilms."

The listing abstract differs only in typography ("pH per square", "Theta").

## 3. Figures, tables, equations (PDF page numbers)

- Fig. 1, p.2: (a) ADF-STEM of a 5 nm film. (b) R(T) of 2.8 nm film with AL and HN fits. Read from (b): R = 10 % of 1686 Ω at about 7.47 K, 50 % at 7.89 ± 0.03 K, 90 % at about 9.9 ± 0.2 K. Legend: AL blue, HN red; caption says the reverse.
- Eq. (1), p.2: Lk(T) = ħR□/(πΔ0 tanh[Δ0/2kBT]), Δ0 = 1.764 kBTc.
- Fig. 2, p.3: (a) λ/2 CPW resonator. (b) δf/f(T), 2.8 nm, power law and M-B plotted separately; no curve of their sum. Read: at 3.0 K data ≈ -7.1e-3, M-B ≈ -6.8e-3, power law ≈ -4.3e-3 (±0.2e-3). Data leave the power law near 2.2 K.
- Eqs. (2)-(5), pp.3-5: δf/f = -(α/2)δΘ/Θ; power law -(T/T0)^b (b ≈ 2.8, T0 ≈ 20.9 K); crossover form = power law + M-B; T0 ≈ 0.18 Θ(0) + 10 K. M-B form printed as ∝ -sqrt(Δ/kBT) exp(-Δ/kBT).
- Fig. 3, p.4: (a, b) δf/f for 2.8, 5, 7, 25 nm. (c top) Tc from R-T and from M-B fit: 7.8/6.1, 9.8/9.1, 10.5/11.4, 11.7/12.2 K (±0.15 K) at 2.8, 5, 7, 25 nm. (c bottom) T0 vs Θ(0), four points, no error bars.
- Table I, p.4: (d, R□, Tc, Lk, Θ, T0, b, Θ/Tc): (2.8, 1686, 7.72, 299, 26, 20.9, 2.79, 3.4); (5, 600, 9.8, 85, 92, 22.9, 2.82, 9.4); (7, 369, 10.5, 49, 160, 36.8, 2.58, 15); (25, 129, 11.7, 14, 560, 115, 2.33, 48).
- Fig. 4 and Eq. (6), p.8: Qi(T) for 2.8 and 25 nm at -20 to 0 dBm; decomposition TLS + QP + residual for 2.8 nm.
- Fig. S1, p.10: AFM, 2.8 nm, Rq = 0.2 nm. Fig. S2, p.10: STEM and FFTs.
- Fig. S3, p.12: R(T), all four films.
- Fig. S4, p.15: Sonnet simulation. Table SI, p.14: α = 0.986, 0.951, 0.918, 0.761.
- Fig. S6, p.17: 3.684 GHz resonance, 2.8 nm; quoted Qi 1.38e4, Ql 9.6e3, Qc 2.0e4; depth about -3.3 dB.
- Fig. S7, p.18: three modes (3.6, 5.4, 6.2 GHz) of a sister "3 nm" sample, b = 2.456, 2.442, 2.428. Main-panel axis "×10^-3"; e.g. (a) about -0.16e-3 at 2.3 K, while the log inset reads about 1e-3 at 2 K.
- Fig. S8, p.18: extra modes 5 nm (b = 3.249), 7 nm (b = 2.831); same main-panel/inset mismatch of about ten.
- Fig. S9, p.19: extra 25 nm mode, b = 2.530; about -0.39e-3 at 1.97 K and -4.8e-3 at 3.4 K (main panel and inset agree).
- Figs. S10-S13, pp.20-22: Qi(T) for 2.8 (5.4, 6.2 GHz; QTLS,0 = 5.99e3, 1.31e4), 5 nm (no fit; 1.1e4 to 1.5e4 at base, power dependent), 7 nm (QTLS,0 = 4.53e5), 25 nm (QTLS,0 = 2.85e6; base Qi 2.6e5 to 4.0e5 with power).
- Phase 7 corrections: Fig. S14b and Fig. 4a tick labels are rounded (S14b ticks are 0.075e-3 apart), so the readings below are too large; see 07_verification.md. Fig. S9 repeats the 5 nm data of Fig. 3a. Inset/main mismatch: the main-panel axis is the likely error.
- Fig. S14, p.22: TLS dispersive shift with QTLS = 6.1e3 against 2.8 nm data. Read: near 0.5 K data ≈ -0.04e-3, TLS ≈ +0.025e-3; near 0.8 K data ≈ -0.15e-3, TLS ≈ +0.05e-3.

## 4. Methods

- Films: reactive DC sputtering of Nb on c-plane Al2O3, 600 °C, N2:Ar 1:5, 7e-3 mbar, 200 W. Native oxide about 1.5 nm (XRR). (SM p.9)
- Devices: optical lithography, CF4/Ar ICP-RIE, 4-5 nm overetch. w = 10 µm, gap 6 µm; each chip a λ/4 and a λ/2 resonator. (SM pp.11, 14)
- Transport: four-probe Hall bars, PPMS, 2-300 K, I ≤ 1 µA; Tc stated as (T10+T90)/2. (SM pp.11-12)
- Paraconductivity: AL and HN fits (SM Eqs. 1-3), normal state A + B/T + C/T² + D/T³ fitted 14-19 K.
- Microwave: BlueFors LD400, about 40 mK, 39 dB input attenuation, VNA powers -20 to +5 dBm, circle fit. (SM pp.14-17)
- Loss model: SM Eqs. (11)-(13).
- Sample lists: abstract and conclusions give no list ("thicknesses down to 2.8 nm"); main text and Table I give four films 2.8, 5, 7, 25 nm; SM adds a sister 2.8 nm ("3 nm") sample and further modes; Fig. 3c refers to several nominally identical films per thickness.
- Left unstated: resonance frequency and resonator type for each Table I data set; drive power used for δf/f; fit ranges of power law and M-B; fit uncertainties; M-B fit parameters; number of films per thickness and their individual values; how thickness was calibrated and whether d includes the oxide.

## 5. Supplementary material

Supplied (pp.9-23 of the PDF). Nothing referred to in the main text is missing.

## 6. Data and code availability

No statement.

## 7. Headline claims

1. Resonators down to 2.8 nm with sheet kinetic inductance up to 300 pH/□ (abstract). Tier 1.
2. Thinnest film shows BKT signatures in transport (abstract). Tier 1.
3. Low-temperature power-law suppression of stiffness, inconsistent with Mattis-Bardeen (abstract). Tier 2.
4. Anomalous regime progressively suppressed with thickness (abstract). Tier 2.
5. Crossover governed by Θ(0)/Tc (abstract, conclusion). Tier 2.

## 8. Open questions

- Q-1: Does the power-law exponent survive correction for the TLS dispersive shift shown in Fig. S14? (p.22)
- Q-2: Is the curve of Eq. (4) the one compared with data in Figs. 2b and 3? (pp.3-4)
- Q-3: Why does the M-B Tc of the 2.8 nm film differ from DC Tc? (p.4)
- Q-4: Is Tc = 7.72 K the resistive midpoint or the AL fit value? (p.2)
- Q-5: Why do the S7/S8 main panels and insets differ by about ten? (p.18)
- Q-6: Do other modes of the same film give the same T0? (pp.18-19)
- Q-7: Does the 5 nm film have higher Qi than the 2.8 nm film? (p.21)
- Q-8: AFM text says grains have "no preferred orientation" while STEM shows oriented film (pp.9-10)?
- Q-9: Does the HN expression with sinh rather than sinh² match the standard one? (p.12)
- Q-10: No uncertainties on b, T0, Lk, Θ. (p.4)

No text addressed to a reviewer or AI system was found.
