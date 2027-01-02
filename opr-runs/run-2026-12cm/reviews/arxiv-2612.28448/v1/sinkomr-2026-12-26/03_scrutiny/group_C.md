# Group C: Model and fits

### C-01: Screening and the distance law

**Claim (verbatim).** "In particular, the DD interaction can be significantly screened, leading to an effective distance dependence that is steeper than r−6, making it difficult to distinguish unambiguously between DD, DQ, and QQ interactions" (Sec. 2.4.1)

**Internal evidence.** No calculation is given.

**Literature.** The abstract of [31] states that an anisotropic local dielectric with dipole-dipole coupling and higher multipoles cannot be told apart from decay curves [C-006]. The full text of [1], a review of upconversion sensing, contains nothing on dielectric screening or multipole distance laws [C-007]. [34] and [26] could not be judged [C-008, C-004].

**Alternatives.** Uniform macroscopic screening changes the prefactor, not the power of r (recalled electrodynamics).

**Standard practice.** Cite a source that derives the distance-dependent screening. (P-23)

**Strongest reading.** Local-field effects can make the mechanisms hard to separate from decay data, as [31] reports; [1] does not support it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-006; C-007
- **Would settle it:** A source that shows the steeper distance dependence, replacing [1].
- **Summary:** [31] supports the difficulty; [1] does not address it.

### C-02: Exact product removes sampling error

**Check.** For independent occupation the mean of a product is the product of the means, so eq. 5 is exact. My independent implementation of eq. 5 reproduces the paper's derived numbers for LiYF4.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Exact identity for independent sites.

### C-03: Joint fit reproduces concentration trends

**Claim (verbatim).** "The configuration model reproduces the principal concentration-dependent features of the fluorescence decay curves for all three hosts." (Sec. 3.2.3)

**Internal evidence.** One (C_CR, W_R) pair per host follows the large changes of shape with concentration. Deviations are sizeable: at late times the 5% curves differ from the data by ratios of 0.76 to 1.6, hidden by linear residuals.

**Literature.** Not applicable.

**Alternatives.** Continuum fits also follow the trends (Table 4).

**Standard practice.** Log-scale or weighted residuals would show the misfit (P-13). (P-13)

**Strongest reading.** The principal trends are reproduced; point-by-point agreement is treated in F-01.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6
- **Summary:** Principal trends are followed; the misfit is judged under F-01.

### C-04: Selected exponents

**Claim (verbatim).** "For the 30 𝜇s fit start, the minimum-RMS effective exponents are 𝑠 = 9.5, 6.5, and 8.0 for K2YF5, LiYF4, and KY3F10, respectively." (Sec. 4)

**Internal evidence.** Fig. 7 shows the minima where stated. For LiYF4 the RMS only ranges from about 0.0096 to 0.0109 over all s, and later fit starts move it to 10.0 and 9.5.

**Literature.** [31] warns that decay curves may not identify the mechanism [C-006].

**Alternatives.** The normalisation of the traces, which is not described, can move the minimum: on synthetic data made with the model at s = 8, a 10% scale error moved the best s to 7 or 9 (see 05_methods.md).

**Standard practice.** The paper says the values should not be taken as evidence for a mechanism. (P-11, P-21, P-23)

**Strongest reading.** These are the minima for this normalisation and window, not measured exponents. The paper says as much for the window.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 7; Table 2
- **Summary:** Correct as fit output; the values are not robust, which the paper largely says.

### C-05: Parameter uncertainties

**Claim (verbatim).** "standard errors in 𝐶CR are 5.93 × 103, 120, and 1.62 × 103 s−1" (Sec. 3.2.3)

**Internal evidence.** These are 0.3 to 0.6% of C_CR. The paper says they are conditional on exponent and window and omit correlated residuals, structure and model assumptions.

**Literature.** Not applicable.

**Alternatives.** With strongly structured residuals, least-squares standard errors understate the real uncertainty.

**Standard practice.** A block bootstrap or a spread over analysis choices. (P-14)

**Strongest reading.** They are formal errors only. Table 2 itself shows C_CR changing by up to 90 times with fit start.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 3.2.3; Table 2
- **Would settle it:** Uncertainties that include window, exponent, normalisation and concentration.
- **Summary:** Formal errors far below the real spread; the paper states the exclusions.

### C-06: Growth of C_CR with s

**Check.** The LiYF4 values 1.634e4, 1.543e5 and 2.300e6 per second rise by factors of 9.4 and 14.9; Fig. 7 shows the same scale of growth for the other hosts.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Agrees with the quoted values.

### C-07: Effective concentration of 10% samples

**Check.** These are fit outputs and the paper says they are not composition measurements. They come without uncertainties, and the curves miss the LiYF4 10% data by about a factor of two at 3 ms.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Reported as model-derived values, as stated.

### C-08: Discrete and continuum not distinguished

**Claim (verbatim).** "The present data therefore do not clearly distinguish between discrete-site and continuum descriptions of the transfer." (Sec. 4)

**Internal evidence.** For KY3F10 the IH fit has the lower RMS at all three starts; for LiYF4 it is lower at 30 µs, equal at 100 µs and higher at 300 µs. For K2YF5 it is much worse at every start: 0.008565 against 0.004616, 0.007720 against 0.004263, 0.005383 against 0.003461, a ratio of 1.6 to 1.9. Both models use the same two shared parameters and s. The LiYF4 100 µs IH RMS, 0.007682, equals the configuration value in Table 2 to the last digit although s and C_CR differ; this should be checked.

**Literature.** Not applicable.

**Alternatives.** IH for K2YF5 sits at the scan limit s = 10, so a larger s might narrow the gap.

**Standard practice.** Compare models host by host, with residuals. (P-4, P-19)

**Defence pass (Phase 7).** The authors can say that a lower RMS does not establish a better physical description, giving the different numbers of parameters (Sec. 3.2.6), and that both fits leave structured residuals, so an RMS ratio under 2 is not a clear distinction. Configuration and IH have the same number of parameters, and the ratio persists at all three starts, so the finding stands; how much weight such a ratio carries is a matter of judgement.

**Strongest reading.** The data do not separate the two descriptions for LiYF4 and KY3F10. For K2YF5, within the scanned range, the configuration model fits clearly better.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table 2; Table 4
- **Would settle it:** IH fits for K2YF5 with s scanned beyond 10, with residual plots.
- **Summary:** Holds for two hosts; K2YF5 favours the configuration model by 1.6 to 1.9 in RMS.

### C-09: No unique mechanism

**Claim (verbatim).** "These comparisons do not uniquely identify a microscopic interaction mechanism" (Abstract)

**Internal evidence.** Best exponents differ between models, hosts and fit starts, and several sit at the scan limit.

**Literature.** [31] reports the same ambiguity for Sm3+ in another host [C-006].

**Alternatives.** Not applicable.

**Standard practice.** Correctly cautious. (P-23)

**Strongest reading.** The claim as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table 2; Table 4; C-006
- **Summary:** The fits show the stated ambiguity.

### C-10: Hopping term

**Check.** Table 4 and Table 2 give 0.007074, 0.006183 and 0.005558 for IH plus hopping, each the lowest. It has one more parameter, and its minimum is at the s = 10 limit.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Matches the tables.

## Group C summary

- Verdicts: 7 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
