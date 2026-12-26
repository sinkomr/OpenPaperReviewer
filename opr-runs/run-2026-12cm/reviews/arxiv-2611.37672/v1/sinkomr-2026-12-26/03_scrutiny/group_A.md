# Scrutiny: group A, Set-up, data and processing

### A-01: Decoupled TCSPC imaging

**Check.** Fig. 1a-d shows spot and time-gated images consistent with the described scheme. Missing fluence, detector time response and sigma_ex are handled under A-03 and C claims.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Instrument and decoupled detection scheme are described and Fig. 1 shows their output.

### A-02: Raw-data availability

**Claim (verbatim).** "The data are smoothed with first-order locally estimated scatterplot smoothing (LOESS) and subsequently binned for quasi distant point spacing on a logarithmic scale for improved visualization; the raw data are available in the data repository." (Fig. 2 caption)

**Internal evidence.** The captions of Figs. 2 and 3 point to "the data repository" without naming one; the arXiv listing has no ancillary files. LOESS span and bin widths are not given.

**Literature.** No outside source bears on this.

**Alternatives.** The repository may exist and be named later.

**Standard practice.** P-1, P-8, P-9: an identified repository and processing parameters are expected.

**Strongest reading.** Smoothing and binning are disclosed as steps.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 2 and 3 captions
- **Would settle it:** A repository identifier with the raw decays and image stacks, and the LOESS span and bin widths.
- **Summary:** No repository, DOI or link is given, so the raw data and the effect of smoothing cannot be checked.

### A-03: Second-moment width

**Claim (verbatim).** "the excitation-corrected standard deviation is a model independent analysis of the distribution and remains valid even when the spatial profile deviates from a Gaussian shape during the diffusion process." (p. 3, Eq. (1))

**Internal evidence.** Eq. (1) is a valid variance subtraction. A second moment is weighted by distant pixels, so a background offset or a finite window changes it; neither is described. sigma_ex is not given.

**Literature.** For PL from triplet fusion the emission goes as the square of the triplet density [C-003], so the PL width is not the triplet width (see C-03).

**Alternatives.** Changes of sigma at low signal can come from background.

**Standard practice.** P-5, P-8.

**Strongest reading.** The second moment is a shape-independent measure of the width of the recorded PL.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (1), Figs. 2b, 3b
- **Would settle it:** State sigma_ex, the integration window and background treatment; show late-time line profiles with noise floor.
- **Summary:** The second moment needs no profile model, but depends on background, window and excitation width, none of which are given, and is not the triplet-density width.

## Group A summary

- Verdicts: 1 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-03
- Registry changes made in this phase: none
