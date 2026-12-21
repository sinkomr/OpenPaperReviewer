# Group E: Acceptance rule and uncertainty

### E-01: Interval-overlap acceptance

**Claim (verbatim).** "A candidate fluctuator configuration was deemed consistent with experiment only if, for every measured observable, the simulation interval defined by the estimated numerical uncertainty overlapped the corresponding experimental confidence interval." (p. 3)

**Internal evidence.** The rule is stated clearly. Six observables are tested, each by overlap of two intervals. The paper does not say what level of confidence the intersection carries. A rule of this kind is an exclusion test: a configuration is rejected if any one of six intervals misses. The rule widens a configuration's chances by the simulation interval and narrows them with every added observable. The experimental intervals are not independent 95% intervals: they come from one fit, and [15] sets them by raising chi-squared to the 95% point of a chi-squared distribution with 12 degrees of freedom (my reading of its supplement), which makes each marginal interval wider than a one-parameter 95% interval [C-001]. The net confidence of the intersection is therefore not 95%, in either direction. The simulated interval covers only permittivity, electron count and mesh error (E-03).

**Literature.** [14] reports 68% and 95% regions from a probability density, with a prior [C-004]. [15] gives no covariance [C-001].

**Alternatives.** Rejection of the true configuration by one of six intervals (if intervals were 95% marginal and independent, about 26% = 1 - 0.95^6 of true configurations, computed here); or inclusion of a wrong configuration because simulation intervals are wide.

**Standard practice.** An acceptance rule has a stated level and the correlation of its inputs is handled (P-3, P-4, P-20, P-21).

**Strongest reading.** The rule returns the set of grid configurations not excluded by any of six interval overlaps; it is a consistency screen without a stated confidence level.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 3; C-001
- **Would settle it:** the rule restated as a likelihood or a stated-confidence region using the lever-arm covariance, and recovery rates on synthetic data.
- **Summary:** The rule is clear but carries no stated confidence and combines non-independent intervals, and the final region depends on it.

### E-02: Configurations consistent "within 95% confidence"

**Claim (verbatim).** "We varied the location, orientation and magnitude of displacement of the monopole and determined the configurations consistent with each dataset within 95 % confidence." (p. 4)

**Internal evidence.** The 95% applies to each experimental interval (as printed on p. 3), not to the sets. The six sets are intersected (E-01). For the shift, no interval is given (B-02). The words suggest the final localization is a 95% result; the paper does not show that.

**Literature.** As E-01 [C-001].

**Alternatives.** As E-01.

**Standard practice.** A statement of confidence applies to the reported region (P-3, P-20).

**Strongest reading.** Each dataset was tested against a stated experimental 95% bound (for five; the shift has none stated); the joint level is unstated.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 3 to 4
- **Would settle it:** the stated confidence of the final region.
- **Summary:** "95%" attaches to each input, not the region, and no interval is stated for the shift.

### E-03: Uncertainty budget

**Claim (verbatim).** "For each parameter, we take the maximum relative deviation from the nominal result along the linecut as the corresponding uncertainty and propagate it into the simulated detuning lever arms and gate-referred voltage shifts." (App. B, p. 7)

**Internal evidence.** Three model uncertainties: oxide permittivity (8 versus a nominal 10), sensor electrons (16, 18, 20) and mesh error (3% for the sensor chemical potential, 0.1% for the excluded potential). The deviations are taken along one linecut "through the center of the sensing dot", for the P gate only, and the resulting percentages are not stated; Fig. 6 shows curves that nearly coincide (visible differences of a few ueV only between about 55 and 65 nm depth, read from the plot). They are then applied to all positions and all gates. Not varied: gate geometry, gate thickness and overlaps, tuning voltages, Si and SiGe permittivities, band offsets, fixed charge, the interpolation error, the tuning offsets and temperature model in the experimental lever arms (B-04), and the uncertainty of alpha_P. The permittivity of ALD alumina is taken as 10, with 8 as the alternative; the range used is not justified by a source in the paper.

**Literature.** None needed (the lever-arm systematics are in [C-001]).

**Alternatives.** A broader budget would widen the accepted region and could change which dipoles survive.

**Standard practice.** An uncertainty budget lists the main inputs and their effect on the result at the location of the result (P-3, P-4).

**Strongest reading.** The budget covers permittivity, electron count and mesh at the sensing dot; the other main model inputs are not covered.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: App. B, Fig. 6
- **Would settle it:** a sensitivity analysis over geometry, tuning and permittivities at the TLF's candidate positions.
- **Summary:** Only three inputs are varied, along one linecut away from the reported region.

## Group E summary

- Verdicts: 0 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01, E-03
- Registry changes made in this phase: none
