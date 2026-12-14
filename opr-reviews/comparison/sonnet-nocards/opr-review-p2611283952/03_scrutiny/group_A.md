# Phase 3: Scrutiny, group A: Samples, instruments and analysis methods

### A-01: RXD and XPCS are on a crystal, but the structure comes from powder Bra

**Check.** The RXD and XPCS data are from a single crystal, but the 'total scattering' data are from ground powder and only a Rietveld (Bragg) refinement is reported (SM Table I); no pair-distribution-function analysis is shown, so the 'total scattering' label overstates what was analysed. The abstract also places all measurements on single crystals. Establishable: single-crystal RXD/XPCS plus powder Bragg refinement.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II, p. 3; SM Table I
- **Would settle it:** A pair-distribution-function analysis of the powder data, or a statement that only Bragg refinement was done.

### A-02: Background handling is described but three overlapping offsets are use

**Check.** The text describes a baseline of I = 1.0 in the normalized data, a subtraction of the highest-temperature integrated intensity, and a free constant C in Eq. 3. These three offsets are not independent, and the paper does not say which of them is in the plotted data or how the subtraction changes beta1. The order-parameter shape near the transition depends directly on this offset. The description exists but is ambiguous; no test of its effect is shown.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV.A.1, p. 4, Eq. 3
- **Would settle it:** A statement of exactly which offsets were applied, and the fit repeated with each omitted.

### A-03: Fixing g_inf = 1 is unjustified and conflicts with the baselines up to

**Claim (verbatim).** "For intensity autocorrelation functions g2 (τ ) that do not reach a well-defined long-time plateau within the experimental time frame, the asymptotic baseline g∞ is taken to be unity for simplicity" (Sec. IV.C, p. 6)

**Internal evidence.** The choice fixes the zero of the ISF, |F|^2 = (g2 - g_inf)/beta, so it sets the slow time constant and the exponent for any curve that has not finished decaying. SM Fig. 7 shows the 100 K (1 2 0) g2 curves with total decay of only 0.002-0.012 and, in one panel, reaching 1.000 only at the longest delay. At 200-220 K for (3 2 -4), SM Fig. 9 gives measured plateaus g2(inf) = 1.0847, 1.0728, 1.0059 and 1.0021, not 1; SM Fig. 11 then fixes the ISF baseline to 0, which implies the measured plateau, not unity, was used there. The main text therefore describes a different procedure from at least one used in the SM (Q-15).

**Literature.** No source is cited for the choice.

**Alternatives.** A baseline above 1 (as in SM Fig. 9, up to 1.085) means extra, non-speckle variance in the ROI intensity (beam, sample or temperature drift). Setting g_inf = 1 would then assign this variance to the sample dynamics.

**Standard practice.** Standard XPCS practice is to fit the baseline or measure it from a window several times longer than the slowest relaxation, and to report the contrast. The acquisition (1800 s) is shorter than the slow times fitted at 100 K (900-2900 s; Fig. 4i), so no plateau can be measured for them (P-29).

**Strongest reading.** The baseline convention is stated openly, and for (3 2 -4) at 200-220 K the curves do reach a plateau. For the (1 2 0) slow channel at 100 K the convention is an unvalidated assumption that sets the slow time constant.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. IV.C, p. 6; SM Fig. 7, Fig. 9, Fig. 11
- **Would settle it:** Fit g_inf as a free parameter for every curve and show how tau and gamma change, together with a longer acquisition at 100 K.

### A-04: 1800 s acquisition cannot constrain the 900-2900 s slow times reported

**Check.** Total acquisition is 1800 s at 1 Hz, so the usable lag range ends near 10^3 s (Fig. 4e-h). The fast channel (~10-15 s) is well inside this range; the slow channel at 100 K (tau = 900-2900 s, Fig. 4i) is as long as or longer than the whole acquisition and cannot be determined from one run. Temperature stability, number of repeats and beam-heating checks are not stated. The acquisition parameters are supported as stated; their adequacy for the slow channel is not.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. II p. 3; Fig. 4i
- **Would settle it:** Repeat acquisitions at 100 K several times longer than the slowest time, with the baseline free.

## Group A summary

- Verdicts: 0 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-03 (used by D-01, D-04)
- Registry changes made in this phase: none
