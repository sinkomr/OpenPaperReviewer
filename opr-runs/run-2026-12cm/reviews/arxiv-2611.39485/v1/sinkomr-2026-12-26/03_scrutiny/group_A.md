# Group A: Theory

### A-01: holed-membrane equivalence

**Check.** With σrr = 0 in the disk, the disk passes no force to the annulus, whose inner edge is then traction-free; this is the holed-membrane problem. Eq. (6) matches Eq. (40) of the cited work, read as arXiv:2101.06437v1 [C-001].

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. 2, Eq. (6); C-001
- **Summary:** Zero disk stress gives a traction-free inner edge; Eq. (6) matches the cited solution.

### A-02: loss-of-tension stretch and actuation ratio

**Check.** Recomputed: Eq. (6) at r0 = re0 gives 2/(1+k²), k = re0/ro, and Δf = (λe−1)k = k(1−k²)/(1+k²). Eqs. (7)-(8) follow. Valid only in the infinite-prestretch limit, as stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eqs. (7)-(8)
- **Summary:** Algebra follows from Eq. (6).

### A-03: printed closed forms of the optimum

**Claim (verbatim).** "Its maximum with respect to the coverage ratio is ... √5−2 ≈ 0.49, ... Δmax = (√5−1)/2 (√5−2) ≈ 0.30" (Eq. 9)

**Internal evidence.** dΔf/dk = 0 gives k⁴ + 4k² − 1 = 0, so k² = √5 − 2 and k = (√5−2)^½ = 0.486. The printed expression √5 − 2 equals 0.236, and (√5−1)/2 (√5−2) equals 0.146. The decimals 0.49 and 0.30 are right; both closed forms lack a square root over (√5−2).

**Literature.** Not needed.

**Alternatives.** A text-extraction artefact was excluded on a 400 dpi render of the page.

**Standard practice.** P-8.

**Strongest reading.** (re0/ro)opt = (√5−2)^½ ≈ 0.49 and Δmax ≈ 0.30.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (9)
- **Would settle it:** Correct Eq. (9).
- **Summary:** The printed closed forms evaluate to 0.236 and 0.146, not the quoted 0.49 and 0.30; a square root is missing.

### A-04: optimal coverage estimate

**Claim (verbatim).** "This provides an estimate for the electrode coverage ratio that maximizes the actuation ratio." (Abstract)

**Internal evidence.** Eq. (8) and its maximum (k = 0.486). The text states the condition that λo be large. The review solved the finite neo-Hookean traction-free-hole problem numerically: at k = 0.486, Δ is 0.236, 0.281 and 0.299 at λo = 1.78, 2.5 and 5, against 0.300 from Eq. (9). At λo = 1.78 the optimum moves to k ≈ 0.43.

**Literature.** [C-001].

**Alternatives.** Not applicable to a derivation. Note that this is the stroke up to loss of tension. At a fixed voltage the same neo-Hookean model, linearised about the prestretch, gives disk displacement ∝ k(1−k²), with optimum k = 0.58.

**Standard practice.** The paper does not test it experimentally (one coverage, k ≈ 0.47).

**Strongest reading.** As written: an estimate, for large prestretch, of the coverage that maximizes the loss-of-tension actuation ratio.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eqs. (8)-(9); C-001
- **Summary:** Correct as a large-prestretch estimate; finite-prestretch numerics by the review agree within 7% at λo = 2.5.

### A-05: agreement with Koenigsdorff et al.

**Claim (verbatim).** "This result agrees with the experimentally verified findings of Koenigsdorff et al. (2024)." (Sec. 2)

**Internal evidence.** None beyond the citation.

**Literature.** The cited abstract reports "a resulting maximum of displacement around 50% radial coverage ratio", with silicone actuators [C-002]. A partial reading of the full text indicates electrode-edge displacement at a fixed voltage, prestretch 1.1-1.3 and carbon-grease electrodes. The paper's number is the optimum of the actuation ratio at loss of tension and large prestretch.

**Alternatives.** The numerical closeness may be coincidental: the paper's own material model at fixed voltage gives 0.58 (A-04).

**Standard practice.** A comparison should name the quantity and regime.

**Strongest reading.** Both find an optimum near one half, for different quantities in different regimes.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-002; paper: Eq. (9)
- **Would settle it:** State both quantities and compare at matched conditions.
- **Summary:** The numbers agree, but the source maximizes fixed-voltage displacement in silicone, not the loss-of-tension actuation ratio.

### A-06: accuracy and transition stretches

**Check.** The published abstract of [C-001] reports agreement with finite-element results for stretches above 2.5; its arXiv version gives a transition stretch 1.628 + 1.954κ, which is 2.09 at κ = 0.236. The review's numerics give 7% error in Δ at λo = 2.5.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-001
- **Summary:** Both statements match the cited work.

### A-07: finite-prestretch estimate

**Claim (verbatim).** "The same solution is modified so that it can be used at finite prestretch, with the electrode stretch retained as a measured input." (Abstract)

**Internal evidence.** Eq. (10) follows from Eq. (6) with the two boundary conditions. Although presented as a heuristic ("Retaining that shape"), it is u_r = A/r0 + B r0, the small-strain plane-stress (Lamé) solution. For axisymmetric increments on an equibiaxially prestretched isotropic sheet this form is exact to first order in λe−1, for any prestretch.

**Literature.** No citation needed.

**Alternatives.** Not applicable.

**Standard practice.** The paper gives no comparison with the exact finite solution. The review solved the neo-Hookean boundary-value problem (λo = 80/45, k = 14/30) by shooting: Eq. (10) differs from it by at most 0.24% of the edge displacement at λe = 1.121.

**Strongest reading.** As written; the estimate is accurate over the tested range.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eqs. (10)-(11)
- **Summary:** Eq. (10) is accurate to 0.24% against the exact neo-Hookean solution; it coincides with the linear Lamé form.

## Group A summary

- Verdicts: 5 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01, A-07
- Registry changes made in this phase: none
