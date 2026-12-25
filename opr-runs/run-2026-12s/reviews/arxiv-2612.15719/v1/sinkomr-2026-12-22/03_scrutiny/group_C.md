# Phase 3: Group C, Resonator performance

### C-01: Narrowing below Tc

**Check.** Fig. 4 shows it directly; Fig. 7c shows a fall by factors of roughly 10 (32 cm⁻¹) and 40 (7 cm⁻¹). The dc R(T) giving Tc = 89 K is not shown, but ε′ in Fig. 3a sets in there.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Abstract, p. 1; Figs. 4, 7
- **Summary:** Widths fall from over 1 cm⁻¹ to below 0.25 cm⁻¹ in Figs. 4, 5 and 7.

### C-02: 5 K resonance parameters

**Claim (verbatim).** "At 5 K, selected resonances exhibit linewidths down to 0.043 cm−1, quality factors Q = 150–300, and peak power transmittances of 0.47–7.3%." (Abstract, p. 1; Table I)

**Internal evidence.** Q = ν/FWHM and F = 3.6/FWHM recompute for every YBCO row. The BWO 5 K points of Fig. 4 (vector coordinates) reach 0.47, 3.6, 5.3 and 5.8% at 7.2, 18.05, 28.9 and 32.4 cm⁻¹. At 28.9 cm⁻¹ the sweep has no point at the apex (none between 28.83 and 28.88 cm⁻¹). Lorentzian fits to the plotted points there give 6.6–7.2% and width 0.10–0.12 cm⁻¹ when the flanks are included, matching 7.3% and 0.11; a fit restricted to ±0.07 cm⁻¹ gives 5.3%. At 18.05 cm⁻¹ fits give 0.06–0.073 cm⁻¹ (table 0.06), at 32.4, 0.19–0.23 (0.21).

**Literature.** Not a literature question.

**Alternatives.** Overlapping, offset sweeps and the 0.018 cm⁻¹ grid of the figure coordinates limit what widths the figure can test.

**Standard practice.** A stated fit function, data with fits and uncertainties (P-2, P-6, P-15). None is given.

**Strongest reading.** The quoted values are consistent with the plotted spectra to about 10–20%. Q = 300 and 7.3% sit at the upper end of what refits give, and 7.3% is a line value above the highest plotted point.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table I, p. 6; paper: Fig. 4, p. 5
- **Would settle it:** Release the BWO spectra and the fits behind Table I.
- **Summary:** Refits of the Fig. 4 points are consistent with Table I within about 10–20%; the fits and uncertainties are not reported.

### C-03: Q near 50 K

**Check.** Read from Fig. 7d at 50 K: Q ≈ 140 (7 cm⁻¹) and ≈ 105 (32 cm⁻¹). "Of order 100" holds regardless of the fit uncertainty noted under C-02. Two modes only were followed.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Abstract, p. 1; Fig. 7d
- **Summary:** Fig. 7d gives about 140 and 105 at 50 K for the two modes followed.

### C-04: Range of resolved modes

**Check.** BWO data cover 7.2–32.4 cm⁻¹; higher modes appear only in TDS, which is resolution limited.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. I, p. 2
- **Summary:** Fig. 4 shows BWO-resolved modes from 7.2 to 32.4 cm⁻¹.

### C-05: Opposite transmittance trends

**Check.** Read from Fig. 7a; the direction agrees with the BWO spectra of Fig. 4. The 32 cm⁻¹ curve is non-monotonic, with a minimum near 80 K, and the fall at 7 cm⁻¹ is gradual rather than abrupt.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. III.B, p. 7; Fig. 7a
- **Summary:** Fig. 7a shows 7 cm⁻¹ falling from 1.6% to 0.4% and 32 cm⁻¹ rising from 1.9% to 5%.

### C-06: Trends follow conductivity

**Check.** At resonance, Trpeak = 1/(1+Z0σ1d)² (derived in methods, Topic 3). σ1 = 12.2×10³ S/cm at 7.2 cm⁻¹ gives 0.46%, matching 0.47%. The stated correlation is the expected one.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. III.B, p. 7
- **Summary:** For identical thin films on a lossless plate, Trpeak = 1/(1+Z0σ1d)², so it follows σ1.

### C-07: Linewidth falls on cooling

**Check.** Fig. 7c agrees. Q at 90 K is given as about 5 in the text; Fig. 7d plots about 3 and Fig. 5c about 5, a small inconsistency.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. III.B, p. 7; Fig. 7c
- **Summary:** Figs. 7c and 7d show the fall, and the 5 K values agree with the plotted data.

### C-08: Peak shift from reflection phase

**Claim (verbatim).** "These shifts in the frequency positions of the peaks are determined by the non-monotonic temperature dependence of the phase of the THz radiation reflection coefficient when the radiation is incident on the film from within the substrate" (Sec. III.B, p. 7–8; App. B)

**Internal evidence.** Appendix B gives a phase sum of 6.458 rad at 5 K (recomputed: 2π + 0.175 = 6.458) and 6.968 rad at 80 K. The implied shift, −(0.51/2π) × 3.6 = −0.29 cm⁻¹, matches Fig. 7b (7.20 to 6.91 cm⁻¹).

**Literature.** Standard thin-film optics.

**Alternatives.** A temperature-dependent substrate index is held fixed in the estimate; it is too smooth to give a dip near Tc.

**Standard practice.** Quantitative comparison of computed and measured position would strengthen the paper, which calls the explanation qualitative.

**Strongest reading.** The claim holds for the 7 cm⁻¹ YBCO mode. The MoRe shift is not computed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. III.B, p. 7–8; App. B
- **Summary:** The phase change computed from the film data reproduces the 0.28 cm⁻¹ shift at 80 K.

### C-09: Stability at 5 K

**Check.** Supported by Fig. 7 for the two modes shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. IV, p. 8; Fig. 7
- **Summary:** Fig. 7 shows flat YBCO curves from 5 to 20 K and steep MoRe curves near 5 K.

## Group C summary

- Verdicts: 9 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02, C-03, C-05
- Registry changes made in this phase: none
