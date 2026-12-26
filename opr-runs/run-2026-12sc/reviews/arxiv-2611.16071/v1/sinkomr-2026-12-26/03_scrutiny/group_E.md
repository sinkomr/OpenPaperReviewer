# Group E: Pulse amplitude

### E-01: Amplitude falls with field

**Check.** Fig. 4a: peaks 1.76, 1.65, 1.50, 1.24 and 0.60 V at 0, 0.1, 0.25, 0.5 and 1.5 T; Fig. 4b continues to 0.30 V at 3 T.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Read directly from Fig. 4.

### E-02: Fall time shortens

**Check.** Fig. 4a shows faster decay with field, very strongly at 1.5 T, where the pulse is over by 6 ns against tens of ns at 0.5 T. No values are in the main text. The abrupt change of shape at 1.5 T is not explained; a simple L_k/50 Ω reset [C-013] would not by itself shorten so much.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Visible in Fig. 4a.

### E-03: Rise time lengthens

**Check.** Rise times cannot be resolved in Fig. 4a; the values are in Supplementary Fig. S3, which was not available.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 4, reference to Supplementary Fig. S3
- **Would settle it:** Supplying Supplementary Fig. S3.
- **Summary:** Evidence is in an unavailable supplement.

### E-04: Current scale determines amplitude

**Claim (verbatim).** "The same field-dependent current scale also determines the electrical pulse amplitude, linking high-field detector operation directly to readout performance." (Abstract; p. 4; Fig. 4b)

**Internal evidence.** Fig. 4b and 4c overlay amplitude and I_DCR,200 on separate axes. A straight-line fit gives V = 0.074 V/µA × (I − 3.2 µA) for the field series (rms 0.035 V) and 0.065 V/µA × (I + 0.7 µA) for the temperature series, so both are close to linear, as Eq. 1 allows. The orientation of Fig. 4b is not stated. Its currents match the 22.6° trace of Fig. 2a (rms 0.27 µA) and not the 90° trace (rms 5.5 µA): at 1 T, 12.6 µA against 8.4 µA. The bias current at which the pulses were recorded is not stated.

**Literature.** Eq. 1, pulse amplitude proportional to I_bias − I_ret, is given by Kerman et al. [C-013].

**Alternatives.** The amplitude falls about sixfold from 0 to 3 T while the current scale falls from 27 to 7 µA, so the pulses cannot all have been taken at one bias; the bias evidently followed the current scale, and Eq. 1 then gives the correlation. That supports the mechanism the claim names. The rule used to set the bias is not stated, so the proportionality cannot be checked.

**Standard practice.** State bias current, orientation and number of pulses; test amplitude against I_bias directly (P-15).

**Strongest reading.** Up to 3 T at one unstated orientation, and from 2.5 to 7 K, amplitude falls in step with I_DCR,200. The usual mechanism (amplitude set by the bias one can apply) makes this expected, but the link to high-field readout above 3 T is not measured.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a, Fig. 4, p. 3–4; C-013
- **Would settle it:** Amplitude versus bias current at several fields and angles, with the bias and θ stated, up to the highest usable field.
- **Summary:** The mechanism is expected from Eq. 1, but the correlation is shown only to 3 T, with bias rule and orientation unstated.

### E-05: Little consequence for normal operation

**Check.** At 0.25 T the peak is 1.50 V against 1.76 V at zero field, far above the 100 mV threshold. This holds whatever the unstated orientation is, unless the perpendicular loss were much larger than at any plotted field.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Amplitude stays well above threshold in the normal range.

### E-06: Temperature series

**Check.** Fig. 4c: both fall monotonically from 2.19 V, 34 µA at 2.5 K to 0.35 V, 5.6 µA at 7 K. The separate axes are scaled for overlap, but a linear fit holds (E-04).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Shown directly.

### E-07: Contours as amplitude boundaries

**Claim (verbatim).** "this correspondence provides the basis for using the constant-current contours in Figs. 2(b) and 2(c) as approximate pulse-amplitude operating boundaries." (p. 4; Fig. 2b, 2c)

**Internal evidence.** The orange contour is labelled a measured 250 mV amplitude. The lowest amplitude plotted in Fig. 4 is 0.29 V, the field series stops at 3 T, and the contour reaches 11.4 T; no data behind it are shown. Reading I_DCR,200 from Fig. 2a at the 4 K contour points gives 5.3–6.8 µA, so the contour is not exactly a constant-current line (±13 %). The field-series fit puts 0.25 V at 6.5 µA; the temperature-series fit at 3.1 µA.

**Literature.** No source bears on it.

**Alternatives.** The contour may come from amplitudes recorded in the angle sweeps; the paper does not say.

**Standard practice.** Show the data or say how the contour was built (P-5).

**Strongest reading.** Near the 4 K contour, a current level of roughly 5–7 µA goes with about 250 mV.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b, Fig. 4, p. 4
- **Would settle it:** The pulse amplitudes behind the orange contour.
- **Summary:** The 250 mV data are not shown; the contour is only roughly a constant-current line.

## Group E summary

- Verdicts: 4 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: E-01, E-04, E-06
- Registry changes made in this phase: none
