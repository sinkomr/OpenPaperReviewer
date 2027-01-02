# Group A: Framework and assumptions

### A-01: Criterion extended to partitioned topologies

**Claim (verbatim).** "Here, a Sequential Precision Quantization Reliability criterion is extended to arbitrarily partitioned, subarray-resolved topologies." (Abstract)

**Internal evidence.** Sec. III writes ΔR = Sδ with unequal windows and per-partition µj, and Sec. III.C and SM S6-S10 give an exact n = 3 integral. I re-derived the small-window volume and checked S9 and Eq. 6 by Monte Carlo (A-08). Eq. 2 is written for square invertible S in practice (|det S|); "arbitrarily" partitioned networks with more measurements than partitions are stated but not worked.

**Literature.** The starting point is the cyclic-symmetry criterion of [13] [C-001], which has the same Laplace prior and volume integral.

**Alternatives.** Not an observation.

**Standard practice.** P-2: the construction is reproducible from the text.

**Strongest reading.** The formalism of [13] carries over to unequal windows and unequal partition scales.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. III, Eqs. 1-6, SM S6; C-001
- **Summary:** The extension is a correct change of variables and volume integral; its meaning is judged under A-02.

### A-02: Φ as confidence of no breakdown

**Claim (verbatim).** "The SPQR criterion (Φ) indicates a confidence level (percent probability) that a QHARS has not experienced quantization breakdown." (Sec. III)

**Internal evidence.** P(A) (Eqs. 1-2) is the prior probability mass of the defect states whose predicted deviations fall inside the windows, centred on nominal. The measured values enter only through the window widths, not through where the readings fall. The mass includes the fully quantized neighbourhood and is not conditioned on anything, so 1 − P(A) is not the probability, given the data, that no element has broken down. A continuous prior also has no "no breakdown" state to assign probability to. A concrete test with the paper's own numbers: one element failing by µ = 1 Ω in either 39-element arm gives ΔR78 = 1 Ω (window 1.27 Ω), ΔR40 = 1 Ω or 0 (15.75 Ω) and ΔRΔ = 40 Ω (220.82 Ω). It passes all three windows, for any of 78 of the 79 elements, while Φ = 92.7 % is reported for the same windows. The paper does define P(A) as the share of the assumed defect space that could hide inside the windows (SM pp. 22, 24); the objection is to reading 1 − P(A) as confidence that this array has not broken down. (The plotted 78-element mean, +0.87 Ω, is not used by the criterion.)

**Literature.** [13] [C-001] uses the same definition.

**Alternatives.** 1 − P(A) is better read as a figure of merit for how much of the assumed fault space a set of windows would reject.

**Standard practice.** P-11: a false-pass probability for stated fault hypotheses, or a posterior with a finite prior weight on zero fault. P-3: no measurement with a known or injected fault is shown.

**Strongest reading.** 1 − P(A) is the Laplace-prior probability that a random defect vector would be rejected by the windows.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eqs. 1-2; Sec. IV.B windows
- **Would settle it:** The probability that each specified fault (one element, each partition) passes all windows, computed with readings noise and offsets.
- **Summary:** Φ is a prior-volume figure of merit, not the probability that the array has not broken down.

### A-03: Two-terminal boundary verification is enabled

**Claim (verbatim).** "By mapping resistance deviations to non-uniform observation windows, two-terminal boundary verification is enabled." (Abstract)

**Internal evidence.** The mapping is shown. Verification is not: with the measured DSB windows a 1 Ω fault in either arm passes (A-02). Detection of every single-element fault needs, for each partition, a measurement whose window is below the shift that fault produces. That holds for the shunt (1521 Ω against 220.82 Ω) but not for the arms. At the projected ideal floors (ε78 ≈ 0.10 Ω) it would hold, but those floors were not reached.

**Literature.** The companion guide [C-002] checks devices by longitudinal resistance and contact-pair measurements; it is not a source for a terminal-only test.

**Alternatives.** None apply.

**Standard practice.** P-9: no independent check (Rxx, contact pairs) that the tested array is in fact quantized is reported. P-3: no positive control.

**Strongest reading.** Terminal measurements can exclude faults whose terminal shift exceeds the achieved accuracy; with the achieved data this covers the single-element shunt, not the arms.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. IV.B, Fig. 4, SM p. 30
- **Would settle it:** DSB data with windows below 1 Ω on the series paths, or a demonstration on an array with a deliberately degraded element.
- **Summary:** With the measured windows a 1 Ω arm fault goes undetected.

### A-04: Laplace prior gives an upper bound

**Claim (verbatim).** "a Laplace distribution is assumed for the defect scalars ... a conservative upper bound for 𝑃(𝐴)." (Sec. III; SM p. 23)

**Internal evidence.** At equal scale the Laplace density at zero (1/2µ) exceeds the Gaussian one (1/(√(2π)µ)), so Laplace gives the larger small-window P(A) of those two. That comparison does not bound priors in general: any prior concentrated more near zero (smaller µ, or a point mass at no fault) gives a larger P(A). The paper states δ ≥ 0 yet uses a two-sided prior. That choice does not lower P(A) here: its own nonnegative-prior value is 0.0551 against 0.0730 (SM p. 31), which I reproduce, and at the ideal floors the nonnegative prior gives 7.5e-9 against 6.7e-8.

**Literature.** Not checked against a source.

**Alternatives.** Not an observation.

**Standard practice.** P-11: show P(A) under several priors.

**Strongest reading.** Laplace is more cautious than a Gaussian of the same scale in the small-window regime.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SM p. 23, p. 31
- **Would settle it:** P(A) tabulated for alternative priors and scales.
- **Summary:** Conservative relative to an equal-scale Gaussian only, not a general bound.

### A-05: Breakdown resistivity reported as about 1 Ω

**Claim (verbatim).** "a microscopic breakdown parameter ... represents the longitudinal resistivity exhibited by an element that has experienced a phase transition out of the quantum Hall effect and has been reported as about 1 Ω" (Sec. III, p. 5)

**Internal evidence.** Asserted by citation only.

**Literature.** Alexander-Webber et al. [C-003] define the breakdown current at Vxx = 10 µV, stated as ρxx ≈ 0.01 Ω, one hundred times smaller. Tzalenchuk et al. [C-004] report Rxx = 0 below breakdown and a contact resistance of about 1.5 Ω; I found no 1 Ω breakdown resistivity in the preprint. Yang et al. [C-005] report Rxx > 3 Ω in a sample that is dissipative at 100 µA, not a threshold of about 1 Ω. Jeckelmann and Jeanneret [C-006] could be read only as an abstract. The companion guide [C-002] uses Rxx below 1 Ω to mark the onset of the plateau, and asks for fields a few tesla beyond that for metrological use. The authors' answer is that µ marks the phase transition, not a compliance limit, and that a mΩ threshold would be arbitrary (SM p. 28); that supports a modelling choice, not the statement that about 1 Ω has been reported.

**Alternatives.** 1 Ω may be meant as an order-of-magnitude modelling scale.

**Standard practice.** P-12: not met.

**Strongest reading.** 1 Ω is a chosen modelling scale; the accessible sources do not establish it as the resistivity of a broken-down element.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. III; C-003, C-004, C-005
- **Would settle it:** A quoted value, with page, from a cited source, or the measured Rxx of an element driven into breakdown.
- **Summary:** The accessible cited works do not report about 1 Ω; one uses 0.01 Ω as its breakdown criterion.

### A-06: 1 Ω is a conservative choice

**Claim (verbatim).** "This allows the value of 1 ohm to be a conservative representation of the loss of quantization" (SM p. 26)

**Internal evidence.** The paper's argument (SM p. 26) is that breakdown is abrupt and takes ρxx "several orders of magnitude beyond the ohm range". P(A) falls as µ^-n (n = 3 for this device), so if every element that has left the quantum Hall state shifts by 1 Ω or more, assuming 1 Ω overstates P(A) and is indeed conservative. The premise is what is not shown: no resistance-current data are given, and [26] already calls ρxx ≈ 0.01 Ω breakdown [C-003]. If smaller dissipative states are possible, a large µ is the optimistic choice. Recomputed for the 79-element device (Monte Carlo of Eqs. 1-2):

| µ (Ω) | P(A) measured Y-Δ | P(A) ideal-floor Y-Δ |
|---|---|---|
| 0.01 | > 0.999 | 5.9e-3 |
| 0.1 | 0.77 | 4.3e-5 |
| 0.3 | 0.37 | 2.2e-6 |
| 1 | 0.073 | 6.7e-8 (Eq. 4: 7.05e-8) |
| 3 | 0.0098 | 2.6e-9 |
| 10 | 0.00087 | 7.0e-11 |

With µ = 0.1 Ω even the ideal projection misses 5σ (P ≈ 6e-7). Partly dissipative elements between mΩ and 1 Ω are outside the model; the paper calls such a designation arbitrary (SM p. 28), but 1 Ω is already about 1 µΩ/Ω of the 1 MΩ path.

**Literature.** [C-003] uses 0.01 Ω as the breakdown threshold. That is an onset criterion, so it does not by itself show that stable states exist between 0.01 and 1 Ω.

**Alternatives.** A runaway transition that always jumps past 1 Ω would justify it; no data here show that.

**Standard practice.** P-12: sensitivity to µ is not shown.

**Strongest reading.** Conservative if breakdown always exceeds 1 Ω; that condition is asserted, not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eqs. 3-4, p. 5, SM pp. 26, 28; C-003
- **Would settle it:** Measured Rxx-versus-current data showing no stable state below 1 Ω, or results quoted as a function of µ.
- **Summary:** Conservative only if breakdown always exceeds 1 Ω, which is not shown.

### A-07: Small-window formula

**Check.** Eq. 3 follows from the box volume 8ε1ε2ε3 divided by |det S| = 2 times the prior density 1/(8µ³); I reproduce it, and Eq. S9 expands to it. The formal condition is that the image of the box in defect space is small against µ.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The geometry and prefactor are right.

### A-08: Equal-window closed form

**Check.** Eq. 6 agrees with Monte Carlo at ε/µ = 0.3 (0.00945), 1 (0.162) and 3 (0.743), and SM Eq. S9 agrees for unequal windows (0.539 at the measured values).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Closed forms verified numerically.

### A-09: Y-Δ favoured by orders of magnitude

**Claim (verbatim).** "The ratio between Eq. 3 and 4 is thus hypothesized to favor Y-Δ cases by a few orders of magnitude in P(A)." (Sec. III.B)

**Internal evidence.** The sentence before it sets the premise: the windows are "expected to take on ideally similar orders of magnitude" (Sec. III.B, p. 9). For windows that are equal in ohms, Eq. 3 / Eq. 4 = 1521/2 ≈ 760, which is "a few orders of magnitude". The premise does not hold for the paper's own paths: εΔ/ε40 = 14 as measured (exact gain 7.4) and about 4000 at the ideal floors, where the series path ε40 is measured by CCC and the star-mesh set gives 7.05e-8 against 1.34e-8 for the series set. With equal relative noise (εΔ/ε40 = 1599/40) the gain is 19.

**Literature.** None cited.

**Alternatives.** Not an observation.

**Standard practice.** P-4.

**Strongest reading.** For equal windows in ohms, star-mesh gains nearly three orders; at the windows the paper measures or assumes, it gains much less or loses.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III.B p. 9, Eqs. 3-4, SM p. 31
- **Would settle it:** A comparison at the noise floor each path can actually reach.
- **Summary:** True for equal windows in ohms; the paper's own windows are not equal.

### A-10: Element-by-element testing infeasible, per [7]

**Claim (verbatim).** "the element-by-element process of verification, which involves confirming the longitudinal resistance of the element (ρxx), becomes infeasible owing to the number of electrical leads required [7]." (Sec. I)

**Internal evidence.** The statement is plausible from lead counting.

**Literature.** The accessible copy of the companion guide [C-002] describes Rxx and contact-pair checks of devices but I found no discussion of per-element verification of arrays or of the lead count.

**Alternatives.** Not an observation.

**Standard practice.** Not applicable.

**Strongest reading.** Per-element probing of large arrays needs many extra leads; the cited guide is not shown to say so.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. I; C-002
- **Would settle it:** The section of [7] that makes the statement.
- **Summary:** Reasonable, but the cited guide does not appear to say it.

## Group A summary

- Verdicts: 3 Supported, 5 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01, A-02, A-05, A-07, A-08
- Registry changes made in this phase: none
