# Group C: Reflectionless measurements

### C-01: Near-zero reflection

**Claim (verbatim).** "the linear S11 values at H = 195 and 400 Oe are below 2×10−3, indicating near zero reflection" (Sec. 3.1, Fig. 2d)

**Check.** Fig. 2d minima read 0.0005 (195 Oe) and 0.0009 (400 Oe), both under 0.002 (-54 dB). The bare resonator already reaches -38 dB (0.013, Fig. 4a), so the magnons deepen an almost critically coupled dip by about 25 dB. VNA calibration and noise floor are not reported, which limits how much the depth below -55 dB means; the claim as written does not depend on that.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d
- **Summary:** Fig. 2d minima are below 0.001 at both fields.

### C-02: Below -70 dB

**Claim (verbatim).** "the reflection coefficient (<−70 dB) is nearly equal to zero" (Sec. 3.1)

**Check.** -70 dB is |S11| = 3.2e-4. The lowest drawn point of the 400 Oe curve in Fig. 2d is about 0.0007 (-63 dB), read at 1200 dpi. A sharper minimum between plotted points is not shown. The near-zero conclusion stands.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d
- **Would settle it:** The complex data at 400 Oe with frequency step and noise floor.
- **Summary:** The plotted 400 Oe minimum is about -63 dB, not below -70 dB.

### C-03: Gap dip depth

**Claim (verbatim).** "with an S11 dip of −22.8 dB" (Sec. 3.1)

**Check.** Fig. 2d gives 0.0196 (-34.2 dB) and Fig. 4a about -34 dB. -22.8 dB (0.072) is close to what Eq. (2), with no amplitude factor, gives for the implied parameters (B-03).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2d; Fig. 4a
- **Would settle it:** Stating which trace the -22.8 dB comes from.
- **Summary:** Figs. 2d and 4a show -34 dB at 330 Oe.

### C-04: Pronounced anticrossing

**Claim (verbatim).** "there is a pronounced avoided crossing gap on the dispersion of phonons at H = ±330 Oe" (Sec. 3.1)

**Check.** Fig. 2c shows the deep-dip regions fading near 330 Oe but no two branches bending apart. Fig. 4a resolves two minima 0.9 MHz apart with a 0.2 dB bump, inside a response about 8 MHz wide at -30 dB. That is not a pronounced gap. The data do show a change of line shape at this field.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2c; Fig. 4a
- **Would settle it:** A map of measured complex S11 showing two branches with their fitted frequencies.
- **Summary:** The data show a 0.2 dB, 0.9 MHz double minimum and no repelled branches.

### C-05: Zero contours

**Claim (verbatim).** "Their intersections locate the conditions at which both components simultaneously approach zero" (Sec. 3.1, Fig. 2e)

**Check.** Fig. 2e shows crossings near ±190 Oe (4.1605 GHz) and ±395 Oe (4.1561 GHz), matching the minima of Fig. 2d. The contour extraction and any interpolation are not described.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e
- **Summary:** The Re and Im zero contours cross at four field-frequency points.

### C-06: Argand trajectories

**Claim (verbatim).** "the corresponding trajectories of complex S11 in the Argand plane (Fig. 2(f)) approach and pass through the origin" (Sec. 3.1, Fig. 2f)

**Check.** At the plotted scale the three loci pass within about 0.001 of the origin and the 330 Oe locus misses by about 0.02.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2f
- **Summary:** The 185, 195 and 400 Oe loci pass through the origin within line width.

### C-07: Sharp phase steps

**Claim (verbatim).** "The reflection coefficient is the lowest at the magnetic field where the π phase jump occurs" (Sec. 3.1, Fig. 2g)

**Check.** Fig. 2g shows abrupt steps at 195 and 400 Oe and a broad change at 330 Oe. The abruptness, more than the size, marks a zero close to the real axis: the 330 Oe change is also about 2.6 rad.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2g
- **Summary:** 195 and 400 Oe show abrupt steps of about 2.9 rad; 330 Oe a gradual one.

### C-08: Excursion above pi

**Claim (verbatim).** "a phase change > π appears at H = 185 Oe" (Sec. 3.1)

**Check.** The 185 Oe curve falls from 2.4 to 0.25 rad, is redrawn at 6.1 (equal to -0.18 rad) and settles at 5.6 (-0.68 rad). The tall spike is a 2pi wrap, but the unwrapped change across the window is still about -3.4 rad, larger in size than pi as the claim says (by a small margin against reading error). The 195 Oe trace rises by about +2.9 rad; the two differ by 2pi. This sign reversal is evidence that the zero crosses the real axis between 185 and 195 Oe, which supports D-02.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2g
- **Summary:** Unwrapped, the 185 Oe phase steps down by about 3.4 rad, more than pi in size; the plotted spike is a wrap.

### C-09: Reversal not from magnetization

**Claim (verbatim).** "the phase change caused by the magnetic moment reversal owing to magnetic dynamics can be ruled out" (Sec. 3.1)

**Check.** The premise that 185-400 Oe saturates the film is asserted; no hysteresis loop or anisotropy field is shown. The field symmetry of Fig. 2c is compatible with it but does not establish it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.1
- **Would settle it:** An in-plane magnetization loop of the film along theta = 0.
- **Summary:** No magnetization loop or saturation field is given.

### C-10: Phase winding

**Claim (verbatim).** "the accumulated phase of the experimentally measured complex S11 changes by Δ𝜙 = −2𝜋" (Abstract; Sec. 3.1, Fig. 2h)

**Check.** 24 measured points on a loop of 30 Oe by 0.6 MHz sum to about -6.28 rad. A non-zero winding is not automatic for a closed loop, and the reversal of the phase step between 185 and 195 Oe (C-08) independently places a zero inside. Only one loop is shown; no control loop, repeat or noise floor is given. Along the loop |S11| is of order 0.002, so trace noise matters and is not stated.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2g; Fig. 2h
- **Summary:** A closed loop of measured points accumulates -2pi, consistent with the sign reversal between 185 and 195 Oe.

### C-11: RL gap vs angle

**Claim (verbatim).** "the gap between the two RLs narrows with increasing θ and finally disappears" (Sec. 3.1)

**Check.** No main-text figure shows reflectionless states at theta other than 0.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Sec. 3.1
- **Would settle it:** The S4 data.
- **Summary:** The evidence is in S4, which is not supplied.

## Group C summary

- Verdicts: 6 Supported, 0 Partially Supported, 1 Unsupported, 3 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: see registry Depends on lines
- Registry changes made in this phase: none
