# Group B: Measurement and modelling

### B-01: 500 mT saturates the films

**Claim (verbatim).** "The field was sufficiently high to magnetically saturate the FeCoAlZr layers." (§2.3)

**Internal evidence.** Asserted. No magnetisation loop, field series or anisotropy value is given.

**Literature.** No citation. Soft in-plane saturation well below 500 mT is expected for Fe-rich amorphous films (recalled, not checked).

**Alternatives.** An unsaturated or thermally reduced moment (room temperature, thin layers with reduced ordering temperature) would lower the fitted mSLD, notably for Fe70.

**Standard practice.** MOKE or magnetometry loops at room temperature (P-5).

**Strongest reading.** 500 mT is very likely enough for in-plane alignment, but the paper does not show it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §2.3
- **Would settle it:** Room-temperature M(H) loops for the four samples.
- **Summary:** Saturation is asserted without magnetometry.

### B-02: reported values and uncertainties

**Claim (verbatim).** "The reported values correspond to the posterior median of the sampled distributions, while the associated uncertainties are given by the 16th and 84th percentiles" (§2.3)

**Internal evidence.** Table S2 gives medians and 16th–84th percentiles. Many intervals are very one-sided (ML thickness 42.72 +0.34 −8.85 Å; internal magnetic fraction 0.149 +0.530 −0.138), which points to skewed or multimodal posteriors. Alumina nSLD sits at the upper prior bound 5.7 for three samples (5.680 +0.020, 5.668 +0.031, 5.675 +0.023). Plotted curves use the maximum-likelihood sample, not the tabulated medians. Resolution, scale and background are fixed.

**Literature.** Dynamic nested sampling is a standard tool; records checked [C-002].

**Alternatives.** Fixed instrument parameters and a bounded parameter at its limit can bias correlated parameters.

**Standard practice.** Posterior corner plots and a check of parameters at bounds (P-3, P-25).

**Strongest reading.** The stated summary was applied within one model; the intervals do not include model or fixed-parameter uncertainty.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: §2.3, Tables S1, S2; C-002
- **Would settle it:** Corner plots and a refit with a wider alumina bound.
- **Summary:** Intervals are strongly asymmetric, one parameter sits at its bound, and no posterior is shown.

### B-03: interface regions necessary

**Claim (verbatim).** "These regions were necessary to adequately fit the PNR data." (§3.1)

**Internal evidence.** No fit without the interface regions is shown. A forward calculation from Table S2 (Abelès matrices, Névot–Croce roughness, 2.5% resolution; no refit) reproduces the Fig. 2 peak heights for Fe80. Setting the interface magnetic fraction to 1 lowers the spin-down Q2 peak from 2.8e-4 to 5.9e-5 (observed about 3e-4).

**Literature.** No citation.

**Alternatives.** A crude scan with full moment but a free interface nuclear SLD (2–10e-6 Å⁻², thickness 1–10 Å, other parameters fixed) was made; its closest curves give Q2 = 1.3–1.9e-4. No refit of all parameters was done.

**Standard practice.** Compare evidence or residuals of models with and without the regions; nested sampling provides the evidence directly (P-11, P-25).

**Strongest reading.** Within this model family some extra contrast at the interfaces is needed to reproduce Q2.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §3.1, Table S2
- **Would settle it:** Bayesian evidence for models with and without interface regions, including a nuclear-only one.
- **Summary:** Plausible and consistent with a forward calculation, but the comparison is not shown.

## Group B summary

- Verdicts: 0 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03
- Registry changes made in this phase: none
