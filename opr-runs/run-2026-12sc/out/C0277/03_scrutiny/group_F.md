# Group F: limits and significance

### F-01: Frequentist limits down to 1.3 × KSVZ

**Claim (verbatim).** "We set robust Frequentist 90% confidence-level exclusion limits on the axion–photon coupling down to 1.3 times the KSVZ coupling" (abstract)

**Internal evidence.** Fig. 4c: the Frequentist envelope reaches 1.28 near 15.83 µeV (pixel reading ±0.03). SNR target 5 with threshold 3.718 gives 5 − 3.718 = 1.282, the one-sided 90% point. Independent radiometer estimate (calc_sensitivity.txt): with Q0 = 2×10^5, β = 2, T_sys = 0.38 K, 780 s per 20 kHz step, η = 0.76, ρ_a = 0.45 GeV/cm³, and assumed C = 0.56, field average 7.3 T and axion linewidth 4.5 kHz, g/g_KSVZ ≈ 1.6 at SNR 5, against a reported median of 1.7. Varying the assumed values (6.9–8 T, C 0.45–0.65, linewidth 3.2–6 kHz) gives 1.4–1.75.

**Literature.** Method as in the programme's earlier searches [C-004].

**Alternatives.** Missed signal through over-filtering or an unnoticed gain error would weaken the limit; η is applied and candidates were rescanned (E-02, E-05).

**Standard practice.** C, field average and uncertainty would be stated (P-3, P-9).

**Strongest reading.** The limits are of the size the stated hardware should deliver, assuming ρ_a = 0.45 GeV/cm³ and a virialized line shape.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Figure agrees and a radiometer estimate reproduces the level; conditional on the assumed local density.

### F-02: median 1.7 × KSVZ

**Check.** Pixel median of the Frequentist envelope is 1.74.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Matches the figure.

### F-03: Bayesian KSVZ-level sensitivity

**Claim (verbatim).** "while a complementary Bayesian analysis achieves KSVZ-level sensitivity." (abstract)

**Internal evidence.** Fig. 4c, gray envelope with narrow gap lines excluded: median 1.55, 1st percentile 1.12, minimum 1.06 (pixel reading ±0.03). The body says peak sensitivity reaches g ≈ g_KSVZ; the Fig. 4 caption says "reaching the KSVZ benchmark".

**Literature.** A total prior update of 0.1 corresponds to 90% exclusion [C-005]; so the gray curve is an exclusion at that level, comparable with the red one.

**Alternatives.** Not interpretive.

**Standard practice.** Quote the median and best values (P-11, P-20).

**Strongest reading.** At its best isolated frequencies the Bayesian limit comes within about 10% of KSVZ; typically it is 1.55 × KSVZ, about 10% below the Frequentist curve. KSVZ itself is not excluded anywhere.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c; C-005
- **Would settle it:** The tabulated Bayesian limit: minimum, median, and any interval at or below 1.
- **Summary:** The gray curve does not reach 1; median is about 1.55 and the best bins about 1.06.

### F-04: factor of 60 over previous limits

**Check.** Read from the Fig. 4c inset, the earlier RBF/UF limit near 15.6 µeV is about 5×10^-13 GeV^-1 (±30%) against (0.7–1.1)×10^-14 here, a ratio of roughly 45–70. The 1989 experiment in the [23] group covered up to 16.3 µeV [C-006]. The ratio is in coupling, not in scan rate, and its normalization (ρ_a) is not stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Consistent with the inset; a coupling ratio, read from a log plot.

### F-05: dip explained by the T_sys spike

**Check.** g scales as √T_sys: √(1.15/0.39) = 1.7, taking 1.74 to about 3.0, as seen (≈3.2). The position is inconsistent in the text: 3.77 GHz is 15.59 µeV and 15.63 µeV is 3.78 GHz.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Size and place agree with the noise spike; the quoted mass and frequency differ slightly.

### F-06: search range

**Check.** 3.700 and 3.833 GHz convert to 15.30 and 15.85 µeV; Fig. 4 covers the range, less the masked windows.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Conversion and figures agree.

### F-07: HTS compensates modest magnet volume

**Claim (verbatim).** "These results demonstrate that high-quality-factor HTS technology effectively compensates for modest magnet volumes (B 2 V )" (p. 4)

**Internal evidence.** Scan rate goes roughly as Q_L at fixed other quantities, so a Q gain of 2–4 (C-01) buys that factor. No comparison with a larger-volume experiment is made.

**Literature.** Not needed.

**Alternatives.** Not applicable.

**Standard practice.** P-11.

**Strongest reading.** The HTS walls plausibly raised the scan rate by a factor of a few over copper walls, which offsets a similarly modest deficit in B⁴V² only.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** C-01
- **Basis:** paper: Figs. 2, 4
- **Would settle it:** A stated scan-rate comparison with a copper cavity at equal target sensitivity.
- **Summary:** Gain is a factor of a few; "compensates" is not quantified.

### F-08: Bayesian framework citation

**Check.** [26] presents the prior-update framework and applies it to haloscope data with rescans [C-005].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The source describes the method as cited.

## Group F summary

- Verdicts: 6 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
