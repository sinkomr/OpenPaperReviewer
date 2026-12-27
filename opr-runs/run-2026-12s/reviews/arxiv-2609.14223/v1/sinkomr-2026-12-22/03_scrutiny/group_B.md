# Group B: 43Ca spectra

### B-01: Single line at 80 K

**Check.** One narrow line with no resolved second peak, as expected for a single cubic Ca site. The 80 K trace is noisy, so a few-percent second site could hide.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1b
- **Summary:** Fig. 1b shows one narrow line at 80 K.

### B-02: Satellite absent above T*

**Claim (verbatim).** "A weak high-frequency satellite emerges, which is completely absent in the paramagnetic phase." (Results, p.3; Fig. 1b)

**Internal evidence.** The satellite near -12 kHz is clear at 10 K and faint at 50 K. The single paramagnetic trace (80 K) has visible noise, a narrower window and a different vertical scale. A weight of a few percent cannot be excluded by eye.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b
- **Would settle it:** Integrated intensity in the satellite window with its uncertainty above T*.
- **Summary:** Only one noisier 80 K spectrum is shown, so complete absence is not demonstrated.

### B-03: Satellite from anti-site disorder

**Claim (verbatim).** "Its negligible spectral weight is consistent with anti-site disorder" (Results, p.3)

**Alternatives.** A second Ca-containing phase would also give a weak extra line; XRD shows ~14% BaCO3 and therefore unaccounted Os and Ca. A magnetic or ordered minority phase could shift with temperature. The line is excluded from the moment analysis (p.8), and its weight is not quantified.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 1b, 5
- **Would settle it:** Quantify the weight and T1 of the satellite against temperature.
- **Summary:** Anti-site disorder is possible but a Ca-bearing secondary phase is not excluded.

### B-04: Curie-Weiss above T*, anomalies at T*

**Check.** K^-1 is linear from about 70 to 300 K and has a minimum near 50 K; the susceptibility changes near 50 K. The mean shift of about -74 kHz at 50 K (K = -0.32%) matches K^-1 of about 0.31 x10^3. The axis unit '1/%' is wrong by a factor of 100 and the sign is dropped (methods Topic 4).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1c
- **Summary:** Both show linear inverse behaviour and a change near 50 K.

### B-05: Mode-mean bifurcation

**Claim (verbatim).** "the mode and first moment track each other at high temperatures but bifurcate sharply below T ∗, indicating spectral skewness." (Results, pp.3-4; Fig. 2a)

**Check.** Read from Fig. 2a: mode minus mean is within about 0.6 kHz at 55-75 K, about 1 kHz at 49-50 K, about 4-4.5 kHz at 20-35 K and 2.5 kHz at 5 K. The separation grows gradually, not sharply, but the line is skewed below T*. No error bars are visible on the modes.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a
- **Summary:** Mode and mean separate by about 2.5 to 4.5 kHz below about 40 K.

### B-06: Skewness marks BLPS onset

**Claim (verbatim).** "the bifurcation identifies the onset of BLPS and multipolar order at the same temperature." (Results, p.4)

**Internal evidence.** A mean-mode difference shows an asymmetric line. It does not say which interaction makes it.

**Literature.** Cong et al. fitted 23Na powder spectra with both an EFG and an anisotropic Knight shift [C-001]. That separation is not done here.

**Alternatives.** An anisotropic shift in a powder, a distribution of hyperfine fields from static moments, or the field-induced polarization all skew a line with zero EFG. The paper notes that first-order quadrupole coupling alone gives symmetric powder spectra (p.5), so the skew itself points to magnetic anisotropy.

**Strongest reading.** The line becomes asymmetric in the ordered state, starting near T*.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a; Discussion p.5; C-001
- **Would settle it:** Powder-pattern fits with K and EFG tensors at several temperatures, or spectra at two fields.
- **Summary:** Line asymmetry also arises from anisotropic or distributed magnetic shifts without any EFG.

### B-07: Width increase

**Check.** 5.5-6 kHz above 55 K; about 20-22 kHz at 5-20 K. The 30 K point (26.6 kHz) is an unexplained outlier.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2b
- **Summary:** Plotted values show the increase.

### B-08: Width from fields and EFG

**Claim (verbatim).** "pointing to the combined onset of static internal fields and BLPS broadening (EFG ̸= 0) in the ordered state." (Results, p.4)

**Internal evidence.** The width rises below about 55 K. Nothing in Fig. 2 separates magnetic from quadrupolar width.

**Alternatives.** Static hyperfine fields alone account for it: with A of about -1.1 T/muB (my estimate, methods Topic 2), 20 kHz is a 7 mT spread, or about 0.006 muB if all transferred fields add. Muon data show static moments [C-006].

**Quantitative limit.** For I = 7/2, first-order quadrupole coupling gives a powder standard deviation of 0.77 nu_Q over all seven lines, so the measured width bounds nu_Q to about 26 kHz or less, if the satellites are inside the measured spectrum. If nu_Q were large enough to put every satellite outside it, only the central transition would be seen, and its second-order width would allow up to roughly 0.7 MHz (my estimate). The paper does not say which case applies.

**Strongest reading.** Static internal fields develop below T*.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b
- **Would settle it:** Two-field comparison of the width: the magnetic part scales with field.
- **Summary:** Broadening shows static local fields or shift distribution; no part of it is shown to be quadrupolar.

### B-09: Comparison with doped compound width

**Claim (verbatim).** "the width measured here ∼ 20 kHz is much smaller than the ∼ 500 kHz width measured by 23Na in Ba2Na0.10Ca0.90OsO6 at 5 K, after correcting for the different gyromagnetic ratios [21]." (Results, p.4)

**Literature.** Cong et al. (Fig. 1c) plot 23Na linewidths at x = 0.9 of about 1.2 MHz (5 K, 7 T) and 1.4 MHz (1.4 K, 11 T) [C-001, arXiv v2; read off the figure]. Scaling by gamma(43Ca)/gamma(23Na) = 0.254 gives about 0.31 MHz at 7 T and 0.35 MHz at 11 T. The 500 kHz at 5 K is not evident, and a 'linewidth' is not a standard deviation. 'Much larger' holds under any of these.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001
- **Would settle it:** State the value, field and width definition used.
- **Summary:** The doped line is much broader, but the 500 kHz value is not recoverable from the cited figures and compares different width measures.

### B-10: No large ordered dipole

**Check.** With my estimate A of about -1.1 T/muB, 1.65 muB would give fields of order MHz unless they cancel by symmetry at the Ca site; 20 kHz is observed. Neutron diffraction finds no such order [C-006, C-008]. The 'see Methods' analysis does not exist in Methods (methods Topic 2).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b; C-006; C-008
- **Summary:** A 1.65 muB ordered moment is excluded by the cited neutron and muon data and by the narrow line.

## Group B summary

- Verdicts: 5 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-05, B-06
- Registry changes made in this phase: none
