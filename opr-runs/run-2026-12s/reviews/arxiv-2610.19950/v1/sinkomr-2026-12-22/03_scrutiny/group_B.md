# Group B: Experiment, model and appendices

### B-01: Single occupancy

**Check.** Asserted from dot size and gate voltage, with [19, 20]; consistent with [C-009], which models one spinful orbital with at most one electron. No charging-voltage scan is shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Standard Coulomb blockade, consistent with the cited modelling work.

### B-02: Real-time optical readout

**Check.** Fig. 1b shows a two-level trace; [C-004] establishes the method for this kind of device.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Shown in Fig. 1b and established in the cited work.

### B-03: Detector noise negligible

**Claim (verbatim).** "However, we chose the binning time tbin large enough to make the detector noise negligible." (App. D, p. 9)

**Internal evidence.** No count rate, count histogram, threshold or false-event rate is given.

**Literature.** [C-009] shows count histograms and a threshold for its own data at another binning time; that is not evidence for these records.

**Alternatives.** False events from count noise add spurious Auger/tunnelling pairs.

**Standard practice.** Count histograms and an estimated false-event rate per field (P-10). [C-010] argues factorial cumulants are insensitive to uncorrelated spurious events for particular evaluations, which may limit the harm.

**Strongest reading.** The binning time was chosen with noise in mind.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: App. D
- **Would settle it:** Count histograms, threshold and false-event rate for each field.
- **Summary:** No count statistics or false-event estimate is shown.

### B-04: Three-state reduction

**Check.** Optical transitions are far faster than tunnelling and spin rates, so eliminating them is standard; [C-009] uses the same reduction.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Standard time-scale separation.

### B-05: Two-state behaviour at 0 and 10 T

**Check.** Fig. 4a and f are straight on semi-log axes for both distributions. In Fig. 4f the two colours are interchanged relative to panels a-e (see B-07).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Both distributions are single exponentials at these fields.

### B-06: Biexponential occupied-time distribution

**Check.** Fig. 4b-d show two slopes clearly and 4e a weaker second component.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Visible in Fig. 4b-e.

### B-07: Fig. 4 and Table I

**Claim (verbatim).** "Fitting the experimental waiting-time distributions (dots) with the expressions from Eq. (A3) and Eq. (A4) (lines) yields the transition rates presented in Table I." (Fig. 4 caption, p. 7)

**Internal evidence.** Recomputed Eqs. A1-A4 with Table I rates. At 0 T, w_emp(0) = 2Γin = 1.9 ms^-1 and w_occ(0) = ΓA = 0.43 ms^-1, but Fig. 4a starts at 0.11 and 0.026. Reading the axis as bins of 60 µs (τ = x·0.06 ms, density per bin) gives 0.114 and 0.0258, matching. The same factor works at 0.5, 2, 3.25, 6 and 10 T (e.g. 0.5 T at x = 2.5: predicted 0.067 and 0.065, plotted about 0.068 and 0.07). So the axes labelled ms and ms^-1 are in units of the bin. In Fig. 4f the blue curve follows w_occ (1.2e-4 at x = 1000) and the red one w_emp, the reverse of the legend. No uncertainties, fit ranges or method are given.

**Literature.** Eq. A4's parameters are referred to Eq. 11 of [20]; that formula is in the arXiv version [C-009].

**Alternatives.** Alternative reading: Table I is off by a factor 16.7. Rejected because the Table I rates reproduce the Fig. 3 model curves and the 10^5-10^6 event count.

**Standard practice.** Correct units and legend, and rate uncertainties (P-2, P-7, P-13).

**Strongest reading.** Table I describes the data well once the Fig. 4 axes are read in bins.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4, Table I, Eqs. A1-A4; recomputation
- **Would settle it:** Replot Fig. 4 in ms, fix panel f, and give fit uncertainties.
- **Summary:** Rates fit the curves only if Fig. 4's ms axes are really 60 µs bins; panel f colours are swapped.

### B-08: Spin relaxation increases with field

**Check.** Table I: Γ↑↓ = 0.049, 0.074, 0.115, 2.09 kHz at 0.5, 2, 3.25, 6 T, without uncertainties; the trend is monotonic.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Monotonic in the fitted rates.

### B-09: Two-state proof

**Claim (verbatim).** "In this appendix, we show that for any two-state model with transition rates Γ1 and Γ2 between the two states, the sign rule is obeyed for all factorial cumulants if only one of the two transitions is counted." (App. B, p. 8)

**Internal evidence.** Re-derived: the roots satisfy |M+| = |M-| only for Re η = 0, giving z ≤ -a^2/(1-a^2). The modulus argument holds as written.

**Literature.** [C-002] treats the same two-state generating function; [C-004] states that a two-state system has fixed cumulant signs.

**Alternatives.** The proof is for ideal detection. For the binned model (Eq. D3) no proof is given; numerical evaluation at the 0 and 10 T rates shows no violation.

**Standard practice.** Sound.

**Strongest reading.** As written, for the ideal two-state process.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: App. B
- **Summary:** The derivation is correct.

### B-10: Single complex pair needs x ≤ 0

**Claim (verbatim).** "if the moment generating function has only a single pair z± = x ± iy of complex-conjugated zeros, their real parts must obey x ≤ 0" (App. C, p. 9)

**Internal evidence.** For a degree-2 polynomial P1 = -2x/((1-x)^2+y^2), so x ≤ 0. With further real negative zeros this no longer follows: (z^2 - 0.2z + 1.01)(z+1)^20 has a pair with x = 0.1 and all coefficients positive (computed).

**Literature.** None needed.

**Alternatives.** If "only a single pair" means only two zeros in total, the statement holds.

**Standard practice.** Say that the distribution has no other zeros.

**Strongest reading.** True when the pair are the only zeros.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: App. C; counterexample computed in this review
- **Would settle it:** Add the condition that there are no other zeros.
- **Summary:** Holds only if the generating function has no other zeros.

### B-11: Factorial cumulants from moments

**Check.** Expanding C_F,m in ordinary cumulants (C_F,4 = κ4 - 6κ3 + 11κ2 - 6κ1) reproduces Eqs. E1a-E1d.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Algebra checked.

### B-12: Resilience to detector errors

**Check.** The abstract and text of [C-010] report that an evaluation scheme based on factorial cumulants reduces the influence of detection errors by orders of magnitude. That is a scheme-specific result; raw cumulants here depend strongly on time resolution (C-10).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The cited work reports resilience for its evaluation scheme.

## Group B summary

- Verdicts: 9 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-07, B-09
- Registry changes made in this phase: none
