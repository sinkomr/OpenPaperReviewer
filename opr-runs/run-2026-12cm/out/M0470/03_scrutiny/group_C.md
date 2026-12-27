# Phase 3: Group C, Magnitude and real part

### C-01: Magnitude trends

**Check.** Fig. 4 shows this at all frequencies; magnitude also rises with frequency. The Drude calculation shows the same trends.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4
- **Summary:** Visible at all five frequencies.

### C-02: Quantitative disagreement with Drude

**Claim (verbatim).** "there are significant deviations between" (Sec. VI, Fig. 4)

**Internal evidence.** All 150 plotted magnitudes lie below the Drude values, by 10-37 nT (my comparison, with the theory recomputed). This is far outside the plotted arms. The data themselves support that much.

**Literature.** The authors' Letter reported the same kind of deficit from the same apparatus [C-003], which is not an independent confirmation.

**Alternatives.** (1) Absolute scale error: a factor 0.86 fits to 4.3% rms; no control excludes it (B-01). (2) Height error: not sufficient alone in my fit (best 5.2% rms with a 2.5 mm offset in h and -2 mm in x), and such offsets exceed the quoted 0.2 mm. (3) Plate size: about 1% (B-08). (4) Background handling goes the wrong way: subtracting it enlarges the deficit (B-05). The residual structure is not explained by any single one.

**Standard practice.** A control where theory is certain: a high-frequency measurement (skin depth much less than h), where any good conductor must give the image field (P-4).

**Strongest reading.** The reported magnitudes are 9-41% below the Drude calculation; the origin is undetermined.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4; Sec. III
- **Would settle it:** The same apparatus at 1-10 kHz, where the plate acts as a mirror. A persisting deficit there is instrumental.
- **Summary:** The measured and computed magnitudes differ; that the difference lies in copper's response is not shown.

### C-03: Range 11-28 percent

**Claim (verbatim).** "the measured magnitude of the lateral magnetic field reflected from the copper plate demonstrates deviations in the range between 11% and 28% from the theoretical predictions" (Conclusions; Sec. VI)

**Internal evidence.** Using Eq. (28) on the data of Fig. 4 and the Drude values (which reproduce the plotted bands): minimum 8.9% (50 Hz, x = 46 mm, h = 42 mm; 284.9 nT vs 310 nT), maximum 41% (12 Hz, x = h = 62 mm; 61.8 nT vs 87.3 nT). 134 of the 150 points lie within 11-28% (to the nearest percent), 12 below and 4 above. The maximum is visible by eye in Fig. 4(a). Dividing by theory instead of experiment gives about 8-29%, so the quoted range may use the other denominator, but not exactly.

**Literature.** The preprint of the authors' Letter [C-003] reports that the magnitude data exclude Drude, but gives no percentage for Drude; its published version was not opened.

**Alternatives.** A different subset of points; none is specified.

**Standard practice.** Recompute from the data table.

**Strongest reading.** Every point deviates; most (134 of 150) by 11-28%, the full range being 9-41%.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4; Eq. (28)
- **Would settle it:** A table of the 150 values.
- **Summary:** Most points deviate by 11-28%, but by Eq. (28) the paper's own figures range from 8.9% to 41%.

### C-04: Real part deviation 7-26 percent

**Claim (verbatim).** "For different values of fd , h, and x the quantity (29) varies between 7% and 26% demonstrating the measure of disagreement between the theory and experiment." (Sec. VI)

**Internal evidence.** Eq. (29) applied to the Fig. 6 points gives 6.5% to 38%; 148 of 150 lie within 6.5-26.5%, the two above being at h = 62 mm, x = 62 mm (12 and 15 Hz). With theory as the denominator the range is 6-28%. Note that the real part is insensitive to the sign issue of D-03.

**Literature.** Not a literature question.

**Alternatives.** Other subset or denominator.

**Standard practice.** As C-03.

**Strongest reading.** The real parts are 6-38% below Drude.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 6; Eq. (29)
- **Would settle it:** A table of values.
- **Summary:** The figures give 6.5% to 38%.

### C-05: Theory computed as stated

**Check.** Gauss-Legendre evaluation of Eq. (5) with omega_p = 1.12e16 and gamma = 1.93e13 rad/s and D = 25 mm reproduces the bands, e.g. 223 nT at 12 Hz, x = h = 42 mm. Eq. (7) in the list of inputs gives calibration moments; the moment used is that of Eq. (9).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eqs. (5), (26), (27)
- **Summary:** My independent quadrature reproduces the bands.

## Group C summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02
- Registry changes made in this phase: none
