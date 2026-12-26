# Group C: Linewidth

### C-01: Thermal linewidth expression

**Claim (verbatim).** "In the thermal limit, the dominant contribution is Johnson-Nyquist noise 34,35, which leads to a full width at half maximum (FWHM) of the emission peak given by FWHM =" (p. 6)

**Internal evidence.** Prefactor: 4 pi (2e/h)^2 k_B = 40.6 MHz per Ohm per K, consistent with Figs. 3 and 4.

**Literature.** The Likharev-Semenov form for a sinusoidal junction carries (1 + I_c^2/2I^2) [C-002]; Nagaev gives the equivalent S(0) = 4(T/R)(R_d^2 - (U/2) dR_d/dI), valid for any current-phase relation [C-003].

**Alternatives.** -

**Standard practice.** P-25. At R = 3.0 Ohm and 5 GHz, Fig. 2d gives I_b near 4.3 uA with I_c near 2.5 uA, so the factor is about 1.18; hf/2k_BT near 0.8 raises the mixed-down term further. At R near 1 Ohm it is below 1.03.

**Strongest reading.** The expression holds for I_b >> I_c.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-002; C-003; paper: Fig. 2d
- **Would settle it:** Use the full expression and recompute T_el(R).
- **Summary:** The expression omits the down-conversion factor (1 + Ic^2/2I^2), which is not negligible at the largest R.

### C-02: FWHM independent of Ic

**Check.** FWHM 9.7 to 11.5 MHz and T_el 0.25 to 0.29 K, inside the error bars. A small rise is expected from R_d/R at I_b/I_c near 4.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a, 3b
- **Summary:** Any change is within the error bars.

### C-03: FWHM linear in Rd^2/R, matching expression

**Claim (verbatim).** "Figure 3c shows that the FWHM increases linearly with Rd2/Rtotal, in quantitative agreement with the expression above." (p. 6)

**Internal evidence.** Fig. 3c has no prediction line: the line joins the points, and T_el (Fig. 3d) is computed from the same widths, so agreement follows by construction. The ratio FWHM/(R_d^2/R) falls from about 9 to 6.3 MHz/Ohm. x reaches 11.4 Ohm while R_total <= 3.0 Ohm. From Fig. 2d, V_tg,sh = -1.8 V (R near 3.0 Ohm) at V_JJ = 10.3 uV (5 GHz): R_d = dV/dI near 3.5-3.8 Ohm, so x = 4-4.8 Ohm; sinusoidal RSJ with I_c = 2.5 uA gives 4.6. x = 11.4 at R = 3 would correspond to V_JJ near 4.5 uV (about 2.2 GHz). The frequency and bias of Fig. 3c are not stated. Separately, Fig. 2e widths at 5.0 GHz (about 22 MHz at 0.9 Ohm, 47 at 1.8, 71 at 2.7) are about twice what Fig. 3 gives at the first two resistances (about 10 and 20 MHz) and about 1.5 times at the third.

**Literature.** Formula: see C-01.

**Alternatives.** Instrumental width (RBW) adds an offset at small x; a different bias frequency for 3c; Fig. 2e taken at a higher bath temperature. None is excluded.

**Standard practice.** P-3, P-24, P-27.

**Strongest reading.** The FWHM rises monotonically with R_d^2/R_total as plotted.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c, 3d, 2d, 2e
- **Would settle it:** A table of bias current, V_JJ, R_total, R_d and FWHM for each point of Figs. 3c,d, and the conditions of Fig. 2e.
- **Summary:** Monotonic rise is shown; the agreement is not independent of the data and the abscissa is not reproduced from the I-V curves.

### C-04: Linewidth quantitatively described by JN noise

**Claim (verbatim).** "We further show that the emission linewidth is quantitatively described by Johnson-Nyquist noise at the electron temperature." (Abstract; p. 2; Conclusions)

**Internal evidence.** Above T_bath of about 0.5 K, T_el = T_bath and FWHM/T_bath is 38-41 MHz/K, i.e. R_d^2/R near 0.97 Ohm, matching the resistance at V_tg,sh = 3 V. This is a genuine, parameter-light test. Elsewhere T_el is defined by the formula, so it cannot test it. The 8 MHz RBW is comparable to the 10-13 MHz widths and no treatment is described.

**Literature.** The Likharev-Semenov thermal linewidth is established theory [C-002].

**Alternatives.** Instrumental broadening; bias-source noise; external noise; heating (indistinguishable from the others without an independent T). With a Gaussian 8 MHz filter (assumed shape) a measured 10 MHz Voigt width corresponds to a 3.5 MHz Lorentzian, 12.5 MHz to about 7 MHz, 20 to 16.6, 40 to 38. The Fig. 2b wings (0.16 of peak at 10 MHz) are heavier than that Voigt (0.10) and lighter than a 9.8 MHz Lorentzian (0.19), so how much correction applies is not determined from the paper.

**Standard practice.** P-24, P-26.

**Strongest reading.** At V_tg,sh = 3 V and T_bath above about 0.5 K, the width agrees with thermal noise at the bath temperature.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; p. 9
- **Would settle it:** Lineshape fits with the measured filter response (or a narrow RBW), and FWHM vs T_bath at several shunt settings.
- **Summary:** An independent check exists only at one shunt setting above about 0.5 K; below that T_el is inferred from the width itself.

### C-05: No excess noise

**Claim (verbatim).** "This confirms that the linewidth is governed by Johnson-Nyquist noise at the electron temperature, with no evidence of excess noise within our experimental resolution." (p. 6; Conclusions)

**Internal evidence.** At base temperature T_el is the free quantity, so excess width reads as higher T_el. T_el there is 0.31 K (Fig. 4b) against 0.20-0.23 K (Fig. 3d) and a model value near 0.17 K. Resolution is coarse: spread on T_el in Fig. 3d spans a factor of several. The Fig. 4 agreement at 0.5 K and above (19.6 MHz measured against 19.7 thermal at 0.5 K) bounds a temperature-independent Lorentzian excess to within the error bars. It does not bound instrumental or other Gaussian-like broadening at base temperature, which adds much less to a broad line (an 8 MHz Gaussian adds about 7 MHz to a 3.5 MHz line and under 2 MHz to a 38 MHz line).

**Literature.** Low-frequency noise sets Josephson linewidth [C-002].

**Alternatives.** 1/f and bias noise, RBW, external radiation: none measured.

**Standard practice.** P-9, P-26.

**Strongest reading.** No excess beyond the error bars at T_bath above about 0.5 K for V_tg,sh = 3 V.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d, 4b
- **Would settle it:** Independent electron thermometry at base temperature under the same bias.
- **Summary:** Excess noise at base temperature would be absorbed into the fitted T_el; only the high-temperature data can bound it.

### C-06: FWHM rises with bath temperature

**Check.** 12.7, 12.1, 12.5 MHz up to about 0.2 K (flat within error), then monotonic to 70 MHz at 1.8 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4a
- **Summary:** Flat at the lowest temperatures, then rising to 70 MHz.

### C-07: Above shot-noise limit, so thermal

**Claim (verbatim).** "Across the full temperature range, the measured linewidth remains well above the shot-noise limit estimated from Ib 31,36,37, confirming that the emission linewidth is dominated by thermal noise rather than shot noise" (p. 7)

**Internal evidence.** Shot-noise width 2 pi e (2e/h)^2 R_d^2 I = 0.235 MHz per Ohm^2 per uA; about 2.6 MHz at 1 Ohm, 11 uA, consistent with the shaded region.

**Literature.** -

**Alternatives.** At low T the excess over shot noise could be instrumental (8 MHz RBW) or external.

**Standard practice.** P-9.

**Strongest reading.** Shot noise is not the main source.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a
- **Would settle it:** As for C-04.
- **Summary:** Shot noise is excluded as dominant; exceeding it does not show the remainder is thermal at low temperature.

## Group C summary

- Verdicts: 2 Supported, 5 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-03, C-04, C-05
- Registry changes made in this phase: none
