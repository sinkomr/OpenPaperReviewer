# Group D: vertical profiles and angles

### D-01: the differing profile

**Claim (verbatim).** "one profile (Capacitor pad of device 4) is significantly different" (Sec. III.B)

**Internal evidence.** In Fig. 4a devices 1, 2 and 4 nearly coincide, reaching about 400 nm; the profile that differs (ending near 280 nm with a lower slope) is in device 3's colour. In the lower panel device 6 also differs. The Fig. 4c profile, labelled device 2, tops out near 265 nm, unlike device 2's 400 nm in Fig. 4a.

**Literature.** Not needed.

**Alternatives.** Colour mix-up in figure or text.

**Standard practice.** (P-8)

**Strongest reading.** One capacitor profile differs strongly, apparently device 3.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a
- **Would settle it:** Check the legend against the data.
- **Summary:** The outlying profile in Fig. 4a is plotted as device 3.

### D-02: Rρ ranges

**Claim (verbatim).** "The electrodes have values of Rρ in the range from 35 to 82 nm, while the capacitor pads have values in the range from 51 to 151 nm." (Sec. III.B)

**Internal evidence.** The ranges match Fig. 4d, apart from a device 6 electrode marker sitting at 0 nm on the axis, which the text neither includes nor explains. The values pass through the 10.9 nm correction (B-04), the 21.8 nm floor (B-07), and cutoffs that are stated two ways (B-11). If electrodes and capacitors were filtered at different λS, their Rρ values are not comparable, because RMS curvature depends strongly on the cutoff. On linear parts, 16 µm scans (two λC) at 4096 pixels give about 4 nm per pixel.

**Literature.** None.

**Alternatives.** Curvature noise, tip state and filter choice can each change Rρ.

**Standard practice.** Show Rρ against λS, correction radius and repeated scans (P-6, P-14).

**Strongest reading.** These are the values the pipeline returns for these settings; relative differences at fixed settings may be meaningful. Table II's probe term (5-8 nm) is a stated uncertainty, but covers neither the cutoff nor the floor.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d, Sec. III.B, Sec. VI.C, App. E
- **Would settle it:** Rρ at a common λS for both structures, with probe radius and floor varied and probes repeated.
- **Summary:** Plotted correctly, but absolute values depend on an unestablished probe correction and filter choices.

### D-03: Rρ scatter

**Claim (verbatim).** "The observed variation between sidewall profiles at the same spot ranges from 2 to 10 nm" (Sec. III.B)

**Internal evidence.** Fig. 4d half-bars run from about 4 nm (device 2 capacitor) to about 20 nm (device 1 capacitor, bar 99-140 nm).

**Literature.** Not needed.

**Alternatives.** If the text quotes standard errors and the figure standard deviations both could hold; neither is defined.

**Standard practice.** (P-2, P-8)

**Strongest reading.** Scatter is roughly 4-20 nm as plotted.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d
- **Would settle it:** Define the bars.
- **Summary:** Plotted bars reach about ±20 nm.

### D-04: angle distributions

**Check.** Fig. 5 shows broad, asymmetric histograms, two of them bimodal, for one profile region on each of two devices. The statement is restricted to these two. Smoothing and tip-flank effects were not varied (P-6).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The two plotted distributions show what is described.

### D-05: variety of shapes

**Check.** Figs. 4a-b and 5 show clearly different shapes between devices and between circuit features. Angle distributions are shown for only two cases.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Figures show different shapes across devices and features.

## Group D summary

- Verdicts: 2 Supported, 1 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
