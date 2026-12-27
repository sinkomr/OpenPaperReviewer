# Group D: elastic model

### D-01: base-state stresses

**Check.** Recomputed from Eqs. (8)–(9): centre (1 − λ²)Δg/2 isotropic tension, hoop stress −(λ²Δg/2)(1 + ρ⁻²) in the annulus, radial stress zero at the edge. Matches Fig. 3(a).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The stresses follow from the stated equations.

### D-02: buckling thresholds

**Claim (verbatim).** "For λ = ν = 1/2, the first few numerically obtained thresholds [23] are ηc (2) = 9.16 (a saddle), ηc (3) = 19.4, ηc (4) = 33.7." (p.3)

**Internal evidence.** An independent finite-element (Rayleigh–Ritz) calculation run for this review gives 9.159, 19.37 and 33.67, and no positive threshold for m = 0 or 1. Sensitivity (P-9): ηc(2) = 16.2 at λ = 0.4, ν = 0.3; 12.0 at λ = 0.5, ν = 0.3; 7.6 at λ = 0.6, ν = 0.5. m = 2 stays lowest among m = 2, 3, 4 in all cases tried.

**Literature.** A saddle (m = 2) for a disk with excess circumferential growth is established for homogeneous anisotropic growth [C-001], a related but different growth field.

**Alternatives.** None for a calculation.

**Standard practice.** State the sensitivity to λ and ν, on which Γc depends inversely through ηc.

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table S1; C-001
- **Summary:** Reproduced independently.

### D-03: axisymmetric buckling for faster central growth

**Check.** The same calculation with Δg < 0 gives the lowest threshold at m = 0 (|η| = 15.7, against 45.8 for m = 1 and 101 for m = 2).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Confirmed by independent calculation.

### D-04: supercritical pitchfork

**Check.** The w → −w symmetry gives odd powers only, and c3 = 2∫(∇²Φ2)² dS is positive by construction for clamped Airy conditions. The independent calculation gives c3 = 0.630 and c1/2Γ = 0.680, as in the End Matter.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Analysis and coefficients check.

### D-05: amplitude coefficient

**Claim (verbatim).** "Cg = c1 /(2Γc3 ) ≃ 1.08 is calculated from the mode shape and the observation geometry" (p.4)

**Internal evidence.** Recomputed: 1.080. The geometric step q ≃ |A| takes L = 2R and lets the height range of the midsurface be 2R|A|. L includes the cell bodies, whose radius is a sizeable part of R; if the deforming midsurface ends at the outer cell centres (Rm < R), q = (Rm/R)|A| and the stiffness length scales change by a similar factor. Cg also depends on λ (0.80 at λ = 0.4, 1.30 at λ = 0.6).

**Literature.** Not applicable.

**Alternatives.** None for a calculation.

**Standard practice.** State the sensitivity to the disk radius and λ.

**Strongest reading.** As written, within the idealization of a continuum disk reaching the colony outline.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eqs. (14), (S6)
- **Summary:** Coefficient reproduced; its mapping to q relies on an idealized radius.

### D-06: reference state of the strains

**Claim (verbatim).** "In the mechanical analysis, strains are referenced to each colony's first recorded planar state L0 , with no additional initial mismatch." (p.2)

**Internal evidence.** The data analysis uses another reference. Eq. (2) and SM I C define g relative to L*, the smallest size covered by all six face-on records, and Δgc = Δg(Lc) in SM II C is taken from those curves. From Fig. S2, L* = Lc/1.24 ≈ 38 µm. The edge-on records show flat colonies down to ε ≈ −0.53, about half of Lc, well below L*. Any mismatch built up between the flat juvenile and L* is left out of Δgc, and hence of Γc.

**Literature.** Not applicable.

**Alternatives.** If each face-on record began at L*, the two statements would agree; but L* is defined as a common lower limit found by interpolation. Δgc could have been computed from unplotted L0 data (then this statement holds, and A-04 is an unshown reference rather than a wrong value); SM II C and Fig. S2, whose curves start at zero at L*, do not indicate it.

**Standard practice.** One stated reference state, with Δg measured from it (P-8).

**Strongest reading.** Strains are referenced to a common size L* ≈ 38 µm.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eq. (2), SM I C, Fig. S1, Fig. S2
- **Would settle it:** Δg measured from hatching (flat juvenile) for colonies followed to their own onset.
- **Summary:** The analysis references growth to L*, not L0, so Δgc and Γc depend on an arbitrary starting size.

## Group D summary

- Verdicts: 5 Supported, 0 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02, D-05, D-06
- Registry changes made in this phase: none
