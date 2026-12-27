# Group A: Setup and correlations

### A-01: conditional-response reconstruction

**Check.** Figs. 2 and 3 show the rotated, binned conditional velocity field described on p. 7; it is a form of pair displacement correlation [C-002]. Movie lengths, pair counts and drift handling are not given (P-8).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 2-3, p. 7
- **Summary:** The conditional field was built and shown.

### A-02: positive correlations show entrainment

**Check.** Fig. 1(b): C_L and C_T are positive from r = 1.2 to 10 sigma, as hydrodynamic coupling predicts. Their magnitudes are a separate matter (A-04).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(b)
- **Summary:** Sign and reach agree with hydrodynamic coupling.

### A-03: algebraic decay with r

**Check.** Read from Fig. 1(b), C_L falls from 1.2 at 1.2 sigma to 0.12 at 10 sigma, close to 1/r (exponent about -1.1 overall). The paper words it as reminiscent of a Stokeslet.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1(b)
- **Summary:** Plotted decay is close to 1/r.

### A-04: magnitude of the velocity correlations

**Claim (verbatim).** "Hydrodynamic longitudinal CL(r, t) and transverse CT (r, t) velocity correlations on a log-log scale for 2D data (main plot, t = 4.67 s) and 3D data (inset, t = 1.72 s); units are σ 2 s−2 ." (Fig. 1 caption)

**Internal evidence.** The plotted values exceed what single-particle motion allows. For two particles with the same statistics, |<u_i u_j>| <= <u^2> = M(t)/t^2 (Cauchy-Schwarz), with M the one-axis mean-squared displacement.
- From the paper's D0 = 0.01 sigma^2/s (p. 8): M(4.67 s) = 2 x 0.01 x 4.67 = 0.093 sigma^2, so <u^2> = 0.093 / 4.67^2 = 0.0043 sigma^2/s^2.
- From Fig. 3(b) (t = 0.93 s): the speed histogram peaks near 0.17-0.19 sigma/s, the one-axis standard deviation for a Rayleigh shape, so <u^2> ~ 0.033; scaled with M ~ t^0.86 (p. 5) to 4.67 s this is about 0.005.
- Fig. 1(b) main panel: C_L = 1.2 at 1.2 sigma (about 280 times the bound) and 0.12 at 10 sigma (about 28 times).
- Inset (t = 1.72 s): bound 0.012, C_L about 0.087 at 1.2 sigma (about 7 times).

**Literature.** The method is that of two-particle correlation [C-002].

**Alternatives.** A wrong lag in the caption: at one frame (0.047 s) the bound is 0.43, still below 1.2. A different normalization or unit: possible, not stated. Uniform drift would add a distance-independent term, which the plot does not show. None of these is excluded or confirmed by the paper.

**Standard practice.** Correlations are normally checked against single-particle motion and the pair-mobility prediction (P-7, P-10).

**Strongest reading.** The sign and roughly 1/r shape of the correlations; not their plotted magnitudes with the stated units and lags. The text's conclusions from Fig. 1(b) (p. 2) use only sign and shape, and the Fig. 3 vorticity values do not use these numbers.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(b), Fig. 3(b), p. 8
- **Would settle it:** The definition used for Fig. 1(b), with the single-particle <u^2> at the same lags plotted beside it.
- **Summary:** Plotted correlations exceed the single-particle bound by 7 to 280 times; conclusions drawn from sign and shape are unaffected.

### A-05: flow resembles a Stokeslet

**Check.** Fig. 2 shows entrained tracers and best-fit Stokeslet streamlines; no residuals or fitted strength are given (P-5).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2
- **Summary:** The qualitative resemblance is visible.

### A-06: Faxén corrections negligible

**Claim (verbatim).** "in the far field (r > σ), the Faxén corrections to the tracer velocity are of order O(σ/r)2 and are negligibly small" (p. 8)

**Internal evidence.** (sigma/r)^2 is 0.39 at r = 1.6 sigma and 0.12 at 2.9 sigma, the two radii of Fig. 3, so the stated order is not small. With the particle radius a = sigma/2 the factor is about 0.1 and 0.03.

**Literature.** Note S3 was not supplied.

**Alternatives.** For a Stokeslet, the Faxén term (a^2/6) laplacian(u) is a pressure gradient over viscosity, whose curl vanishes. The vorticity is therefore less affected than the velocity (calculation).

**Standard practice.** A bound at the radii used would be normal (P-5).

**Strongest reading.** The vorticity proxy is probably adequate at leading order, for a reason other than smallness of (sigma/r)^2.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 8, Fig. 3
- **Would settle it:** Note S3 and Fig. S11, or a Stokesian-dynamics estimate at 1.6 sigma.
- **Summary:** The order quoted is not small at the radii used, though vorticity is likely little affected.

## Group A summary

- Verdicts: 4 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
