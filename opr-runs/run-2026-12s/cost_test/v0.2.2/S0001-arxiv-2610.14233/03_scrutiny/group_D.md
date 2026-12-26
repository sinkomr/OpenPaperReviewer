# Group D: Dephasing and spin-orbit lengths

### D-01: Spin-orbit scattering length L_so = 16.54 nm

**Claim (verbatim).** "we solve for BSO, and obtain the spin-orbit scattering length as Lso = 16.54 nm." (Sec. III, p. 10)

**Internal evidence.** Fig. 4b (200 °C film, read at 400 dpi) shows L_so = 14.3 ± 1 nm at 2.4 K, falling to 11 ± 1 nm at 9.9 K; the text gives one value, 16.54 nm, without temperature or uncertainty, 2–5 nm above every point of Fig. 4b. The extraction needs β_q = β − β_c with β_c = μ²B²; as written β_c is dimensionless and of the wrong sign in Eq. (1), but it is negligible: (μB)² at 2 T for μ = 16 cm² V⁻¹ s⁻¹ is 1 × 10⁻⁵, about 10⁻³ e²/h on 99 e²/h. So β_q ≈ β. Recomputed with Eq. (2) for L_so = 16.54 nm, L_e = 8.5 nm and Lφ = 123 nm: B_SO = 0.60 T, B_e = 2.28 T, Bφ = 0.011 T and β_q = 0.0285 e²/h T⁻²; the Phase 7 refit of the digitised 2.5 K trace of the 200 °C film gives β = 0.028 e²/h T⁻², so the L_so scale is self-consistent with the plotted fit. As β_q ∝ L_so⁴, a 15 % difference in L_so (14.3 against 16.54 nm) is a factor 1.8 in β_q, which a free-β fit to a 2 T curve does not fix tightly. No uncertainty is given.

**Strongest reading.** L_so is about 11–16 nm in the 200 °C film, constant to within about 30 % over 2.5–10 K; 16.54 nm quoted to four digits does not match Fig. 4b.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 10, Fig. 4b
- **Would settle it:** L_so with uncertainty for each film, and the fit parameters at each temperature.
- **Summary:** L_so is of the order of 11–16 nm and consistent with the fitted β; the quoted 16.54 nm is above the values in Fig. 4b.

### D-02: Lφ ≫ L_so, strong spin-orbit regime

**Check.** With the Fig. 4b values, Lφ/L_so = 120/14.3 = 8.4 at 2.4 K and 40/11 = 3.6 at 9.9 K (with the text's 16.54 nm and 47 nm, 2.8 at 10 K). Lφ > L_so holds across the range, as a factor of 3–8; "≫" is justified at the low end of the temperature range and less so at 10 K. Strong spin–orbit coupling in SnTe is not in question (heavy Sn and Te; the whole WAL phenomenology of this class rests on it). Reference [67] (cited for the criterion) is a paper on phase-coherence scaling in a Dirac semimetal and was not opened; the criterion Lφ > L_so is that of the original HLN theory.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Lφ exceeds L_so by a factor 3–8 at all temperatures in Fig. 4b.

### D-03: Exponent p = 0.7

**Check.** Fig. 3d reports p = 0.697 ± 0.027, 0.711 ± 0.023 and 0.723 ± 0.033. From the readings at the end points, 123 → 43 nm (200 °C) gives p = ln(123/43)/ln 4 = 0.76 and 134 → 48 nm (100 °C) gives 0.74, a little above the fits, as expected for a curved log–log dependence weighted by the interior points (with the text's 47 nm, the dashed fit value at 10 K, instead of the plotted 43 nm, the 200 °C slope is 0.69, equal to the fit). The fit range is 2.5–10 K (a factor of 4 in T, 10–11 points), and uncertainties are those of the fit only. The quoted "p = 0.7" is a fair summary of the three fits.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The three fitted exponents are 0.70–0.72 with stated uncertainties; end-point slopes of 0.74–0.76 agree within a few percent.

### D-04: Both electron–electron and electron–phonon dephasing, e–e dominant

**Claim (verbatim).** "Our intermediate value of p = 0.7 suggests that both mechanisms contribute to the dephasing, with electron-electron scattering playing the major role." (Sec. III, p. 10)

**Internal evidence.** The inference is from the single number p between the 2D e–e value (0.5) and the e–ph value (1) quoted by the paper. In two dimensions e–e scattering gives Lφ ∝ T^(−1/2); in three dimensions it gives Lφ ∝ T^(−3/4) (recalled from the standard theory as reviewed in Lin and Bird, C-010, which was not opened). The fitted exponents 0.697 ± 0.027, 0.711 ± 0.023 and 0.723 ± 0.033 differ from 0.75 by 2.0, 1.7 and 0.8 standard deviations, from 0.5 by 7 to 9 and from 1 by 8 to 13. At the upper end Lφ = 43–48 nm is comparable to the film thickness of 50 nm, so the film is not 2D throughout the fit window. One exponent over a factor of 4 in temperature does not discriminate a mixture of 2D e–e and e–ph dephasing from 3D e–e dephasing or from a saturating Lφ.

**Literature.** C-010 (recalled; not opened). The values 0.5 and 1 are as quoted by the paper.

**Alternatives.** 3D e–e dephasing; dephasing by magnetic or other scattering; a saturating Lφ at the lowest T.

**Strongest reading.** Lφ ∝ T^(−0.7) between 2.5 and 10 K; the exponent lies between the 2D e–e and e–ph values and also near the 3D e–e value, so the stated mixture is one possibility among others. The conclusion is hedged ("suggests").

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Fig. 3d, p. 10; C-010
- **Would settle it:** Lφ(T) over a wider temperature range and a thickness series, to see the crossover from 2D to 3D dephasing.
- **Summary:** The exponent is between the quoted 2D values and near the 3D e–e value, so the stated mixture is not unique.

## Group D summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
