# Phase 3: Group E, Van Hove points and Lifshitz transition

### E-01: 3D saddle point

**Claim (verbatim).** "The second, more prominent saddle point lies on the kz = π/c plane at E − EF ≃ −0.50 eV with |k∥| = 0.50 Å−1 [Fig. 4(h)]" (Sec. 3, Fig. 4h)

**Assessment.** Fig. 4h shows opposite in-plane curvature with zero slope, which supports an in-plane saddle in the calculation. Along kz two branches cross at δk = 0 with finite slope and have minima near ±0.045 Å-1, about 15 meV lower: the gradient at the point is not zero for either branch labelled by energy. Read as two smooth bands crossing, their stationary points are at ±0.045 Å-1, not at the circle. So the 'genuine 3D saddle-point singularity' is not shown at the circle. The smooth branches' minima lie only about 15 meV lower, so critical points may exist close by (in-plane gradients there are not plotted). What stands: an in-plane saddle near -0.50 eV.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4h
- **Would settle it:** Report the gradient of each band at the point and the true critical points near it.
- **Summary:** In-plane curvatures are opposite, but along kz the bands cross with finite slope, so the plotted point is not a smooth 3D critical point.

### E-02: Screw protection of the saddle

**Claim (verbatim).** "where the {C6z|τ} screw symmetry enforces a fourfold degeneracy" (Sec. 3; Fig. 4h caption)

**Assessment.** The point is described as along Γ-K at kz = π/c, that is on A-H. The screw-enforced fourfold degeneracy with spin-orbit coupling is limited to A-L [C-002] and the numerical check of D-04 gives twofold on A-H. The crossing drawn there is therefore not symmetry-enforced fourfold as stated. The kz cut in Fig. 4h does show two doublets meeting, which would be expected on A-L (parallel to Γ–M) or as an accidental crossing on A-H. The direction Γ–K is taken from the abstract and conclusion; if the point is on A-L the statement would hold, and the paper should say which.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-002; paper: Fig. 4h
- **Would settle it:** Give the fractional coordinates of the point and its irreps.
- **Summary:** A point at |k|=0.50 along Γ-K at kz = π/c lies on A-H, where only twofold degeneracy is enforced.

### E-03: DOS peak

**Check.** Fig. 4i shows a modest local maximum near -0.50 eV (about 5.5 against 3.7 states/eV at EF). Coincidence does not show the saddle causes it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4i
- **Summary:** A local DOS maximum is plotted near -0.50 eV.

### E-04: Saddle explains ARPES

**Claim (verbatim).** "This directly confirms that the vanishing group velocity (∇k∥E ≈ 0) and band turnaround resolved in ARPES second derivatives [Fig. 3(b)] originate from this symmetry-protected 3D Van Hove saddle point." (Sec. 3)

**Assessment.** Fig. 3b was recorded at 130 eV, while the paper assigns π/c to 160 eV. A calculated DOS peak cannot confirm the origin of an ARPES feature, and that feature is itself not established (C-03).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b, Fig. 4h,i
- **Would settle it:** ARPES through the calculated (kx, ky, kz) point with extracted dispersions.
- **Summary:** The cut was taken at 130 eV, not at kz = π/c, and the turnaround is not resolved.

### E-05: Lifshitz transition

**Claim (verbatim).** "A Van Hove saddle point approximately 0.5 eV below the Fermi level along Γ–K is associated with a neck-disrupting Lifshitz transition and enhanced density of states." (Abstract; Conclusion)

**Assessment.** A saddle in E(k∥) changes the connectivity of constant-energy contours at its energy, so the calculated in-plane saddle (Fig. 4h) and DOS maximum (Fig. 4i) imply a contour reconnection near -0.50 eV in the kz = π/c plane. The paper computes contours only at EF (Fig. 4c,d), and the measured maps show no traceable pinch-off (C-06), so neither the neck disruption nor its link to the data is shown. Established: a calculated saddle near -0.5 eV, which implies a change of contour topology, with a DOS maximum at that energy (E-01, E-03).

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a, Fig. 4h,i
- **Would settle it:** Calculated contours just above and below -0.50 eV at kz = π/c, and measured ones at the matching photon energy.
- **Summary:** The calculated saddle implies a contour reconnection near -0.5 eV; no neck disruption is shown in calculated or measured contours.

### E-06: Saddle near K

**Claim (verbatim).** "The first resides near the K point, situated 47 meV below the chemical potential." (Sec. 3)

**Assessment.** No dispersion, coordinates or curvatures for this point are shown.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Sec. 3
- **Would settle it:** Plot it as in Fig. 4h.
- **Summary:** No figure or coordinates show this point.

### E-07: No instability

**Claim (verbatim).** "explaining why the shallow state at −47 meV does not trigger structural or electronic instabilities" (Sec. 3)

**Assessment.** Stable phonons and metallic R(T) are observed, but no analysis links them to the absence of a logarithmic DOS divergence at this point.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 3, Fig. 4i
- **Would settle it:** Compute the susceptibility, or remove the causal statement.
- **Summary:** No susceptibility or instability analysis is made.

## Group E summary

- Verdicts: 1 Supported, 2 Partially Supported, 2 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: E-01
- Registry changes made in this phase: none
