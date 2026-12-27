# Phase 3: Group C, Experiment: field and depth calibration

### C-01: Bias field value

**Check.** Dips in Fig. 5b at tau = 183.5 ns (1H) and 195.5 ns (19F) give f = 1/2tau = 2.72 and 2.56 MHz, both 63.8 mT. The first 13C dips in Fig. S9a (T about 11.7 us at N = 16, 94 us at N = 128) give 63.6-63.9 mT. 'Approximately 70 mT' is about 9 % high. The revival fit is said to use the ODMR field, so this looks like a rounded or misprinted value; the ODMR value would settle it.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5b, Fig. S9a, Methods B
- **Would settle it:** The ODMR frequencies and the field derived from them.
- **Summary:** NMR dips and 13C revivals give about 64 mT.

### C-02: NV-NMR depth distributions

**Claim (verbatim).** "we determine the depth distribution using NV-based nuclear magnetic resonance (NMR) measurements" (p. 5, SI III A)

**Internal evidence.** Eq. S26 averages the NMR contrast with P(d) alone. In an ensemble each depth's NMR signal is multiplied by its background coherence C_bg(d, T), so the background-normalised contrast is the integral of P C_bg C_NMR over the integral of P C_bg. That is the paper's central point (Eq. 2, Fig. 2a). At tau about 185 ns, T = 12, 24, 47 us for N = 64, 128, 256. Reviewer's estimate with a 2 keV-like distribution (mean 5.1 nm) and the paper's power law: surviving coherence 0.68, 0.53, 0.37 and signal-weighted mean depth 5.8, 6.2, 6.6 nm. A fit ignoring the weighting would then tend to return a distribution deeper than the true P(d), by an amount of order 15-30 % in mean depth; the estimate is approximate. A Phase 7 recalculation gave 5.6, 5.9, 6.4 nm, and an unweighted depth-scale fit to weighted synthetic contrasts returned a mean about 28 % too deep (assumed profile, no refit of the data). Fit parameters, uncertainties, layer thickness and T2* are not reported. The 4 keV cut-off is fixed from the 2 keV fit.

**Literature.** The single-NV formulae agree with Pham et al. [C-003]; there the background divides out exactly for one depth, but not for an average over depths.

**Alternatives.** The fitted distribution may still fit the contrast well; fit quality does not test it.

**Standard practice.** Compare with an independent depth measure (SRIM, or another method) and give uncertainties (P-2, P-13).

**Strongest reading.** The NMR data constrain a contrast-weighted effective depth distribution that depends on N.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eq. S26, Eq. 2, Fig. 2a, Figs. S8, S9a; C-003
- **Would settle it:** Refit the NMR data with C_bg(d, T) from the noise fit, iterated to self-consistency, and report parameters with intervals.
- **Summary:** The ensemble NMR model leaves out the depth-dependent background decoherence that the paper shows elsewhere.

### C-03: Mean depths

**Claim (verbatim).** "dµ,2 = 5.09 nm and dµ,4 = 10.6 nm for the 2 keV and 4 keV distributions, respectively" (Fig. 5 caption)

**Internal evidence.** 5.09 nm and 10.6 nm are moments of the fitted distributions (Fig. 5c, S8c). No uncertainty is given; the 4 keV fit needs a fixed cut-off for convergence and has a broad tail beyond 25 nm; C-02 indicates a bias toward deeper values.

**Literature.** Not needed.

**Alternatives.** A different profile family could move the mean.

**Standard practice.** Uncertainty and sensitivity to profile shape (P-2).

**Strongest reading.** The 4 keV ensemble is deeper than the 2 keV ensemble, with fitted means near 5 and 10 nm.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5 caption, Eq. S26
- **Would settle it:** Intervals from the fit and from alternative profile families.
- **Summary:** Values quoted to three figures with no uncertainty and possibly biased deep.

## Group C summary

- Verdicts: 0 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02
- Registry changes made in this phase: none
