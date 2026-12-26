# Extraction

## 1. Bibliographic header

- **Title:** Electrothermal behavior of superconducting nanowires buried in a commercial CMOS process
- **Authors:** Mohamed Gharib, Leonid Popryho, Salma Abdelzaher, Tejas Guruswamy, Tomas Polakovic, Umeshkumar Patel, Orlando Quaranta, Thomas Cecil, Clarence Chang, Yu-Sheng Chen, Thomas H. Swift, Grayson M. Noah, Alberto Gomez-Saiz, John J. L. Morton, M. Fernando Gonzalez-Zalba, Antonino Miceli, Inna Partin-Vaisband
- **Server:** arXiv:2609.35624v1 [physics.ins-det], 28 Sep 2026 (paper dated 29 September 2026). Comment on the listing: "Submitted for publication in Applied Physics Letters (APL)". Publicly available.
- **Notices:** none on https://arxiv.org/abs/2609.35624v1 (one version; no ancillary files).

## 2. Abstract (listing text, which matches the PDF apart from typesetting)

> Superconducting films native to a commercial CMOS process enable co-integration of superconducting devices (high-kinetic-inductance elements and nanowire detectors) with cryogenic CMOS on one monolithic die. Such films are buried in the front-end-of-line, beneath the back-end-of-line metal stack, an environment that might quench a self-heated hot spot. Current-voltage characteristics are reported for titanium nitride (TiN) nanowires in the polycrystalline-silicon resistor layer of a 22 nm FD-SOI process, and measured retrapping currents are compared with thermal models for longitudinal conduction to the contacts and interfacial phonon cooling into the stack. The wires are strongly hysteretic, with switching-to-retrapping current ratios I_sw/I_r of 7.4-9.8, sustaining a normal hot spot. For two wires of length ell = 50 micrometers and widths W = 0.50 and 1.00 micrometers, over bath temperatures T_b = 0.15-1.19 K, I_r follows the interfacial form (T_hs^n - T_b^n)^(1/2) with n = 4 (T_hs, the effective hot-spot temperature), and is strongly inconsistent with the (T_hs - T_b)^(1/2) constant-kappa longitudinal-conduction limit; free-exponent fits give n = approximately 4.8-5.0. An effective cooling coefficient Sigma_K = 7.9(3) W/(m^2 K^4) describes the data: 31(21) times below the acoustic- (diffuse-) mismatch value for a single clean interface, and approximately 12 times below the lowest previously reported comparable nanowire coefficient. The model-based film thermal conductivity is kappa = approximately 20 mW/(m K). Across lengths ell = 1-50 micrometers, I_r matches neither ell^(-1) of pure longitudinal conduction nor ell^0 of pure interfacial cooling; a two-channel model reproduces I_r(ell) with crossover length ell* = approximately 3.5 micrometers predicted, to an O(1) prefactor, from Sigma_K and kappa.

## 3. Figures, tables, equations

- **Fig. 1 (p. 2):** schematic cross-section (not to scale).
- **Fig. 2 (p. 3):** I-V, l = 50 um, Tb = 0.15 K. W = 0.5 um: Isw 1.055 uA, Ir 0.109 uA. W = 1.0 um: Isw 1.590, Ir 0.219 uA. Plateau maxima in text: Isw 1.065 and 1.615 uA; ratios 9.8, 7.4.
- **Fig. 3 (p. 3):** Ir/Ir(0.15 K) vs Tb, 31 points per width, with n = 1, 2, 4 fits. Markers read from PDF vector coordinates (reading error under 0.001); they fall on steps of about 1.6 % (W = 0.5 um). At 1.18 K: 0.55 and 0.57.
- **Fig. 4 (p. 4):** point-wise SigmaK (log axis), 7.9 +/- 0.3 W/(m^2 K^4); lines at 243 and 164.
- **Fig. 5 (p. 5):** Ir vs l at 0.15 K, l = 1, 2, 5, 10, 15, 20, 30, 50 um (vector coordinates): W = 0.5: 0.485, 0.290, 0.155, 0.110, 0.106, 0.106, 0.104, 0.103 uA; W = 1.0: 0.923, 0.568, 0.291, 0.229, 0.213, 0.210, 0.207, 0.205 uA.
- **Eq. (1)** contact-cooling retrapping current, prefactor 4; **Eq. (2)** areal cooling, n = 4; unnumbered SigmaK extraction; **Eq. (3)** eta = 0.92 um; **Eq. (4)** I = I_int sqrt(1 + (l*/l)^2); **Eq. (5)** l* with prefactor 2, 3.5 um.
- **Text values:** Tc = 1.2 K, t = 3 nm (assumed), R_sq = 492 ohm/sq (p. 3); Ths = 1.304, 1.314, mean 1.309 K (p. 3); n = 4.81(24), 4.96(17) (p. 3); kappa(Tc) = 19.9 mW/(m K) (p. 4); ideal stack 62.8 / 51.4 (p. 4); SigmaK with Ths = Tc about 12, spreading length 234 um, Te - Tph 31 mK (p. 5). No tables.

## 4. Methods

- **Samples:** abstract and p. 3: two wires, l = 50 um, W = 0.50 and 1.00 um, "on one die". p. 4: length series l = 1-50 um at both widths, 0.15 K, from Ref. 24. Summary: "TiN nanowires". Figs. 2-4 show the two 50 um wires; Fig. 5 the series.
- **Measurement:** four-point I-V; Isw and Ir are the largest positive currents inside a zero-voltage band of 2 % of full scale; Tb 0.15-1.19 K.
- **Analysis:** fits of Ir = C (Ths^n - Tb^n)^1/2; point-wise SigmaK with common Ths; Eq. (4) with two free parameters per width.
- **Left unstated:** cryostat, thermometry, filtering, current source, sweep rate and step, number of sweeps, how R_sq and Tc were obtained, poly-resistor variant, drawn versus electrical width, fit weighting, substrate model, stack layers, electron-phonon coupling value.

## 5. Supplementary material

None supplied and none referred to.

## 6. Data and code availability

"The data that support the findings of this study are available from the corresponding authors upon reasonable request." No code statement.

## 7. Headline claims

A-05 hysteresis (tier 1); B-01 constant-kappa rejection (2); B-02 n = 4 form (2); B-05 SigmaK = 7.9 (2); C-06 vertical phonon cooling into the stack (2); D-01 kappa about 20 (2); D-04 neither length limit (2); D-05 two-channel model and l* (2).

## 8. Open questions

- Q-1 Which TiN variant is this, given Tc = 1.2 K against 0.75 and 1.1 K elsewhere? (p. 3)
- Q-2 Why do the 50 um points of Fig. 5 differ from Fig. 2? (p. 5)
- Q-3 What electron-phonon coupling gives Te - Tph = 31 mK? (p. 5)
- Q-4 Is kappa(Tc) the right average for Eqs. (3) and (5)? (pp. 2, 4)
- Q-5 Why is the prefactor 2 in Eq. (5) and 4 in Eq. (1)? (pp. 2, 4)
- Q-6 How well does the Ths = Tc alternative fit? (p. 5)
- Q-7 What are the inputs of the 62.8 / 51.4 and 234 um calculations? (pp. 4, 5)

No text addressed to a reviewer or AI system was found.
