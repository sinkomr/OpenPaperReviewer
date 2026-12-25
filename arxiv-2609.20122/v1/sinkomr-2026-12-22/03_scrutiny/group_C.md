# Group C: Damping and amplitude

### C-01: Amplitude roughly constant

**Check.** No monotonic trend in Fig. 3b, but reading the 95 % intervals gives χ² ≈ 48 for 8 degrees of freedom about the weighted mean; 30 K (0.018) and 86 K (0.050) differ by a factor 2.8.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b
- **Would settle it:** Repeated scans giving the run-to-run scatter.
- **Summary:** No trend, but the scatter is larger than the quoted intervals.

### C-02: Lifetime bound below 70 K

**Claim (verbatim).** "Below 70 K, the coherent oscillation persists beyond the measured time window, yielding a lower bound of τ ≳ 80 ps for the lifetime." (p. 3)

**Internal evidence.** The paper's own 40 K fit curve corresponds to τ ≈ 70 ps, and 9 K to 87 ps. Unconstrained fits to the plotted data (to 24 ps) give 42 ± 24 ps (9 K) and 39 ± 17 ps (40 K). The record is 40 ps, half the claimed bound.

**Literature.** No outside value is used.

**Alternatives.** Low signal-to-noise leaves τ poorly determined; a fit hitting a flat envelope looks like a long lifetime.

**Standard practice.** P-3, P-12: no uncertainty, fit range or profile likelihood for τ is given. The refit here uses only the displayed 24 ps.

**Strongest reading.** The data show no clear decay over the window; a firm bound near 80 ps is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a
- **Would settle it:** Fits over the full 40 ps with a confidence interval on 1/τ.
- **Summary:** The bound has no stated uncertainty and the plotted data allow much shorter lifetimes.

### C-03: Lifetimes of 76 ps at 86 K and 20 ps at 93 K

**Claim (verbatim).** "The decay becomes resolvable near 86 K, where τ = 76 ps, and increases rapidly upon further warming, with the lifetime decreasing to τ = 20 ps at 93 K." (p. 3)

**Internal evidence.** The plotted fit curves give τ ≈ 75 ps at 86 K and ≈ 27 ps at 93 K (text: 20 ps). Fits to the plotted data give 66 ± 39 and 26 ± 14 ps. A Lorentzian line with these τ has FWHM 1/(πτ) = 4 and 16 GHz, far below the 49 and 64 GHz of Fig. 3c.

**Literature.** None needed.

**Alternatives.** A weaker signal at 93 K alone would degrade the fit.

**Standard practice.** P-3: no uncertainties; 20 ps versus the plotted 27 ps is unexplained.

**Strongest reading.** The fits suggest faster decay at 93 K than at 86 K, with intervals that overlap widely.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2a, 3c
- **Would settle it:** Lifetimes with intervals at more temperatures between 80 and 100 K and longer records.
- **Summary:** A shorter lifetime at 93 K is suggested; the two numbers are not determined.

### C-04: Strong damping on warming

**Claim (verbatim).** "The resonance softens and becomes strongly damped upon warming toward the Néel temperature." (abstract)

**Internal evidence.** Fig. 3c widths are flat within error from 9 to 93 K (51 ± 19 to 64 ± 41 GHz; χ² ≈ 5 for 8 degrees of freedom about 50 GHz). A record of 24–35 ps limits the width of an undamped line to roughly 35–50 GHz, so these widths are consistent with resolution. The only evidence for damping is the single 93 K time-domain fit (C-03).

**Literature.** Ref. 26 is reported in a search summary to see an abrupt rise in relaxation rate near TN; it was not opened and is not relied on [C-008].

**Alternatives.** Falling signal-to-noise near 101 K explains disappearance without strong damping.

**Standard practice.** P-15: linewidths need a record long compared with τ.

**Strongest reading.** The signal is lost by 101 K and may decay faster at 93 K. At τ = 20 ps, πfτ ≈ 43, still an underdamped mode.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2a, 3c
- **Would settle it:** Longer delay scans and temperature points between 93 and 110 K.
- **Summary:** Disappearance is shown; broadening and strong damping are not.

### C-05: Not resolved near T/TN ≈ 0.86

**Check.** 101 K / 118 K = 0.856; Fig. 2b shows no distinct peak and the refit amplitude is 0.015 ± 0.009.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2
- **Summary:** The 101 K data show no resolved mode.

## Group C summary

- Verdicts: 1 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02, C-03
- Registry changes made in this phase: none
