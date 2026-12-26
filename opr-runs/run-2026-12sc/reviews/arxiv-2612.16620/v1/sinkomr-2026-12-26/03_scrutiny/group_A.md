# Group A: data and extraction

### A-01: five multiphoton transitions resolved

**Check.** Both insets of Fig. 2a show five peaks labelled f01 to f05/5, and Fig. S2b shows Lorentzian fits to five lines. Fig. 2b has α345 at most gates above -3.62 V. The wording "smoothly evolving channel trajectories" is judged under B-06.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Five lines are visible and fitted; higher ones are missing at some gates, as the paper says.

### A-02: anharmonicity evolution

**Check.** Fig. 2b shows -α012/h falling from about 217 MHz to about 57 MHz while f01 rises non-monotonically (Fig. 2a). For EC/h = 200 MHz, Eq. 5 gives |α| near EC at small τ and near EC/4 at τ = 1, so the trend is as stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The plotted trend matches the statement.

### A-03: peak extraction

**Claim (verbatim).** "Each peak is fitted independently with a Lorentzian line shape to determine its center frequency." (supp. p. 7)

**Internal evidence.** Fig. S2b shows the fits; Fig. S2d,e give centre uncertainties mostly of 0.05 to 0.3 MHz. The fit residuals (Fig. S3b) are about 1 MHz, several times larger.

**Literature.** Drive and photon-number shifts of qubit transitions are established in circuit QED [C-007].

**Alternatives.** Each transition is read in its own drive-power window, so power-dependent shifts would differ between transitions. Nothing in the paper excludes them. The window limits are not given.

**Standard practice.** Peak position against drive power, or extrapolation to low power (P-17); stated windows (P-7).

**Strongest reading.** Line centres were found with small statistical error; systematic error is not quantified.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The stated procedure is shown; drive-power shifts are untested, which is noted under methods.

### A-04: simulated gain from higher transitions

**Check.** Recomputed with one channel and EC/h = 200 MHz, Δ/h = 43 GHz, equal noise on every f0n/n: σ(N)/σ(1) = 1.00, 0.69, 0.55, 0.46, 0.39, matching Fig. 1e. Pure averaging of equal-weight points would give 1.00, 0.71, 0.58, 0.50, 0.45, so most of the gain is from counting more points; it says nothing about separating several channels. The noise model is not stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Reproduced; the gain shown is mostly averaging for a single channel.

### A-05: error falls with more transitions

**Claim (verbatim).** "Including higher-order transitions generally reduces the reconstruction error, indicating that these additional spectral features provide useful constraints on the channel transmissions" (supp. p. 8)

**Internal evidence.** Fig. S2f plots the RMSE over all five transitions for least-squares fits to the first 2, 3, 4 or 5 of them.

**Literature.** None needed.

**Alternatives.** The fall is expected by construction. The five-transition fit minimizes exactly the plotted quantity, so no other parameter set can be lower; adding points to the fit moves it toward that minimum.

**Standard practice.** An out-of-sample test or the change in parameter uncertainty (P-9).

**Strongest reading.** Fits to two transitions leave errors of up to about 10 MHz on the unfitted higher ones, so the higher ones are not automatically reproduced.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: supp. p. 8, Fig. S2f
- **Would settle it:** Parameter uncertainties (or the singular values of the sensitivity matrix) against number of transitions.
- **Summary:** The metric is minimized by the five-transition fit by construction, so it cannot show added constraint.

## Group A summary

- Verdicts: 4 Supported, 0 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
