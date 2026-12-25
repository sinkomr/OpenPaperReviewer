# Phase 3: Group D, Angular data and processing

### D-01: Fig. 3a sample label

**Claim (verbatim).** "In Figs. 3a-b, we present the M-dependent components of Ex and Ey terahertz fields as a function of the magnetic-field angle θH for RuO2(4)|Fe and RuO2(4)|Ni" (p. 10, Fig. 3a)

**Internal evidence.** Peak-to-peak from Fig. 3a: E_x = 25.5 + 18 = 43, E_y = 41 + 22 = 63. Fig. 3c (Fe): 92 and 88. Fig. 3d (Cu(2)|Fe): 43 and 64. Fig. 3b agrees with Fig. 3e (223 against 221), so the same definition of V_pp applies.

**Literature.** Not needed.

**Alternatives.** A different gain or session for Fig. 3a would not change the E_x/E_y ratio from 1.05 to 0.68.

**Standard practice.** P-12.

**Strongest reading.** Fig. 3b shows the Ni data; the waveforms in Fig. 3a appear to be those of the Cu(2)|Fe stack.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3a against Fig. 3c,d
- **Would settle it:** Corrected panel, or the raw waveforms of both Fe stacks.
- **Summary:** Fig. 3a amplitudes match the Cu(2)|Fe panel, not the Fe panel.

### D-02: Fe raw anisotropy

**Check.** Read from Fig. 3f: 91.8 and 87.7.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3f
- **Summary:** 91.8/87.7 = 1.047.

### D-03: Cu|Fe raw anisotropy

**Claim (verbatim).** "in RuO2(4)|Cu(2)|Fe, the peak amplitude of Ey is ~32% larger than that of Ex, corresponding to an anisotropy of opposite sign" (p. 10)

**Internal evidence.** Fig. 3g: E_x = 43.0, E_y = 64.3, so E_y/E_x = 1.50. The figure 32 to 33% is (E_y - E_x)/E_y, i.e. E_x is 33% smaller than E_y. The sign statement is correct.

**Literature.** Not needed.

**Alternatives.** Different definition; the other two percentages (5%, 11%) use the smaller or comparable denominator.

**Standard practice.** P-11.

**Strongest reading.** E_y exceeds E_x by about 50%.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3d,g
- **Would settle it:** State the definition.
- **Summary:** The plotted values give E_y about 50% larger than E_x.

### D-04: Ni raw anisotropy

**Check.** (221 - 199)/199 = 11%.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3h
- **Summary:** -199 against -221.

### D-05: Fe corrected response

**Check.** Fig. 4a: E_perp flat at 88, |E_par| ≤ 3, about 3% of E_perp. This depends on the correction discussed in D-06 and D-08.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a
- **Summary:** E_par stays within about ±3 of 88 units.

### D-06: Origin of Fe E_x-E_y difference

**Check.** Both effects are real and large in comparable stacks [C-004, C-005], but the paper gives no index or conductivity values, so the correction factor cannot be checked.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: pp. 11-12, S5 not supplied
- **Would settle it:** The S5 values and the correction factor.
- **Summary:** The measured indices, conductivities and correction factors are not shown.

### D-07: Angular forms in Cu|Fe and Ni

**Check.** The harmonic content is as stated in Fig. 4b,c.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4b,c
- **Summary:** Both shapes are visible; amplitude consistency is treated in D-08.

### D-08: Correction to magnetization frame

**Claim (verbatim).** "Accurate conversion from (Ex, Ey) to (E∥, E⊥) (inset of Fig. 4a), however, requires two experimental corrections" (p. 11)

**Internal evidence.** E_y/E_x before (Fig. 3) and E_perp(90°)/E_perp(0°) after (Fig. 4): Fe 0.955 to 0.998 (×1.04); Cu(2)|Fe 1.50 to 1.55 (×1.04); Ni 0.90 to 0.87 (×0.97). Reading uncertainty of the factor is about ±0.02. For the two effects the paper names (substrate birefringence, RuO2 conductivity), the y/x impedance ratio is set by the substrate and RuO2; an isotropic overlayer conductance can only move it toward 1, not across it, and the MOKE angle calibration does not rescale the axes. Separately, any conversion with principal axes x and y gives an E_par amplitude equal to half the E_perp modulation: Cu(2)|Fe 12 against 11.5, but Ni about 19 against 14 to 15. The inconsistency matters at the level of the effects discussed: with the Ni-direction factor, RuO2|Fe would have η near -0.04 instead of 0.

**Literature.** Jechumtál et al. [C-004] show these outcoupling terms can be large.

**Alternatives.** An unstated magnetization-magnitude or per-sample correction for Ni; a plotting or analysis error.

**Standard practice.** P-4, P-17: state per-sample factors and their uncertainty.

**Strongest reading.** Corrections are needed and applied; for Fe they give a flat response. The Ni result is not reproducible from the figures: applying the Fe factor to the Ni raw ratio would leave |η| near 0.03 instead of about 0.07 to 0.085.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3c-e, 4a-c
- **Would settle it:** The per-sample correction factors and raw waveforms for all three stacks.
- **Summary:** The correction moves E_y/E_x up for the Fe stacks but down for Ni, and Fig. 4c breaks the expected amplitude relation.

### D-09: Small-Cu behaviour

**Check.** Both components peak near 0.3 nm at about 100.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4d
- **Summary:** As plotted.

### D-10: Saturation of anisotropy

**Claim (verbatim).** "the anisotropy begins to develop above dCu≈0.6 nm and becomes nearly saturated around dCu≈2 nm" (p. 12, Fig. 4e)

**Internal evidence.** Onset near 0.6 nm is as plotted. η grows by about 45% between 2 and 4 nm.

**Literature.** Not needed.

**Alternatives.** None.

**Standard practice.** Say the growth slows.

**Strongest reading.** The rise of η slows above about 2 nm.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4e
- **Would settle it:** Data beyond 4 nm.
- **Summary:** η still rises from about 0.44 at 2 nm to 0.64 at 4 nm.

### D-11: EAC maximum near 2 nm Cu

**Check.** No main-text panel shows E_EAC against dCu.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 12 refers to S6
- **Would settle it:** Supplementary S6.
- **Summary:** Data are only in the supplement.

### D-12: Anisotropy parameter values

**Claim (verbatim).** "the absolute value of 𝜂 reaches as large as 0.6 in RuO2(4)|Cu|Fe but remains below 0.12 in RuO2(4)|Cu|Ni even for dCu up to 4 nm" (p. 14)

**Internal evidence.** Fig. 4b, RuO2(4)|Cu(2)|Fe(3): E_101/E_010 = 64.5/41.5 = 1.55, η = 23/106 = 0.22. Fig. 4d,e at dCu = 2 nm: E_101 about 87, E_010 about 34, η = 53/121 = 0.44. Fig. 3d raw data agree with 4b. The ratios are unit-free and differ far beyond reading error. Which amplitude measure Fig. 4d uses is not stated.

**Literature.** Not needed.

**Alternatives.** Different samples (wedge against uniform film) or a different amplitude measure (t = 0 against V_pp); neither is stated, and a factor of two between two samples of the same stack would itself limit the conclusion.

**Standard practice.** P-11: reconcile.

**Strongest reading.** As plotted in Fig. 4e,g, |η| reaches 0.6 in the Fe wedge and stays below 0.12 in the Ni wedge. The Cu(2)|Fe value differs between Fig. 4b (0.22) and Fig. 4e (0.44); the Fe stack is the more anisotropic on either value.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4b,d,e
- **Would settle it:** Waveforms from the wedge at dCu = 2 nm beside those of the uniform film.
- **Summary:** The values are as plotted in Fig. 4e,g, but Fig. 4e disagrees with Fig. 4b for the same nominal stack.

## Group D summary

- Verdicts: 5 Supported, 3 Partially Supported, 0 Unsupported, 2 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: D-05, D-08, D-12
- Registry changes made in this phase: none
