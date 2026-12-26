# Phase 3: Group B, In-plane resistivity

### B-01: Four-fold resistivity anisotropy

**Claim (verbatim).** "Above we reported the observation of strong Hc2 (ϕ) and weak ρ(ϕ) tetragonal anisotropy of the upper critical field and resistivity in the basal plane of FeSe high-quality crystals at ambient pressure." (Sec. V, p. 9; Fig. 2 (resistivity part))

**Internal evidence.** This claim is judged for its resistivity part. Fig. 2a at 12.5 K reads ρ = 0.306, 0.359, 0.301, 0.385 µΩ·m at 0°, 45°, 90°, 135°. The diagonals average 0.372, the axes 0.304: 22 % higher. The two diagonals, equivalent under four-fold symmetry, differ by 7 %. The ratio 135°/0° is 1.26 at 12.5 K and about 1.21 at 22 K, so it behaves much like a fixed scale factor. Fig. 2b error bars (about ±0.03 µΩ·m, undefined) are as large as the 45°–135° difference and half the axis–diagonal one. Only four directions are measured; the other four points are copies.

**Literature.** Strain-free twinned FeSe should be isotropic in plane, and Bartlett et al. find twin walls themselves carry about 10 % of the resistance at low temperature [C-004], so bridges can differ through their wall content.

**Alternatives.** Bridge width or thickness error from laser cutting; unequal wall content or cracks; inhomogeneity (the 90° bridge has a visibly broader transition). Nothing excludes these.

**Standard practice.** Stated bridge dimensions with uncertainty, several structures, or a second independent method such as Montgomery geometry (P-5, P-11).

**Strongest reading.** In one structure the two diagonal bridges read higher than the two axis bridges.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2a,b; C-004
- **Would settle it:** Measure the same bridge geometry above Ts (tetragonal, isotropic in plane): any 45°/0° ratio that survives at 100 K is geometric.
- **Summary:** Four bridges of one structure differ; an intrinsic four-fold resistivity is not shown. The Hc2 part is judged in C-01.

### B-02: Uniform tensor cannot be four-fold

**Check.** Correct for period-90° symmetry: a rank-2 tensor gives ρ(φ) = A + B cos 2φ along a current direction. (The paper's |j|/E is the square root of such a form and has no period of 90° either.)

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** A rank-2 tensor has period π only.

### B-03: Literature anisotropy of detwinned FeSe

**Check.** Read in the preprint of [13] [C-001]: zero-strain Δρ peaks near 3 µΩ·cm on roughly 60 µΩ·cm and falls toward Tc, about 5 % (values read from the plot, ±30 %).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Tanatar et al. Fig. 2b gives a few per cent at zero strain.

### B-04: Effective-medium isotropy

**Check.** [32] states it generalises the Maxwell-Garnett formulas to two perpendicular orientations of elongated domains with equal volume fractions [C-010].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The cited paper treats that case.

### B-05: Infinite mesh is isotropic

**Check.** R(n,n) = (2/π)·Σ 1/(2k−1) gives 1.1957, 1.2447, 1.2871 for n = 6, 7, 8, and the large-r form gives R(10,0) = 1.2475, matching the text. The mesh has equal resistors, so it does not model anisotropic domains.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Values recompute; the far-field resistance depends only on distance.

### B-06: Finite-size explanation

**Claim (verbatim).** "For our FeSe case this example suggests that the observed tetragonal resistivity anisotropy comes due to the finite sample size and boundary effects rather than from the electronic structure of FeSe alone." (Sec. III.1, p. 4; Sec. V)

**Internal evidence.** The only calculation is an infinite, uniform, isotropic mesh, which shows no modulation at large distance. The measured samples are four separate strips, roughly 0.1 mm wide (Fig. 2c,d). Against domain periods of 0.4–1.3 µm [C-002] that is about a hundred domain periods or more, where an averaged tensor should hold. A strip resistance is ρ along its direction; it is not a corner-to-corner resistance of a square grid.

**Literature.** [43] was not accessible beyond its abstract [C-011], which concerns effective resistance in finite VLSI-type grids.

**Alternatives.** Geometric-factor error and unequal wall content (B-01) explain unequal strips without any boundary effect.

**Standard practice.** A calculation for the actual geometry and domain size, with a predicted magnitude (P-12). The paper says the quantitative study remains to be done; the conclusions nevertheless present finite size as the explanation.

**Strongest reading.** A uniform tensor cannot produce the pattern, so if the pattern is real something non-uniform is needed.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 2c,d; Fig. 4; C-002
- **Would settle it:** Compute the four-strip resistances with the real dimensions and domain size, or repeat with strips of several widths.
- **Summary:** No model of the measured strips; strips are about a hundred or more domain periods wide.

### B-07: Random-walk argument

**Claim (verbatim).** "for a finite rectangular sample the number of random walks between the nodes on the opposite sides of the square is larger than between the opposite diagonal nodes. This enhances the resistivity between diagonal nodes as compared to side nodes, in agreement with our experiment." (Sec. III.1, p. 4)

**Internal evidence.** Asserted. Diagonal node pairs of a square are also farther apart than side pairs, which alone raises their resistance, and resistance is not resistivity.

**Literature.** [43] not read beyond its abstract [C-011].

**Alternatives.** Distance between nodes.

**Standard practice.** A worked example at matched length (P-11).

**Strongest reading.** Finite grids have position-dependent effective resistance.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III.1
- **Would settle it:** Show the grid calculation at equal node separation.
- **Summary:** No walk count or grid result is given, and the geometry differs from the strips.

## Group B summary

- Verdicts: 4 Supported, 1 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-03
- Registry changes made in this phase: none
