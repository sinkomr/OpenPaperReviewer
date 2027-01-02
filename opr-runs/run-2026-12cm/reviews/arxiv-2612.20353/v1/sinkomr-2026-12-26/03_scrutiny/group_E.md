# Phase 3: Group E, Geometry dependence

### E-01: pitch maximum

**Claim (verbatim).** "Within this range, the polarization rotation angle initially increases with pitch length, reaches a maximum around 4.2 mm, and then decreases as the pitch is further increased to 6.4 mm (Figure 4a)." (p. 15)

**Internal evidence.** At 12 kHz: 21, 36, 49, 65, 55° for p = 1.4, 2.3, 3.1, 4.2, 6.4 mm, with errors up to about ±23°. The 4.2 and 6.4 mm curves cross several times.

**Literature.** None.

**Alternatives.** Sample-to-sample scatter.

**Standard practice.** Uncertainty against difference (P-9).

**Strongest reading.** Rotation rises with pitch up to about 4 mm and then stops rising.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4a
- **Would settle it:** More samples between 3 and 8 mm.
- **Summary:** The rise is visible; the decrease from 4.2 to 6.4 mm is within the error bars.

### E-02: excellent agreement for pitch

**Claim (verbatim).** "The experimental results in Figure 4a show excellent agreement with the open-boundary finite-element simulations in Figure 4b, as well as with the periodic-boundary dispersion-based calculations in Figure 3g." (p. 15)

**Internal evidence.** Fig. 4a uses p = 1.4–6.4 mm, Fig. 4b p = 0.9–5 mm, so no curve pairs are matched. At 12 kHz the data are 21, 36, 49, 65, 55°; the simulations 10, 19, 37, 56, 72°. Interpolating Fig. 4b linearly to the measured pitches gives about 16, 39, 57, 66° at 1.4–4.2 mm, within about 25% of the data. No simulation reaches 6.4 mm, and Fig. 4b keeps rising at 5 mm (72°) where the data fall to 55°. Fig. 3g is frequency against pitch at fixed k p and predicts no rotation angle or maximum.

**Literature.** None.

**Alternatives.** The measured fall at 6.4 mm is within errors (E-01).

**Standard practice.** Overlay at matched parameters with residuals (P-14).

**Strongest reading.** At interpolated pitches from 1.4 to 4.2 mm, Figs. 4a and 4b agree to about 25% at 12 kHz.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 4a, 4b, 3g
- **Would settle it:** Simulate the measured pitches, including 6.4 mm, and overlay with error bars.
- **Summary:** Agreement holds roughly at interpolated pitches up to 4.2 mm; the maximum is not simulated and Fig. 3g predicts no angle.

### E-03: same-geometry simulations consistent

**Claim (verbatim).** "Experimental (g) and simulated (h) rotation angles as a function of frequency for samples with different heights (i). All samples contain CNT yarns with a diameter of 500 μm, and pitch of ~ 2 mm." (Fig. 4 caption, p. 14)

**Internal evidence.** For 500 µm, 10 mm, right-handed, at 12 kHz: measured 36 ± 9° at p = 2.3 mm (Fig. 4a) and 74 ± 14° at p ≈ 2 mm (Fig. 4g), and 49° at 3.1 mm, although by the pitch trend the 2 mm sample should rotate less. Simulated: 37° at p = 2.2 mm (Fig. 4b; about 31° interpolated to 2.0 mm) and 15° (Fig. 4h). Likewise the water sample (5 mm, 500 µm, p ≈ 3 mm) gives 28° at 12 kHz in air (Fig. 4k) against 41° at p ≈ 2 mm (Fig. 4g), again opposite to the pitch trend. The claim text is the stated geometry; it is judged as a statement that the panels describe one consistent geometry.

**Literature.** None.

**Alternatives.** Different fabrication batches, an unstated difference in model (cross-section, strands, boundary), or a mislabelled parameter.

**Standard practice.** One geometry, one value (P-7).

**Strongest reading.** Rotation is of order tens of degrees for these samples, with reproducibility between batches no better than a factor of about 2.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 4a, 4b, 4g, 4h
- **Would settle it:** A table of every sample's d, p, L, eccentricity and α, and every simulation's inputs.
- **Summary:** Nominally identical geometry gives 36 vs 74 degrees measured and 37 vs 15 degrees simulated at 12 kHz.

### E-04: diameter increases rotation

**Check.** At 12–16 kHz the order 150 < 300 < 500 µm holds for both hands (Fig. 4d). Right-handed 150 and 300 µm curves cross at lower frequency, within errors.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 4d, 4j
- **Summary:** Ordering by diameter holds over most of the band for both hands.

### E-05: linear in diameter, agreeing with computed splitting

**Claim (verbatim).** "This dependence is approximately linear as illustrated in Figure 4j: the rotation angle measured at 12 kHz scales linearly with the yarn diameter, in agreement with the computed increase of the transverse mode splitting with yarn diameter (Figure 3f)." (p. 16)

**Internal evidence.** Reading Fig. 3f, f_LH − f_RH ≈ 0.14, 0.28, 0.39, 0.47, 0.53, 0.54, 0.52, 0.46, 0.37 kHz for d = 150–550 µm: it is not monotonic. Fig. 3f is at p = 1.2 mm while the diameter samples have p ≈ 2 mm. The measured points are three per hand with errors of ±5–16°; the right-hand ones (26, 35, 44°) have a large non-zero intercept although the dashed line is drawn through the origin. They also differ by 3–7° from Fig. 4d at 12 kHz (22, 31, 41°). The simulated rotation in Fig. 4e, at p ≈ 2 mm, does increase with diameter.

**Literature.** None.

**Alternatives.** At p = 2 mm the splitting may be monotonic (Fig. 4e is).

**Standard practice.** Compare at matched pitch (P-14).

**Strongest reading.** Measured and simulated (Fig. 4e) rotation both increase with diameter; the Fig. 3f comparison and the linearity are what fail.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 3f, 4j
- **Would settle it:** Recompute Fig. 3f at p = 2 mm and fit the data with a free intercept.
- **Summary:** Fig. 3f splitting peaks near 400 µm and falls by about 30% by 550 µm.

### E-06: linear in height

**Check.** At 12 kHz: right 17, 41, 74° and left −22, −53, −132° at 2.5, 5, 10 mm, that is 6.8–8.2°/mm and 8.8–13°/mm, consistent with a line through the origin within errors. Agreement with theory is in form, not magnitude (D-01).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4j
- **Summary:** Three heights are consistent with proportionality within errors.

### E-07: geometry gives systematic control

**Claim (verbatim).** "By varying pitch, yarn diameter, and propagation length, we show systematic control over the magnitude and sign of polarization rotation." (Conclusion, p. 18; Abstract)

**Internal evidence.** Sign follows handedness (C-04) and magnitude grows with height (E-06) and diameter (E-04). Sign is not controlled by pitch, diameter or length in any measurement. Magnitude for nominally similar samples differs by about a factor of 2 between series (E-03), and left and right differ by up to 1.8.

**Literature.** None.

**Alternatives.** Uncontrolled eccentricity or section shape sets much of the magnitude.

**Standard practice.** Predictable control needs reproducibility (P-9).

**Strongest reading.** Height and diameter tune the magnitude as trends, and handedness sets the sign.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 4a, 4d, 4g
- **Would settle it:** Repeat batches of one geometry and report the spread.
- **Summary:** Height and diameter trends and handedness sign are shown; magnitude is not reproducible between series.

## Group E summary

- Verdicts: 2 Supported, 3 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
