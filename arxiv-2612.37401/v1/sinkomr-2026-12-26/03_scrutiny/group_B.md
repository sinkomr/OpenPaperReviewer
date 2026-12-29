# Group B: theory and prior work

### B-01: sign and symmetry of the elastic correction

**Check.** Bertin et al. give a normal-force term in the square of the normal velocity that is adhesive at first order in compliance, plus an acceleration term [C-001]; the paper's statement is for constant velocity.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-001
- **Summary:** The source's equation has the stated sign and velocity symmetry.

### B-02: equation (3.2)

**Check.** The coefficients 41.912 and 18.499 are those of the source for an incompressible half-space [C-001]. The reviewer re-solved the linearised Reynolds-elasticity problem numerically and obtained 41.9119 and 18.4989.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-001
- **Summary:** Both coefficients reproduce independently.

### B-03: F_EHA/|F0| = 2.2235 kappa_n

**Check.** Dividing eq. (3.6) by 6πηR²|U|/d gives 1305π²/(4096√2) = 2.2235; the numerical perturbation gives 2.22349.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Algebra and numerics agree.

### B-04: kappa_n as deformation over gap

**Check.** Load 6πηR²U/d divided by stiffness of order E·sqrt(Rd) gives |w| of order ηUR^(3/2)/(G d^(3/2)), so |w|/d is of order kappa_n. The prefactor at the centre is not 1, which matters when reading "kappa_n << 1": linear theory already exceeds the full solution by 19 % at kappa_n = 0.03 and 58 % at 0.1.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The scaling is dimensionally and physically correct.

### B-05: what Kaveh et al. observed

**Check.** The abstract states reduced repulsion on approach and increased attraction on retraction for silica on PDMS [C-003]. It also states comparison with finite-element simulations and an analytical model, which the paper does not mention.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-003
- **Summary:** The abstract states what the paper reports.

### B-06: what Wang et al. showed

**Check.** The abstract states that for a given fluid film thickness deformation leads to stronger hydrodynamic forces than for rigid surfaces [C-004]. The compliant surface there is a film approaching a rigid disc.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-004
- **Summary:** The source states it.

### B-07: range of validity "less clear"

**Claim (verbatim).** "However, the extent to which this prediction remains valid as the separation decreases is less clear." (§1, p. 2)

**Internal evidence.** Asserted.

**Literature.** The full elastohydrodynamic problem for a half-space is older than the perturbation theory [C-010], and it has been solved numerically and compared with sphere-plane-equivalent force and film measurements [C-004]. Kaveh et al. compared drainage forces on PDMS with finite-element simulations [C-003].

**Alternatives.** The statement may refer only to the perturbative formula against experiment.

**Standard practice.** Compare data beyond weak deformation with the full solution (P-22).

**Strongest reading.** A direct quantitative test of eq. (3.6) across many moduli and speeds appears useful; what happens beyond it is not an open theoretical question in the sense of lacking a model.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-004; C-010
- **Would settle it:** A sentence naming the existing full solutions and a comparison with them.
- **Summary:** Full nonlinear models already give the behaviour at small separations.

## Group B summary

- Verdicts: 6 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02, B-03
- Registry changes made in this phase: none
