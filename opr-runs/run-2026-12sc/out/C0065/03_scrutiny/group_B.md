# Phase 3: Group B, transfer function

### B-01: Two samples show the sigmoidal staircase.

**Claim (verbatim).** "We report the successful implementation of a superconducting sigma neuron in which the input and output signals are represented by magnetic flux." (Abstract)

**Internal evidence.** Fig. 2 shows a periodic sigmoidal staircase over about 4.6 periods for sample 1, and a second sample gives the same shape (inset). The output is inferred from the compensating current of a SQUID coupled to the output arm, which the text states.

**Literature.** Earlier versions with a linear admixture are reported in Refs. 31 and 33 [C-001, C-003].

**Alternatives.** A linear crosstalk term alone cannot produce the steps; a bare SQUID response would not give flat plateaus under flux compensation.

**Standard practice.** Two devices; data not deposited (P-1).

**Strongest reading.** Two devices show a flux-input, sigmoidal flux-output response at 4.2 K.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2
- **Summary:** Two samples show the sigmoidal staircase.

### B-02: Independent refit of the plotted points gives coefficients close to those quoted.

**Claim (verbatim).** "The experimental TF of the fabricated sample (see black dots in Fig. 2) is well described by the quasiperiodic dependence (1) (red curve), with coefficients σf it = −1.04 and αf it = 0.36, close to the target values." (p. 3, Fig. 2)

**Internal evidence.** This review digitised one period from the Fig. 2 inset (43 points) and refitted Eq. (1) with offsets free: α = 0.354, σ = −1.010, rms 2.5·10⁻³. This agrees with the paper within digitisation and window effects (sample 2: α = 0.370, σ = −1.075 against 0.375 ± 0.007 and −1.06 ± 0.01). No uncertainty is given for sample 1.

**Literature.** The parametric form is that of Ref. 34 and Ref. 31 [C-002, C-001].

**Alternatives.** σ fitted from a TF absorbs any linear crosstalk term: a slope kI added to Eq. (1) is equivalent to a changed Tfb and σ. So σ ≈ −1 does not by itself show that both the arms are balanced and the crosstalk is zero.

**Standard practice.** Uncertainty on α and σ for sample 1 (P-21) is missing but does not change the conclusion.

**Strongest reading.** Eq. (1) describes the data with σ close to −1 and α close to 0.37.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2
- **Summary:** Independent refit of the plotted points gives coefficients close to those quoted.

### B-03: Arithmetic is consistent with the fitted values.

**Claim (verbatim).** "The derivative at the period boundary is as small as f ′ (0) = −0.03. The observed deviations from the target values do not exceed 5%" (p. 3)

**Internal evidence.** (1 − 1.04)/(1.36) = −0.029, and the deviations are 4 % in σ and 4.5 % in α. A negative f′(0) means the fitted curve dips slightly below the plateau (about −0.1 % of the step).

**Literature.** Nothing beyond the above.

**Alternatives.** Fit uncertainty of α could exceed the quoted 5 % (not given).

**Standard practice.** Nothing beyond the above.

**Strongest reading.** f′(0) is within a few per cent of zero.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 3
- **Summary:** Arithmetic is consistent with the fitted values.

### B-04: Reproduced from the plotted points when centre, amplitude and offset are free.

**Claim (verbatim).** "the transfer function of the sample was quasiperiodic and could be approximated by a logistic function with a deviation of roughly 0.3% within a single quasiperiod." (Abstract; p. 3)

**Internal evidence.** Refit of the digitised inset: a logistic with free centre, width, amplitude and offset gives rms 3.5·10⁻³ for sample 1, matching 3.4·10⁻³. Sample 2 gives 6.0·10⁻³ against 5.3·10⁻³. The abstract's figure is the sample 1 value.

**Literature.** Nothing beyond the above.

**Alternatives.** Pure Eq. (1) shape could also be called logistic-like at this level; that is what is claimed.

**Standard practice.** The number of free parameters of the logistic should be stated (see B-05).

**Strongest reading.** A shifted and rescaled logistic reproduces sample 1's period to about 0.35 % rms.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2
- **Summary:** Reproduced from the plotted points when centre, amplitude and offset are free.

### B-05: The two rms values come from fits with different numbers of free parameters.

**Claim (verbatim).** "The root-mean-square deviation is 3.4 · 10−3 , very close to the theoretical minimum of 3.1 · 10−3reported in Ref. 34." (p. 3)

**Internal evidence.** The 3.1·10⁻³ minimum is the value for Eq. (3) as written (centre 0.5, only γ free), which this review reproduces (3.08·10⁻³). The plotted sample 1 data fitted with that same one-parameter form give 3.7·10⁻² (sample 2: 4.8·10⁻²), because the inset midpoint sits at x = 0.524 (sample 2: 0.470), about one point spacing from 0.5. With free centre, amplitude and offset the data give 3.5·10⁻³, but then the matching theoretical value is lower (amplitude free: 2.4·10⁻³ for the ideal curve).

**Literature.** Ref. 34 was read as an abstract only [C-002].

**Alternatives.** The offset may be a plotting-window choice (δcl) rather than a device property; either way the two numbers come from different fit forms.

**Standard practice.** Same fit form for theory and data (P-27).

**Strongest reading.** The measured shape is close to a logistic; it is not shown to be within 10 % of the theoretical minimum on an equal footing.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. (3), Fig. 2 inset
- **Would settle it:** Publish the fit function with all free parameters, and refit theory and data identically.
- **Summary:** The two rms values come from fits with different numbers of free parameters.

### B-06: Reference values were not accessible.

**Claim (verbatim).** "Tf b = 54.1 µA, which is 4.2 times larger than the amplitude of the logistic component of the first prototype33 and 10 times larger than that for the second one31." (p. 3)

**Internal evidence.** The earlier amplitudes are not restated. A previous-design sample in Fig. 3 gives a sigmoidal rise of 10.3 µA per period in this review's fit, which would be a factor 5.3; the paper calls that sample only similar to the one in Ref. 31.

**Literature.** Ref. 31 text [C-001] does not print the amplitude; its figures and Ref. 33 [C-003] could not be read.

**Alternatives.** Nothing beyond the above.

**Standard practice.** Nothing beyond the above.

**Strongest reading.** Tfb is much larger than in the previous-design curve of Fig. 3.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001; C-003
- **Would settle it:** The earlier amplitudes printed with their sources.
- **Summary:** Reference values were not accessible.

### B-07: One of the two factors cannot be checked.

**Claim (verbatim).** "in the present work we have Tcl = 0.87 mA, which is 2.5 and 4 times smaller than that for the first33 and second31 prototypes" (p. 3)

**Internal evidence.** This review's fit of Fig. 3 (previous design) gives Tcl = 3.54 mA, 4.1 times 0.87 mA, consistent with the factor 4 for the second design. The first prototype's period was not accessible.

**Literature.** Ref. 33 abstract [C-003] does not give it.

**Alternatives.** Nothing beyond the above.

**Standard practice.** Nothing beyond the above.

**Strongest reading.** The factor of about 4 over a previous-design sample is consistent with Fig. 3.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3; C-003
- **Would settle it:** Tcl of the first prototype.
- **Summary:** One of the two factors cannot be checked.

### B-08: The attribution is asserted without numbers.

**Claim (verbatim).** "This was achieved mainly by shortening the sections of inductors L, Lout, and Lsq located outside the overlap regions, which do not contribute to flux transfer." (p. 3)

**Internal evidence.** No inductance values or simulation of the old and new layouts are given, so the share of each change is not shown. Tfb also depends on the feedback-line coupling to the SQUID, which these changes alter.

**Literature.** Nothing beyond the above.

**Alternatives.** A smaller feedback coupling raises Tfb in current units without raising output flux; the junction size differs from the second prototype's, and the process (finer lines) from the first's.

**Standard practice.** A breakdown by calculated inductance.

**Strongest reading.** Shortening non-overlapping sections is a plausible contributor.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3
- **Would settle it:** Calculated Mout, Lout and SQUID loop inductance for old and new layouts.
- **Summary:** The attribution is asserted without numbers.

### B-09: The numbers could not be found in the accessible source text.

**Claim (verbatim).** "It was f ′ (0) = 0.47 for the first design33 and f ′ (0) = 0.29 for the second one31." (p. 3)

**Internal evidence.** Fig. 3 here shows a previous-design sample with f′(0) = 0.33, which is near 0.29 but is described as a similar sample, not the same one.

**Literature.** Neither value appears in the text of Ref. 31 that was read [C-001]; Ref. 33's abstract [C-003] confirms a sigmoid-plus-linear TF without a number.

**Alternatives.** Nothing beyond the above.

**Standard practice.** Nothing beyond the above.

**Strongest reading.** Earlier prototypes had a substantial linear component.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001; C-003
- **Would settle it:** The values located in Refs. 31 and 33.
- **Summary:** The numbers could not be found in the accessible source text.

### B-10: Performance figure is asserted without data.

**Claim (verbatim).** "a specially designed system of cascaded RC filters was added to suppress noise, substantially improving measurement quality and enabling the magnetic flux stabilization accuracy to be enhanced to about 3 · 10−4 Φ0." (p. 3)

**Internal evidence.** No noise spectrum, repeated sweep or before-and-after comparison is shown, and the way 3·10⁻⁴ Φ0 was obtained is not given.

**Literature.** Nothing beyond the above.

**Alternatives.** Nothing beyond the above.

**Standard practice.** A noise or repeatability measurement.

**Strongest reading.** The data in Fig. 2 are visibly smooth.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3
- **Would settle it:** A residual or repeat-sweep noise figure.
- **Summary:** Performance figure is asserted without data.

### B-11: Refit agrees.

**Claim (verbatim).** "Fitting the experimental TF of sample 2 to Eq. (1) gives σ = −1.06±0.01 and α = 0.375±0.007, again very close to the target values (2) and (4)." (p. 5)

**Internal evidence.** Refit of the digitised points gives α = 0.370, σ = −1.075, consistent. σ differs from −1 by six quoted errors (6 %), and f′(0) = −0.06/1.375 = −0.044, matching the quoted −0.04.

**Literature.** Nothing beyond the above.

**Alternatives.** The raw main-panel data for sample 2 are not shown.

**Standard practice.** Nothing beyond the above.

**Strongest reading.** Sample 2 is within about 6 % of the targets.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 5, Fig. 2
- **Summary:** Refit agrees.

### B-12: Reproduced when the logistic's centre is free.

**Claim (verbatim).** "the TF of the sample 2 is approximated by the logistic function (3) with a root-mean-square deviation of 5.3 · 10−3." (p. 5)

**Internal evidence.** With centre, amplitude and offset free the digitised points give 6.0·10⁻³, close to 5.3·10⁻³. Eq. (3) exactly as written gives 4.8·10⁻² on the plotted window (see B-05).

**Literature.** Nothing beyond the above.

**Alternatives.** Nothing beyond the above.

**Standard practice.** Nothing beyond the above.

**Strongest reading.** A shifted, rescaled logistic matches to about 0.5–0.6 %.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2 inset
- **Summary:** Reproduced when the logistic's centre is free.

## Group B summary

- Verdicts: 6 Supported, 1 Partially Supported, 2 Unsupported, 0 Contradicted, 3 Cannot Evaluate
- Claims that other groups depend on: B-02, B-11
- Registry changes made in this phase: none
