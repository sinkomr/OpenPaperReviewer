# Group C: Temperature

### C-01: not observable above 90 K
**Check.** Fig. 3c shows one maximum at 90-120 K and structure up to 80 K. As a statement about what can be seen it holds.
- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** No separate peaks are visible at 90 K and above.

### C-02: symmetric single Lorentzian shows the splitting would have been seen

**Claim (verbatim).** "Because the split bands have different intensities, we expect that the broadened MDCs at high temperatures to remain asymmetric if the splitting remains. However, we find that the MDCs above 90 K are symmetric and can be fit by a single Lorentzian." (p. 4)

**Internal evidence.** The reviewer traced the plotted fit curves of Fig. 3c from the figure file and refitted them (Topic 2). The 80 K curve is reproduced by two Lorentzians 0.065 Å^-1 apart, FWHM 0.10 Å^-1, weight ratio 0.59, with a linear background. The 90-120 K curves have single-Lorentzian FWHM 0.17 Å^-1. A synthetic pair with the same weight ratio, 0.055 Å^-1 apart with FWHM 0.13 Å^-1, is fitted by one Lorentzian of FWHM 0.169 Å^-1 with an r.m.s. residual of 1.3 % of peak height; the 90 K curve leaves 1.3 % against one Lorentzian. At 0.045 Å^-1 (FWHM 0.145) the residual is 0.6 %. So asymmetry would not reveal a splitting of 0.045-0.055 Å^-1 at these widths. An unchanged 0.065 Å^-1 splitting fits less well (2.6 %). The paper's own forced two-peak fit allows up to 0.060 Å^-1 at 90 K (Fig. 3d). The paper also notes that the jump in width between 80 and 90 K is "likely not physical" (0.10 to 0.17 Å^-1 here), which is what a splitting absorbed into one peak would produce.

The plotted 110 K and 120 K "single Lorentzian" curves carry small local shoulders (near -0.15 and -0.22 Å^-1) that follow the data; one Lorentzian on a smooth background has none.

**Literature.** Finite resolution and background enter the measured line [C-016]. Earlier work also reports a temperature-dependent rigid shift of these bands of about 20 meV between 6 and 170 K [C-002], which moves where an EF MDC cuts them.

**Alternatives.** Broadening at constant or slightly reduced splitting; a band shift; both unexcluded.

**Standard practice.** P-13, P-7: a two-peak fit with widths constrained from a model of Γ(T), or a simulation like the one above.

**Strongest reading.** At 90 K and above the data are consistent with no splitting and also with most of it remaining.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c, 3d, p. 4
- **Would settle it:** Fits of the raw MDCs with constrained widths and a stated upper limit on Δk at each temperature.
- **Summary:** At the observed widths one Lorentzian also fits a pair split by most of the low-temperature value.

### C-03: Δk falls from 50 to 80 K

**Claim (verbatim).** "we observe a definite trend within the temperature range where the splitting can be fitted well, where the ∆kF of the split bands becomes smaller from 50 K to 80 K." (p. 4)

**Internal evidence.** Fig. 3d: 0.076 at 50 K, 0.064 ± 0.011 at 80 K, a difference of about 1.1 times the larger 1σ bar. The points fall monotonically. The reviewer's refits of the traced fit curves return 0.064-0.065 Å^-1 at 80 K with equal or free widths; being refits of the plotted model curves, they do not test the dependence on the fit model.

**Literature.** None needed.

**Alternatives.** Correlation between width and separation as the peaks merge; the band shift of [C-002].

**Standard practice.** P-3, P-7: one temperature series, fit model not varied.

**Strongest reading.** The fitted separation decreases by 10-25 % up to 80 K, at low significance (about one standard error).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c, 3d
- **Would settle it:** A repeat series and fits with alternative constraints.
- **Summary:** A modest downward trend of about one error bar, from a single temperature series.

### C-04: suppressed with temperature

**Claim (verbatim).** "The splitting is apparently suppressed with increasing temperature" (Abstract)

**Internal evidence.** C-01 to C-03: peaks merge; linewidth grows; fitted Δk falls a little up to 80 K; above that the fit is set to one peak and Δk is plotted as zero.

**Literature.** [C-003] sees the split bands unchanged in structure between 16 K and 1.5 K, which does not test this range.

**Alternatives.** Loss of resolution by broadening (not excluded, C-02).

**Standard practice.** P-13.

**Strongest reading.** The splitting stops being resolvable by about 90 K, and its fitted value may shrink slightly before that.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c, 3d
- **Would settle it:** An upper limit on Δk above 90 K that lies well below the low-temperature value.
- **Summary:** Loss of resolvability is shown; closure of the splitting is not.

### C-05: changes are intrinsic
**Check.** The 50 K spectrum taken after cleaving, before warming, shows the splitting, and it returns on cooling (Fig. 3c), so irreversible contamination is not the cause of the high-temperature line shape (P-5).
- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The splitting is seen before warming and again after cooling.

## Group C summary

- Verdicts: 2 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02, C-04
- Registry changes made in this phase: none
