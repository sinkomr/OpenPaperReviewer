# Phase 3: Group D, Robustness and energies beyond the common gap

### D-01: Thickness, asymmetry

**Check.** Fig. 5a: curves for Lz = 11, 15, 20 coincide on the plateau.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Shown.

### D-02: Thickness, conductivities

**Check.** Flat in Fig. 5b,c at one energy (0.2) and one Γϕ (0.8). In-plane size is not varied.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Shown for the stated point.

### D-03: Probe density

**Check.** Fig. 5d curves meet near 1 by Γϕ ≈ 1 (axis 0-12, so deviations of a few tenths would be hard to see).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Shown at the plotted resolution.

### D-04: σxx in the robustness tests

**Claim (verbatim).** "while σxx remains finite" (App. B (and App. D))

**Internal evidence.** The sentence follows the probe-density result (Fig. 5d), the detuning test (Fig. 7a,b) and the disorder test (Fig. 7c,d). All of those panels show σxy only; no σxx is plotted or quoted for them.

**Literature.** None.

**Alternatives.** Finite σxx is very likely for a conducting bottom surface (Fig. 4c shows it for the clean device).

**Standard practice.** The quantity would be shown (P-6).

**Strongest reading.** σxx is finite in the clean device of Fig. 4c; for the perturbed cases it is asserted.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 5d, 7
- **Would settle it:** Plot σxx for the probe-density, detuning and disorder runs.
- **Summary:** No σxx data for any of these tests.

### D-05: Surface-potential detuning

**Check.** Fig. 7a,b: all curves converge near 1 at Γϕ = 1 for δV up to ±0.10.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Shown.

### D-06: Bottom-surface disorder

**Check.** Fig. 7c,d: means over 10 realizations with standard deviations; all near 1 at Γϕ = 1.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Shown with spread.

### D-07: Intrinsic response with side-facet states

**Claim (verbatim).** "Despite the appearance of side-facet states, the corresponding slab retains an intrinsic Hall response close to e2/h throughout the side-metal/top-gap window" (App. C, Fig. 6b)

**Internal evidence.** Fig. 6b,c are computed, per the caption, on a z-open, in-plane-periodic slab. That geometry has no side facets, so no side-facet state can appear in it. The side states are those of the ribbon in panels a, d, e. The same point applies to Sec. III ("the layer-resolved Hall response retains its unit total" in the side-metal window).

**Literature.** None needed.

**Alternatives.** The unit value in Fig. 6b reflects only the top gap and the time-reversal-symmetric bottom surface.

**Standard practice.** A test of side-facet states needs a geometry that has them (P-9).

**Strongest reading.** The periodic slab has σ = e²/h throughout the top gap. That side states do not spoil the response has other support: ΔT = 1 up to |E| ≈ 0.45 in the finite device (C-01, recomputed at E = 0.3) and the symmetry argument of Eq. (C1).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 6 caption, App. C, Sec. III
- **Would settle it:** Compute the local Hall response or current on a ribbon at E = 0.3, or cite Fig. 3b for this point.
- **Summary:** The slab behind Fig. 6b,c has no side facets; the conclusion rests on transport instead.

### D-08: Partially occupied side bands

**Check.** For an independent time-reversal-symmetric facet the occupied Berry curvature integrates to zero. The paper states that the top boundary breaks the symmetry in the full ribbon.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Correct with the stated restriction.

### D-09: Value in the bulk bands

**Claim (verbatim).** "Upon entering the bulk bands, the total becomes energy dependent and noninteger, reaching approximately 0.76 e2/h at EF = 0.60." (App. C, Fig. 6c)

**Internal evidence.** Recomputed from Eq. (7) at EF = 0.6: 0.795 (60 layers, 31×31 grid), 0.796 (60 layers, 62×62), and 0.804, 0.798, 0.794 (40 layers, 31, 62 and 93 point grids), so the value is converged near 0.795, about 4% above the paper's. The value is noninteger in every case. The paper states no grid for this figure.

**Literature.** None.

**Alternatives.** Grid and thickness do not explain the difference. The surface potentials explain much of it: with ∓1.0151, which aligns the nodes, a 40-layer, 31-point run gives 0.779 instead of 0.804.

**Standard practice.** Grid convergence would be shown (P-5).

**Strongest reading.** The total is noninteger, about 0.76-0.80 e²/h, depending on potentials the paper gives only as ≃ ∓1.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6c
- **Summary:** Noninteger total reproduces; the value is within 5%, closer with node-aligning potentials.

### D-10: Perturbations of the bottom QBT

**Check.** A conditional, qualitative argument; the conditions (conducting bottom facet, small extra Hall term, intact top gap) are stated in the next sentence. Not simulated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Hedged and conditions stated.

## Group D summary

- Verdicts: 8 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
