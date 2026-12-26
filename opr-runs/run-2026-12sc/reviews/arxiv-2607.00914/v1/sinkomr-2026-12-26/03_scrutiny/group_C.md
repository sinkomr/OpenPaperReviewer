# Phase 3: Group C, Local peaks in the strip

### C-01: edges and central peak

**Check.** Fig. 1d shows both, with the peak about 1 µV above its surroundings, well outside the point scatter. The absolute zero is judged under B-02.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Visible directly in Fig. 1d.

### C-02: mean FWHM

**Check.** Reading the 15 points of Fig. 2c gives mean 297 nm and standard deviation about 32 nm, matching 300 ± 30 nm. The paper does not say what ± denotes, and the points come from one map of one feature.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Mean of the plotted points is 297 nm with standard deviation 32 nm.

### C-03: non-monotonic amplitude

**Check.** 0.37 µV at 360 µA, 0.85 µV at 410 µA, 0.13 µV at 500 µA with errors ≤ 0.12 µV. The maximum is at 410 ± 10 µA (410 and 420 µA overlap). Fig. 2a shows an abrupt change of noise and background at about 420 µA, which the paper does not explain.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Rise and fall far exceed the error bars.

### C-04: trace/retrace overlap

**Claim (verbatim).** "These features are reproducible between trace (increasing 𝑥) and retrace (decreasing 𝑥) scans, as demonstrated by the clear overlap of the local peaks (Fig. 3b., dashed arrows)." (p.5)

**Internal evidence.** In Fig. 3d the excursions at 12.5 and 13.7 µm appear in both directions. Their height (about 0.1–0.13 µV) is about twice the point scatter, and other excursions of similar size occur. A rough digitisation of Fig. 3d (embedded image; hidden purple pixels set equal to orange) gives a trace/retrace correlation of the 10–16 µm residuals of about 0.25, 0.44 and 0.61 for running-mean windows of about 1, 2 and 4 µm: positive, but most fine structure does not repeat.

**Literature.** Not needed.

**Alternatives.** Chance coincidence of noise (two of many excursions picked by eye); the 1 µm shift is a free parameter whose choice is not described. A slowly varying background contributes to the larger-window correlation.

**Standard practice.** Repeat maps, or a difference trace with a noise floor (P-6, P-11).

**Strongest reading.** The peaks near 12.5 and 13.7 µm are probably repeatable within this map; "clear overlap" of every arrowed feature is stronger than the data show.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b; paper: Fig. 3d
- **Would settle it:** A second, independent map of the same line on another day, unshifted by hand (shift fixed on the topography).
- **Summary:** The two central peaks overlap, but at about twice the point scatter and after a 1 µm shift.

### C-05: autocorrelation test

**Claim (verbatim).** "The central region (𝑥 = [10, 15] µm), which contains two peaks highlighted in Fig. 3b, exhibits a slowly decaying ACF as expected for spatially correlated features." (p.5)

**Internal evidence.** Fig. 3c: first-lag ACF about 0.47 for [10,15] µm and 0.17 for [18,21] µm (about 75 and 45 samples; 1/√N ≈ 0.12–0.15). Detrending is not described; the details are in Supplementary Note 5, not available.

**Literature.** Not needed.

**Alternatives.** Curvature of the background in [10,15], lock-in time-constant correlation between adjacent pixels, and drift all give positive short-lag ACF without peaks. A trace–retrace cross-correlation would discriminate.

**Standard practice.** Test against a noise model, and cross-correlate the two scan directions (P-6).

**Strongest reading.** The central region has more short-range correlation than the off-centre one.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c
- **Would settle it:** Cross-correlation of trace and retrace residuals, with the detrending stated.
- **Summary:** Correlation is seen, but a single-trace ACF cannot separate real peaks from correlated background or drift.

### C-06: broader width

**Check.** 470 − 300 = 170 nm; √(110² + 30²) = 114 nm, so 1.5σ. It is one fitted peak at a different location and temperature. Established: a width of 470 ± 110 nm; not established: that it is broader.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2c; paper: Fig. 3d
- **Would settle it:** Widths of several peaks with stated fit uncertainties.
- **Summary:** The two widths differ by about 1.5 standard errors.

### C-07: second peak vs current

**Check.** Fig. 3e goes from 0.02 to about 0.15 µV and back to 0.05 µV with errors of 0.01–0.05 µV. The fit constraints (fixed position or width) are not stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Rise and fall exceed the error bars.

### C-08: reproducible peaks fixed in position

**Claim (verbatim).** "we observe reproducible bulk photovoltage peaks fixed in sample coordinates" (p.2)

**Internal evidence.** The 12.52 µm peak is seen in the current-averaged profile and fitted at 15 currents (Fig. 2). Fig. 3 shows weaker peaks in trace and retrace (C-04).

**Literature.** Not needed.

**Alternatives.** Noise: excluded for the Fig. 2 peak (about five times the scatter in Fig. 2b). Topography: not visible in Fig. 1d. A fixed scan artefact: not excluded, since no repeat after remounting or re-zeroing is shown.

**Standard practice.** Repeat images; a 2D image would show that the feature is a spot and not a scan-line artefact (P-11). That is a useful addition, not required for the wording.

**Strongest reading.** As written, within single mapping runs.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d; paper: Fig. 2a; paper: Fig. 3b
- **Summary:** One strong peak holds position over many currents; weaker peaks repeat between scan directions.

## Group C summary

- Verdicts: 5 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02, C-08
- Registry changes made in this phase: none
