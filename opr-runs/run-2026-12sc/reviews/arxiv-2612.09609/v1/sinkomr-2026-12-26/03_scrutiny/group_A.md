# Phase 3: Group A, samples and design

### A-01: Routine stack, consistent with the authors' earlier process description.

**Check.** The stack and layer thicknesses match the process described in Ref. 31 [C-001]. The quoted current density (150 A/cm²) and a 20 µA junction give a diameter of 4.1 µm, which agrees with about 3.9 µm read from Fig. 1.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Routine stack, consistent with the authors' earlier process description.

### A-02: Follows from Eq. (1) by differentiation.

**Check.** Differentiating Eq. (1) gives f′(x) = (1 + σ cos φ)/(1 + α cos φ), so f′(0) = (1 + σ)/(1 + α), which vanishes at σ = −1; with σ = (L − La)/LJ this gives La = L + LJ.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Follows from Eq. (1) by differentiation.

### A-03: Recomputed: minimum rms 3.08e-3 at α = 0.3769.

**Check.** Recomputed by this review from Eqs. (1) and (3) with σ = −1 and γ free: the minimum is α = 0.3769, rms 3.08·10⁻³. Ref. 34 itself was read only as an abstract [C-002].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Recomputed: minimum rms 3.08e-3 at α = 0.3769.

### A-04: No inductance or coupling ratio is reported, so the test of Ma/MJ ≈ 0.6 is not shown.

**Claim (verbatim).** "This possibility was tested experimentally in the present work (Ma/MJ ≈ 0.6)." (p. 3)

**Internal evidence.** The paper gives no value of Ma, MJ, La or L for either sample, designed or measured. The near-target σ of the samples is consistent with the design but does not test Eq. (6) separately.

**Literature.** Ref. 34 abstract [C-002] describes a generalized model; it does not report this ratio.

**Alternatives.** σ near −1 could also result from compensation between an arm imbalance and a screen-mediated linear term (see B-02).

**Standard practice.** A test would report the designed and extracted inductances (P-21).

**Strongest reading.** A sample designed with unequal coupling shows a near-sigmoidal TF.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3
- **Would settle it:** Measured or extracted Ma, MJ, La and L for the sample.
- **Summary:** No inductance or coupling ratio is reported, so the test of Ma/MJ ≈ 0.6 is not shown.

### A-05: Arm inductances are simulated to within about 8 %; screen couplings are a separate matter.

**Claim (verbatim).** "Previous tests31,35 showed that the simulations were accurate to within 8% for the fabrication process" (p. 3)

**Internal evidence.** No test is reproduced here.

**Literature.** Ref. 35 (abstract) [C-008] reports wxLL agreement better than 8 %. Ref. 31 [C-001] reports 3D-MLSI agreement within 6 % for self- and most mutual inductances, with isolated points near 10 %.

**Alternatives.** None relevant to a citation claim.

**Standard practice.** The statement is used here for arm inductances. It does not extend to the screen-mediated Msq (P-24), which Ref. 31 reproduces only to an order of magnitude; that is judged under C-09.

**Strongest reading.** As written, for the arm inductances used in the design.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-001; C-008
- **Summary:** Both cited tests support the figure for arm inductances.

### A-06: The 10 % is an inductance tolerance, not shown to be the tolerance on σ and α.

**Claim (verbatim).** "Thus, the expected accuracy in realizing the target values (4) and (2) is approximately 10%." (p. 3)

**Internal evidence.** Adding 8 % and 5 % in quadrature gives 9.4 %. But σ = (L − La)/LJ is a difference of inductances. With L = LJ and La = 2 LJ (an illustrative choice; the paper gives no values) and independent 8 % errors on L and La, δσ = 0.08·√(1 + 4) = 0.18, before the Ic term.

**Literature.** Nothing beyond the above.

**Alternatives.** Errors of L and La may be correlated (same layer and process), which would reduce δσ; the paper does not say.

**Standard practice.** Propagation from the inductances to σ and α (P-22).

**Strongest reading.** Inductances are expected to be realised to about 10 %.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3
- **Would settle it:** Sensitivities of σ and α to each designed inductance.
- **Summary:** The 10 % is an inductance tolerance, not shown to be the tolerance on σ and α.

## Group A summary

- Verdicts: 4 Supported, 0 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02, A-03, A-05
- Registry changes made in this phase: none
