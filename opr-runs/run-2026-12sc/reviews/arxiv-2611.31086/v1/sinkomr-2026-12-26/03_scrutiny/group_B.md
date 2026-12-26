# Group B: Optimisation method

### B-01: all 32 cavities characterised

**Claim (verbatim).** "we performed a systematic characterization of various piezo drive waveforms across all 32 cavities powered by a single RF station (A23.L3 at EuXFEL)." (Optimization, p. 2)

**Assessment.** Fig. 5 has bars for 30 positions; M3 C7 and M4 C4 are empty, with no explanation. Table 1 says 32 cavities. Fig. 4 does not say which cavity or average it shows.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5; paper: Table 1
- **Would settle it:** A statement of which cavities were excluded and why, and what Fig. 4 averages.
- **Summary:** Fig. 5 shows 30 of the 32 cavities.

### B-02: stopping criterion

**Claim (verbatim).** "the optimization was considered complete once the absolute values of all three detuning parameters fell below 10 Hz." (Optimization, p. 2)

**Assessment.** Fig. 2's legend gives curvature in Hz/s², linear in Hz/s and static in Hz. A single threshold in Hz applies to all three only if the first two are rescaled, for instance to their excursion over the flat top; the rescaling is not stated.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2 legend; paper: Optimization, p. 2
- **Would settle it:** The definition of the three parameters as used in the threshold.
- **Summary:** Three quantities with different units share one threshold in Hz.

### B-03: spline count

**Check.** A C² cubic spline on n intervals has n + 3 free coefficients; 7 constraints give n = 4. The labels c0-c10 in Fig. 3 are used for knot points, not B-spline coefficients, which is a notation point.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Counting n + 3 = 7 gives four cubic segments.

### B-04: cost function and weight

**Claim (verbatim).** "The optimized piezo voltage signal was considered a trade-off between transition time and maximum inrush value, and the weighting coefficient chosen to be w = 0.5." (Smoothing, p. 2)

**Assessment.** Eq. (2) adds T0² (s²) to (max p_t)² ((V/s)² or (1/s)²). The balance set by w = 0.5 therefore changes with the time and voltage units, which are not given, and the resulting T0 is not quoted. p_t is the slope of the voltage, which for a capacitive load is proportional to current; the stated aim is to reduce current slope, proportional to the second derivative. The measured Table 1 result does not depend on Eq. (2) being well formed.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (2); paper: Introduction, p. 2
- **Would settle it:** The normalisation used in Eq. (2) and the resulting T0 and knots.
- **Summary:** The weight has no unit-independent meaning and the penalised quantity is current, not current slope.

## Group B summary

- Verdicts: 1 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-04
- Registry changes made in this phase: none
