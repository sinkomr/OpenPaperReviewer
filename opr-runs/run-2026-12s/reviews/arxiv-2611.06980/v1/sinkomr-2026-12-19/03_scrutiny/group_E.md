# Group E: Three-dimensional character and significance

### E-01: A three-dimensional, geometrically consistent extension

**Claim (verbatim).** "A geometrically consistent, three-dimensional anisotropic extension of the VPM was presented, consisting of an ellipsoidal pinning region and an angle-dependent anhysteretic function." (Conclusion; Abstract; Introduction)

**Internal evidence.** The formulation is dimension-independent: κ is 3 × 3 (Eq. 6), the norms are in R³, and Eq. (13) holds in any dimension (I re-derived it without a dimension assumption). The anhysteresis depends on the angle between h and one easy axis through |hᵀe| (Eq. 16), which is the uniaxial case. All demonstrations are two-dimensional or one-directional: Fig. 2 shows components hx, hy only; Figs. 3–5 use jx, jy only; the measurements and the model loops of Figs. 6–9 are fixed-direction (proportional) excitations at seven inclinations in one plane, for which h_rev, j and h are parallel and the ellipsoid reduces to the scalar κ_d(φ) of C-09. The non-proportional and rotating excitations that make the pinning shape and the update rule matter, and any use of the third axis (κz is set equal to κy), are neither measured nor computed for the NdFeB case.

**Literature.** For "geometrically consistent" see B-02, B-04 and B-05; the cited source [C-001] regards the radial rule as an alternative assumption in the vector case.

**Alternatives.** The extension may well work in 3D; nothing shown tests it. The rotationally symmetric case κy = κz also does not exercise the third axis.

**Standard practice.** A vector hysteresis model is normally tested with rotating or otherwise non-proportional fields (as in [C-001], Figs. 2–3) before a claim of vector or 3D capability (AH-2, AH-3).

**Strongest reading.** A formulation that is 3D by construction and uniaxial is presented; it is demonstrated only for fixed-direction excitation in one plane, and its "geometric consistency" is relative to requirement (ii) (B-02).

**Phase 7 re-rating (defence pass).** First rated Partially Supported / Major. The authors' reply: the claim is that an extension "was presented", not that it was demonstrated in three dimensions; κ is a 3 × 3 matrix (Eq. 6, with κz in Table II), Eq. (13) and its Appendix A derivation hold in any dimension (re-derived here without a dimension assumption), Eq. (16) uses |hᵀe| and so is a 3D uniaxial anhysteresis, and the Conclusion's very next sentence says "The model is by design three-dimensional", i.e. a statement about the formulation, while the experimental statement is separate ("Compared with measurements on an NdFeB magnet at inclination angles from 0° to 90°, the model reproduces the measured loops up to 30°", p. 5). The three parts of the claim are B-01, C-01 and B-02, all established as written (B-02 after the re-rating), and "three-dimensional" holds for the formulation. The review's strongest reading, above, is the claim as written. That no non-proportional or three-component case was computed or measured, and that κz = κy, is a limit on what the paper shows about 3D behaviour (and bears on E-02), not a reason to narrow the sentence: Minor remark in the synthesis, with no severity because the claim is Supported.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Eqs. (6), (13), (16); Conclusion, p. 5; Figs. 2–9
- **Would settle it:** (the caveat) A simulated and measured rotating or two-component excitation of the same magnet, or at least a 3D simulation with κx ≠ κy ≠ κz, compared with the variational update.
- **Summary:** The formulation is 3D by construction, as claimed; it is shown only for fixed-direction excitation in one plane.

### E-02: Usable in finite element formulations

**Claim (verbatim).** "The model is by design three-dimensional, and since the isotropic VPM is already used in finite element formulations, this extension should also be usable in that context." (Conclusion, p. 5)

**Check.** No finite element implementation or test is shown. The statement is hedged ("should"). [10] was read at abstract level only (a quasi-Newton scheme for a 3D energy-based model in a reduced scalar potential formulation, with attention to the Jacobian at reversal points); what its formulation requires of the local update is not known to me. (13) is an explicit radial rule that [C-001] describes as an alternative assumption in the vector case, so whether it keeps whatever properties the FE formulation of [10] uses is not known. An explicit local update is simple to embed in principle.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Conclusion, p. 5; C-001; C-005
- **Would settle it:** Running (13) inside an FE solution with a published benchmark and showing the solver converges.
- **Summary:** A hedged expectation with no FE test.

## Group E summary

- Verdicts: 1 Supported, 0 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate (after the Phase 7 re-rating of E-01)
- Claims that other groups depend on: none
- Registry changes made in this phase: none
