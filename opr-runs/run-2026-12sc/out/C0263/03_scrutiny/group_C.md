# Group C: Sensitivity thresholds and scaling

### C-01: thresholds at 400 µs and 400 ms

**Claim (verbatim).** "Our non-linear quantum interferometer enables the detection of weak signals populating the cavity mode with a photon number as small as 10−2 in 400 µs and 10−5 in 400 ms." (Introduction, p. 2; repeated p. 6)

**Internal evidence.** In Fig. 3c (400 ms) the floor points scatter between 4.5e-5 and 7.2e-5 mV around 6.3e-5 mV. At the drawn threshold n_w ≈ 1.3e-5 the fitted curve is only about 1 % above its own floor, far inside that ±15-25 % point scatter, and the data there cannot be told from data at n_w = 1e-6. Points lie consistently above the floor only from about 1e-4. The 400 µs value rests on the same criterion (Fig. 3b), so it is expected to be optimistic by a similar factor. No uncertainty is quoted on either number.

**Literature.** Detection is conventionally declared at a stated signal-to-noise ratio [C-009].

**Alternatives.** A fit using all points could locate a small excess better than single points do, but no fit with an uncertainty on the floor or on the signal is reported.

**Standard practice.** P-25, P-21: the criterion is neither an SNR nor a confidence level (see C-03).

**Strongest reading.** With 400 ms of sequences, a coherent tone of order 1e-4 to 3e-4 cavity photons is visible in protocol A, on the paper's own photon scale (A-07).

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 3c, 11, 12a
- **Would settle it:** Repeated runs at n_w = 0 and 1e-5 at 400 ms showing the two distributions separate at a stated significance.
- **Summary:** At 400 ms the data leave the noise floor near 1e-4 photon, about ten times the quoted value.

### C-02: below one photon in 200 µs

**Claim (verbatim).** "Our measurements show in particular that we can detect below nw = 1 already for a measurement time of 200µs. This is one of the main results of our work." (Sec. IV, p. 5)

**Internal evidence.** Fig. 3b places the threshold near 3e-2 to 6e-2 at 200 µs. Fig. 13a (protocol B, 200 µs) shows floor scatter that reaches several degrees, above the drawn baseline, and the √n_w line emerges from the scatter only around n_w of order 1. Fig. 12c shows the shortest-time protocol A traces nearly flat below about 1e-1 to 1.

**Literature.** Not dependent on outside work.

**Alternatives.** Averaging over many floor points lowers the apparent threshold, but that uses far more than 200 µs of data.

**Standard practice.** P-25: a single 200 µs measurement is what the sentence describes.

**Strongest reading.** With 200 µs of averaging, signals of about one photon are detectable; the margin below one photon is not demonstrated.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3b, 12c, 13a
- **Would settle it:** Histograms of repeated 200 µs measurements at n_w = 0 and at a fraction of a photon.
- **Summary:** Sub-photon detection at 200 µs is marginal; the data clearly follow the fit only near one photon and above.

### C-03: the 5 % detection criterion

**Claim (verbatim).** "The detecting threshold is defined as the value of nw when dIQ exceeds by 5% the variance baseline." (Sec. IV, p. 5; App. C (I), p. 19)

**Internal evidence.** For f = A√(n_w + n0), a 5 % excess over the floor f(0) occurs at n_w = 0.10 n0. Reading Fig. 3c (A = 2.35e-3 mV, floor 6.3e-5 mV) gives n0 = 7e-4 and a 5 % point of 7e-5, not 1.3e-5. In Fig. 11 the fit has a floor of 1.3e-2 mV and B = 2.77e-3, so n0 ≈ 22 and the 5 % point is about 2 photons, while the line is at about 0.3. Measured instead against the shaded baseline, which lies below the fit floor in Fig. 3c, the excess is already over 5 % at n_w = 0, so no threshold would follow. The App. C form |f−σ|/f < 5 % reads as a condition met below threshold.

**Literature.** A threshold in units of the noise scatter is the usual choice [C-009].

**Alternatives.** Reading error: a factor of five in n_w would need the floor misread by 4 %, which is near the reading limit for Fig. 3c alone; Fig. 11 differs by a factor of about seven with the printed B.

**Standard practice.** P-22: the criterion should be fixed in advance and reproducible.

**Strongest reading.** The thresholds are points where the fitted curve barely departs from its floor.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3c, Fig. 11
- **Would settle it:** Recompute every threshold from a criterion on the measured floor scatter and show the calculation.
- **Summary:** The drawn thresholds sit about 1 % above the fitted floor, not 5 %.

### C-04: fit function and its parameters

**Check.** With f = A√(n_w + δn²/t), A = 2e-3 and δn = 0.1 give at t = 0.4 s a floor of 2e-3×√0.025 = 3.2e-4 mV; Fig. 3c shows 6.3e-5 mV, five times lower, which needs δn ≈ 0.02. The second sentence of the quotation is judged under C-01.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3c
- **Would settle it:** Quote the fitted parameters with units and uncertainties.
- **Summary:** The quoted parameters give a floor about five times that plotted.

### C-05: variance scales as one over time

**Check.** From Fig. 3b, the threshold falls from about 5e-2 at 2e-4 s to 1e-5 at 0.8 s, a log-log slope near −1.0. The plotted quantity is the threshold photon number, which is proportional to the noise variance.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3b
- **Summary:** The plotted threshold photon number falls as 1/t over about 3.5 decades.

### C-06: the two protocols agree

**Check.** Fig. 12d fits 9.17e-6/t and Fig. 13f 5.422e-6/t. The points overlap on a five-decade plot, but the two thresholds are defined differently (5 % rule; intersection with a standard deviation), so their closeness is not an independent confirmation.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 12d, 13f
- **Would settle it:** Both protocols analysed with one signal-to-noise criterion, with uncertainties.
- **Summary:** The fitted prefactors differ by a factor of 1.7 and the two use different criteria.

### C-07: protocol B independent of time

**Check.** Fig. 13a,b,d,e show the noise baseline falling from about 0.6° at 200 µs to about 0.01° at 800 ms, and Fig. 13f a 1/t law for the threshold.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 13
- **Summary:** Fig. 13 shows the protocol B floor and threshold falling with averaging time.

### C-08: dynamic range above 30 dB

**Check.** In Fig. 3c the signal is resolved from about 1e-4 to the top of the axis at 0.14 (31 dB); in Fig. 4a from about 0.5-1 to 25 (14-17 dB). No compression point is shown, so the upper end is not measured in either.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 3a, 3c, 4a
- **Would settle it:** Show one data set spanning the range, with the upper compression point.
- **Summary:** Read from the resolved data, Fig. 3c spans about 30 dB and Fig. 4a about 14-17 dB.

## Group C summary

- Verdicts: 1 Supported, 4 Partially Supported, 0 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-03
- Registry changes made in this phase: none
