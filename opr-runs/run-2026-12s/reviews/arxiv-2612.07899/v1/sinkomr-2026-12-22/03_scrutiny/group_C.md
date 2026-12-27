# Phase 3: Group C, Timing jitter and model

### C-01: Minimum jitter 115 and 370 ps

**Claim (verbatim).** "The minimum timing jitter, 115 ps at 3.7 K, rises to 370 ps at 10.1 K" (Abstract; p. 6; Fig. 3c)

**Internal evidence.** Fig. 3c reads ≈115 ps (3.7 K, 0.94 Ic) and ≈372 ps (10.1 K, 0.945 Ic). Widths measured from Fig. 3a at 0.9 Ic (121 ps and 366 ps) agree within reading error.

**Literature.** No outside source is needed.

**Alternatives.** These are system values including laser, electronics and noise; the paper says so and reports them without deconvolution.

**Standard practice.** No uncertainty, count number or optical power is given for the histograms (P-12, P-14); optional for the values themselves.

**Strongest reading.** The claim as written, as total measured jitter of Device 1 at about 0.95 Ic. The minimum is the lowest bias point measured, not a floor.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a, Fig. 3c
- **Summary:** Fig. 3c shows these values as total system FWHM for Device 1.

### C-02: Centroid shift

**Check.** Pixel extraction from a 600 dpi crop gives peak 59.74 → 60.04 ns (+0.30 ns) and centroid 59.77 → 60.15 ns (+0.38 ns), reading error about ±0.02 ns. No conclusion uses the number, but it matters for C-07.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3a
- **Would settle it:** The centroid values from the histogram data.
- **Summary:** Fig. 3a gives about 0.38 ns for the centroid and 0.30 ns for the peak.

### C-03: Bias collapse of jitter

**Check.** Fig. 3c agrees; the 7 K points sit slightly high at low bias (≈260 ps at 0.60).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3c
- **Summary:** The four low-temperature data sets overlap within about 20-40 ps.

### C-04: Deconvolution

**Check.** The arithmetic is right; the 54 ps figure itself is in the SI.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 6
- **Summary:** √(115² − 54²) = 101.5 ps, 12% lower.

### C-05: Tail assigned to latency

**Check.** Pulses of varying amplitude crossing a fixed trigger level also give a delay tail; Fig. 4a,b show wide amplitude spread. Pulse signal-to-noise is a known jitter factor [C-004].

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6, Fig. 3a; C-004
- **Would settle it:** Histograms after amplitude-walk correction and with a measured noise jitter.
- **Summary:** Noise and amplitude-walk contributions to the tail are not tested.

### C-06: No dark counts

**Check.** No duration or bound on the dark rate appears in the main text.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SI S4 not supplied
- **Would settle it:** S4 with integration time and trigger level.
- **Summary:** Dark-count data are not supplied; integration time is unknown.

### C-07: Model reproduces trends

**Check.** The model shift in Fig. 3b is about 0.15 ns against 0.30-0.38 ns measured, the model curves are symmetric, and Eqs. 1-3 do not fix a mean delay without further constants that are not given. The model's 10.1 K/3.7 K jitter ratio is 3.1 at every bias, while the data give about 2.1 at low bias and 3.2 at high bias. The paper notes the overestimate of the temperature dependence below 8 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3a, 3b, 3c
- **Would settle it:** State how the mean delay was computed and overlay model on data.
- **Summary:** Broadening and the direction of the shift are reproduced; its size and the tail are not.

### C-08: Model fit parameters

**Check.** Eq. 3 gives 102 ps (3.7 K, 0.95) and 319 ps (10.1 K, 0.95), matching the plotted curves. No fit uncertainties are given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 7, Fig. 3c
- **Summary:** Eq. 3 with these values reproduces the dashed curves.

### C-09: Consistency with instability model

**Claim (verbatim).** "qualitatively consistent with a photo-induced electrothermal-instability model" (Abstract; pp. 6-7)

**Internal evidence.** A two-parameter form with an assumed (1 − T/Tc) rate and an empirical bias factor follows the overall bias and temperature trends, with the departures listed under C-07.

**Literature.** Vodolazov-type thermal-fluctuation models give similar trends, as the paper says (p. 7).

**Alternatives.** Electrical noise on a slower, smaller pulse also raises jitter at low bias and near Tc; the paper does not bound it (see C-10). This limits what the consistency can discriminate, not the consistency itself.

**Standard practice.** P-17 not met.

**Strongest reading.** The claim as written: the model is not contradicted in its qualitative trends. It is not evidence for the mechanism.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 7, Fig. 3c
- **Summary:** The model has the observed signs of bias and temperature dependence; consistency is all that is claimed.

### C-10: Jitter set by instability

**Check.** An estimate with the two-stage chain: FWHM_noise ≈ 2.355 σ_V/(A/t_r). Assuming σ_V ≈ 14.5 mV/3 (noise floor read as 3σ) and t_r ≈ 0.35 ns (1 GHz), it gives about 75 ps for A = 53 mV and 220 ps for A = 18 mV. The result scales linearly with σ_V and t_r, and the optical power of the jitter data is not given, so noise jitter could be minor or dominant. The paper presents the mechanism as a hypothesis.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: pp. 6-7, Fig. 4c; C-004
- **Would settle it:** Measure noise σ_V and edge slope at each (T, Ib), or vary amplification at fixed bias.
- **Summary:** No measurement separates this from noise and time-walk jitter.

### C-11: Jitter versus state of the art

**Check.** Ref. 2 reports 2.7 ps (400 nm) and 4.6 ps (1550 nm) with a specialized NbN detector [C-016].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 8; C-016
- **Summary:** 115 ps is well above the few-ps values reported in ref. 2.

## Group C summary

- Verdicts: 6 Supported, 1 Partially Supported, 2 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
