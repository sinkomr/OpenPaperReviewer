# Phase 0: Extraction

## 1. Header

- Title: Phase calibration of quantum oscillations in the magnetostrictive coefficient using the topological antiferromagnet YbMnBi2
- Authors as printed: Qin Deng, Long Zhang, Zeyu Li, Ying Zhu, Shuai Wu, Yan Liu, Aifeng Wang, Yu Pan, Yisheng Chai
- Server and identifier: arXiv:2608.25656v1 [cond-mat.str-el], 26 Aug 2026; PDF dated 27 August 2026; 7 pages; publicly available
- Landing page (https://arxiv.org/abs/2608.25656v1, opened 2027-01-02): only v1 listed; no withdrawal or correction notice seen; no journal reference; no ancillary files

## 2. Abstract (verbatim)

"The Berry phase accumulated along a cyclotron orbit encodes important information about electronic band topology and is commonly inferred from the phase of quantum oscillations. Measurements of the ac magnetostrictive coefficient have recently emerged as a sensitive thermodynamic probe of quantum oscillations, but the phase offset has not been experimentally calibrated. Here, using the topological antiferromagnet YbMnBi2, we calibrate this offset by directly comparing quantum oscillations in magnetization with those in the ac magnetostrictive coefficient. Measurements of both responses on the same single crystal reveal a single fundamental frequency of approximately 160 T in fields up to 14 T, enabling a direct phase comparison free from ambiguities associated with multiple frequencies. We observe an approximately π/2 relative phase shift between the two oscillatory responses, consistent with the Maxwell relation linking the magnetostrictive coefficient to the stress derivative of magnetization. Our results establish the appropriate phase needed to extract cyclotron-orbit phase information from quantum oscillations in the ac magnetostrictive coefficient."

The listing abstract is the same text.

## 3. Figures, tables, equations

- Eqs. 1–4 (p. 1): LK magnetization and magnetostriction, dε/dB, Maxwell relation. Eqs. 5 (p. 2, ME voltage), 6–9 (p. 4, fit functions), 10–16 (p. 6, appendix).
- Fig. 1 (p. 3): ME schematic, crystal structure, DFT+SOC bands and Fermi surface.
- Fig. 2 (p. 4): (a,d) raw M(B), V_ME(B) at 3 K, B∥c; (b,e) FFT, peaks 159.2 T and 156.8 T; (c,f) LK fits vs 1/B, window about 0.0735–0.125 T^-1 (M) and 0.0725–0.160 T^-1 (V_ME); (g,h) T dependence 1.8–20 K; (i) mass fit at 12.4 T, m* = 0.22 m0. Curves in (c,f) are vector objects; their axis coordinates were read from the PDF (reading uncertainty well under 0.001 T^-1).
- Table I (p. 5): M: C 0.81(4), F 159.10(9) T, φ 0.49(2)π, T_D 16.99(5) K. V_ME: C 6.40(7)e-4, F 157.05(2) T, φ 0.88(1)π, T_D 8.88(4) K.
- Fig. 3 (p. 5): thermopower S_xx at 6.5 K, −10° to 15°. (c) F: minimum about 159.3 T at 0–5°, maximum about 161.1 T at 15°. (d) phase factor: about 0.58π (−10°), 0.70 (−5°), 0.63–0.68 otherwise (read from the panel at 400 dpi, ±0.01π).

## 4. Methods

- One crystal, 2.8 × 1.5 × 0.2 mm^3, Bi self-flux (p. 2); "The same crystal was used for the magnetization, magnetostrictive-coefficient and thermopower measurements" (p. 2). Abstract: "on the same single crystal". Figures 2 and 3 show data for this one crystal.
- M: PPMS DynaCool VSM. ac magnetostrictive coefficient: 14 T Oxford cryostat, sample bonded with Ag epoxy to 0.2 mm [001] PMN-PT poled at 550 kV/m; 1 Oe ac field; lock-in; sign calibrated "beforehand". Thermopower: same Oxford cryostat, homemade rotator (p. 2).
- DFT: VASP, PBE+U (3 eV), 500 eV, 13×13×7 (p. 2).
- Analysis: background subtraction, FFT, LK fits with m* fixed at 0.22, four free parameters (C, F, T_D, φ) (p. 5).
- Not stated: ac frequency; lock-in reference phase and quadrature channel; background-subtraction procedure for M, V_ME and S_xx; field sweep rates and directions; fit windows; how Table I uncertainties were obtained; how the sign of V_ME was calibrated; the fit function used for S_xx; field calibration of the two magnets.

## 5. Supplementary material

None supplied; the text refers to none. The Appendix is in the PDF.

## 6. Data and code availability

No statement.

## 7. Headline claims

1. The phase offset of the ac magnetostrictive coefficient had not been calibrated experimentally (Abstract; p. 2). Tier 2.
2. Both probes show a single fundamental frequency near 160 T up to 14 T (Abstract, Conclusions). Tier 1.
3. The comparison is free from multiple-frequency ambiguities (Abstract). Tier 2.
4. Theory predicts a ±π/2 relative phase (p. 2; Conclusions). Tier 1.
5. An approximately π/2 relative phase shift is observed (Abstract, p. 5, Conclusions). Tier 2.
6. The results establish the phase needed to extract cyclotron-orbit phase information (Abstract, Conclusions). Tier 2.

## 8. Open questions

- Q-1 The Table I frequencies differ by 2.05 T; what phase does that difference accumulate over the fit window? (p. 5)
- Q-2 Is the frequency mismatch compatible with the misalignment explanation, given Fig. 3c? (pp. 3, 6)
- Q-3 Can "restricted field window and slowly varying terms" account for 0.11π? (p. 5)
- Q-4 Why do the Dingle temperatures differ by a factor of about 2 on one crystal at 3 K? (Table I)
- Q-5 How were the phase uncertainties obtained? (Table I)
- Q-6 Is V_ME's phase free of instrumental offsets (lock-in phase, sweep lag)? (p. 2)
- Q-7 Does ref. [20] report quantum oscillations up to 9 T? (p. 2)
- Q-8 Do refs. [29,30] support m* = 0.24 and the pocket assignment? (pp. 3–4)
- Q-9 What causes the non-monotonic M(B) with a maximum near 5 T? (Fig. 2a)
- Q-10 Refs. [38–40] are listed but not cited in the text. (p. 7)
- No text addressed to a reviewer or AI system was found.
