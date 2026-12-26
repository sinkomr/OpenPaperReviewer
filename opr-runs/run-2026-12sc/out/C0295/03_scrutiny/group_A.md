# Group A scrutiny

### A-01: Origin of flux jumps

**Check.** Sec. 2.3 and Fig. 1 give the standard mechanism: a periodic V–Φ curve gives a flux-locked loop several stable points. Figs. 4 and 8 show steps at multiples of a common size. The wording on p5 that the loop flux 'is quantized' is loose (what matters here is that the response is periodic in applied flux), and the conclusion does not depend on it.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Standard mechanism, consistent with the observed quantized steps.

### A-02: Jumps propagate if uncorrected

**Check.** An uncorrected step of order 10^5–10^6 ADU against a scatter of order 10^4 ADU (Table 2) would pass into any linear filtering or map-making.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Follows from the step size relative to the noise.

### A-03: Current bound on r

**Claim (verbatim).** "Current observations constrain this parameter to r < 0.036 at 95% confidence level [4, 5]." (Sec. 1, p2)

**Internal evidence.** Asserted by citation.

**Literature.** [4]'s own result is r < 0.037 [C-001] and [5]'s is r < 0.032 [C-002]; both also quote r < 0.036 from the 2021 BICEP/Keck analysis, which does report it [C-003].

**Alternatives.** Not applicable.

**Standard practice.** The number should be cited to its source, or the tighter bound of [5] quoted (P-3).

**Strongest reading.** A bound of r < 0.036 holds; both cited papers quote it second-hand, neither is where it comes from, and [5] gives a tighter one.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001; C-002; C-003
- **Would settle it:** Cite BICEP/Keck 2021, or quote r < 0.032 with [5].
- **Summary:** Number is right but the cited works report 0.037 and 0.032.

### A-04: Sensitivity goals

**Claim (verbatim).** "LiteBIRD [11], Simons Observatory [12], and CMB-S4 [13] aiming to reach sensitivities corresponding to σ (r) ∼ 10−3 or better." (Sec. 1, p3)

**Internal evidence.** Asserted by citation.

**Literature.** The abstract of [12] states a target of σ(r) = 0.003 for Simons Observatory [C-004], three times the quoted level. [11] and [13] were not opened.

**Alternatives.** A loose reading of '∼' could cover 3×10^-3, but 'or better' points to 10^-3 or below.

**Standard practice.** Quote each experiment's own target.

**Strongest reading.** All three aim at σ(r) of a few times 10^-3 or lower.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-004
- **Would settle it:** Give Simons Observatory's σ(r) = 0.003 separately.
- **Summary:** Simons Observatory targets 0.003, not 0.001 or better.

### A-05: Stability of operating points

**Check.** Linearizing the loop, τ dVout/dt = G·Vsq(φext − M Vout/R) − Vout, gives decay when G (M/R) dVsq/dφ > −1. Positive slope is stable for the sign convention of Eq. 1; points with steep enough negative slope are unstable, as stated for high loop gain.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Agrees with a linearized loop analysis.

### A-06: Finite gain shortens the jump

**Claim (verbatim).** "the finite loop gain and the non-horizontal feedback load line can make the flux jump slightly lower than one flux quantum" (Sec. 2.3, p6)

**Internal evidence.** Fig. 1 draws stable points about 0.92 Φ0 apart. Reviewer's calculation: with slope S on the branch and loop gain L = G S M/R, the output satisfies V/(GS) = φext − MV/R − φb. Moving to the next branch (φb → φb − Φ0) changes V by ΔV = Φ0 (R/M) L/(1+L), which is below Φ0 R/M. For an integrating loop (L → ∞ at low frequency) ΔV = Φ0 R/M exactly.

**Literature.** [27] was sought and not reached [C-008]; the verdict does not rest on it.

**Alternatives.** Not applicable.

**Standard practice.** Stating whether the loop integrates would fix the size of the effect.

**Strongest reading.** A finite-gain proportional loop gives jumps below one quantum in output units.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Follows from a linearized loop model.

### A-07: Conversion factor

**Check.** Recomputed: ΔV = 100 kΩ × 10.4 µA = 1.040 V; qDAC = 20/65535 = 3.052×10^-4 V; 1.040/3.052×10^-4 = 3408 counts; ×128 = 4.362×10^5 ADU per Φ0. No uncertainty is given on the nominal parameters.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Arithmetic reproduces 4.36×10^5 ADU.

### A-08: EBEX real-time correction

**Check.** The EBEX flight paper [29], read as arXiv:1407.6894, describes jumps found in the SQUID DC output and undone by adjusting the flux bias until the original operating point returns [C-005].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The cited paper describes this.

### A-09: Existing libraries are unsuited

**Claim (verbatim).** "their exact methods are computationally expensive, whereas their approximate implementations are not optimized for the characteristics of our data." (Sec. 1, p3–4)

**Internal evidence.** No benchmark, run time or comparison is shown (P-19).

**Literature.** PELT [26] is exact and linear in cost when the number of change points grows with the data; with few change points that condition does not hold [C-006]. A one-dimensional regression tree is a greedy recursive split, the binary-segmentation family described in the change-point literature [C-007].

**Alternatives.** The libraries might be adequate, especially their binary segmentation, which is close to what the tree stage does.

**Standard practice.** A comparison of run time and accuracy on the same timestreams is normal when a new detector is motivated this way.

**Strongest reading.** Exact search can be costly for series of 10^5–10^6 samples; unsuitability of the approximate methods is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 1; C-006; C-007
- **Would settle it:** Run PELT and binary segmentation on the same data and report accuracy and run time.
- **Summary:** No comparison is shown.

## Group A summary

- Verdicts: 6 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-06, A-07
- Registry changes made in this phase: none
