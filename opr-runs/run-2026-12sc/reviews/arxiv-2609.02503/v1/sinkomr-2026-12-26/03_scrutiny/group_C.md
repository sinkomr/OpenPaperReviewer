# Group C: Efficiency and resolution

### C-01: Loss-only fidelity eta^k

**Check.** Recomputed 0.99^16 = 0.851; Fig. 3a agrees.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Follows from the binomial loss model; 0.99^16 = 0.851.

### C-02: Resolution element falls with k

**Claim (verbatim).** "σn grows gently (nearly linearly) with n, while the peak spacing µn+1 −µn itself also shrinks slightly" (p. 9-10)

**Internal evidence.** No histogram, table or plot of mu_n or sigma_n appears, and no supplement exists. The model behind Figs. 3, 5 and 6 is built on them.

**Literature.** No outside source is needed to judge this; it is checked from the paper itself.

**Alternatives.** Peak compression could also come from the pulse-processing method.

**Standard practice.** Checklist items P-1 apply.

**Strongest reading.** Nothing beyond the statement itself can be checked.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 9
- **Would settle it:** A table of mu_n and sigma_n with uncertainties, and the histogram.
- **Summary:** The fitted centres and widths are not given or plotted.

### C-03: Resolution comparable with efficiency

**Claim (verbatim).** "degradation from resolution alone is of the same order of magnitude as degradation from detection efficiency alone." (p. 10; Fig. 3)

**Internal evidence.** Fig. 3 at k = 16, read from the plot (±0.005): resolution-only F = 1.00, 0.992, 0.954, 0.889, 0.816 for FWHM1 = 0.2 to 0.6 eV; efficiency-only 0.984, 0.851, 0.44 for eta = 0.999, 0.99, 0.95. Whether the two are comparable depends on which values are paired.

**Literature.** No outside source is needed to judge this; it is checked from the paper itself.

**Alternatives.** No other reading changes the outcome.

**Standard practice.** Checklist items P-6 apply.

**Strongest reading.** For FWHM1 of 0.4 to 0.6 eV the resolution loss at k = 16 (5 to 18 %) is comparable with the loss at eta of 0.99 to 0.999.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3
- **Would settle it:** State the ranges for which the comparison is made.
- **Summary:** True for poor resolution in the plotted range; negligible at 0.2 eV.

### C-04: Resolution always caps fidelity near 90 %

**Claim (verbatim).** "resolution-driven degradation is never negligible in size, and leaving it unaddressed prevents reaching fidelities above roughly 90 %." (p. 10)

**Internal evidence.** Fig. 3b: for FWHM1 = 0.2, 0.3 and 0.4 eV, F_n stays at or above about 0.95 for every n up to 16 with no rejection; at 0.6 eV it is above 0.90 up to n of about 8. Fig. 5 starts at 0.954 (0.4 eV) and 0.992 (0.3 eV) at n = 16. The TES paper [37] reports 0.20 and 0.37 eV for its two devices [C-008].

**Literature.** No outside source is needed to judge this; it is checked from the paper itself.

**Alternatives.** A limit of about 90 % would hold for FWHM1 near 0.5 eV or worse at high n only. No headline claim or plotted result uses the figure; the paper's own Fig. 3b and Fig. 6 (pp. 11, 18) show the range dependence, and the case for a reject option stands for poorer resolution.

**Standard practice.** Checklist items P-6 apply.

**Strongest reading.** At FWHM1 of 0.5 to 0.6 eV and high n, unaddressed resolution keeps F below about 0.9.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3b, Fig. 5; C-008
- **Would settle it:** Restate with the resolution and photon-number range.
- **Summary:** Fig. 3b shows resolution-only fidelity above 95 % up to k = 16 for FWHM1 of 0.4 eV or better.

## Group C summary

- Verdicts: 1 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-02
- Registry changes made in this phase: none
