# Group B: Strain and rotation of the written domain

### B-01: Domain εzz and εxx

**Claim (verbatim).** "relative to the matrix, the domain is tensile strained out-of-plane by zz ~2 x 10-5 as well as in-plane along x by xx ~1 x 10-5" (p. 9)

**Internal evidence.** Fig. 2(b): εzz rises from about +0.3 to +2.2×10⁻⁵ (±0.1 reading). εxx in the domain is 0.4–1.1, against about −0.3 on the left and up to +2 on the right of the right wall, so "~1 relative to the matrix" depends on which side. The εzz contrast also appears in the independent 4D maps (Fig. 4a, before irradiation, about 3×10⁻⁵ by the paper's qualitative 2D estimate), which supports its sign.

**Literature.** Strain of order 10⁻⁵ near walls in congruent LiNbO3 is reported [C-003].

**Alternatives.** Beam-induced strain: Fig. 4(c) shows the scanned region gained about +2×10⁻⁵ (matrix) and +1.5×10⁻⁵ (domain), comparable to the signal. 

**Standard practice.** Uncertainties and dose control (P-2, P-12).

**Strongest reading.** The domain has tensile εzz of order 2×10⁻⁵ relative to matrix (sign robust). εxx sign and size are weaker.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2, Fig. 4
- **Would settle it:** Low-dose repeat of the domain contrast with error bars.
- **Summary:** εzz contrast is seen twice; values lack uncertainty and come from an irradiated crystal.

### B-02: Domain εyy compression

**Claim (verbatim).** "while it is compressed along y by yy ~-2 x 10-5" (p. 9)

**Internal evidence.** Fig. 2(b) shows εyy ≈ −1.2 to −1.7×10⁻⁵ in the domain against about 0 to +0.5 in the matrix.

**Literature.** Textbook elasticity; no outside source needed (derivation in B-03).

**Alternatives.** Artefact in b* or a*: εyy is mainly a* from (3 0 12) − (0 0 12), taken at different times, depths and incidence; dose and correction terms (A-04) could produce it. Real incoherence (dislocations at the walls) would allow a step but none is reported. A beam-modified finite patch breaks y-invariance and could give a gradual domain–matrix difference, but not a jump at a coherent wall, where εyy must be continuous however long the patch is. The plotted change happens within a few hundred nm of each wall.

**Standard practice.** Check admissibility (P-13).

**Strongest reading.** The reconstruction returns this value; it is not shown to be lattice strain.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1(d), Fig. 2; p. 9
- **Would settle it:** A (3 0 12) repeat plus a compatibility check on the reconstructed field.
- **Summary:** A step in εyy across a long coherent stripe is mechanically inadmissible.

### B-03: εyy unconstrained along y

**Claim (verbatim).** "as the compressive strain yy is not constrained by the matrix along y, since the domain spans hundreds of µm in that direction" (p. 9)

**Internal evidence.** Derivation. For a long stripe, displacement derivatives do not vary with y (∂/∂y = 0). The compatibility conditions then give ∂²εyy/∂x² = ∂²εyy/∂z² = ∂²εyy/∂x∂z = 0, so εyy = A + Bx + Cz. Equivalently, continuity of displacement across a coherent wall with normal x requires εyy to be the same on both sides. A step between domain and matrix is therefore excluded however long the stripe is; its great length is why εyy equals the matrix value. This holds for any piezoelectric eigenstrain.

**Literature.** Textbook elasticity.

**Alternatives.** Misfit dislocations or cracks would relax the constraint; none is claimed.

**Standard practice.** P-13.

**Strongest reading.** None: εyy should be continuous across the wall. Depth averaging keeps that. Near a free surface εzz may vary with x, but εyy of a long stripe may not step.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 3, p. 9, Fig. 1(d)
- **Would settle it:** A finite-element solution of the stripe geometry (the paper says one exists for εzz).
- **Summary:** A long stripe is the most constrained direction, not a free one.

### B-04: εxz sign change

**Check.** Blue profile: about +0.3 at the left, −0.9 to −1.0 inside the domain near the right wall, −0.4 at the far right (±0.1). The sign change holds; the profile is not a simple 0.5 to −0.5 change.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2(b)
- **Would settle it:** Quote the plotted values with uncertainties.
- **Summary:** Values read are about +0.3 to −0.4, with −0.9 in between.

### B-05: εyz bound

**Check.** The green profile reaches about +0.35 near x = 6 µm and −0.35 near x = 7 µm (±0.05). It remains small.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(b)
- **Would settle it:** Correct the bound.
- **Summary:** Plotted εyz reaches about ±0.35×10⁻⁵.

### B-06: εxy value

**Check.** Red profile goes from about −0.3 just inside the left wall to −1.4 near the right wall (±0.1); the map shows the same gradient. −1 is a rough mean.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2
- **Would settle it:** State the range.
- **Summary:** It ramps across the domain rather than being uniform.

### B-07: εxy explanation

**Claim (verbatim).** "which is likely the result of the combination of uniaxial tension and compression along x and y, respectively, with the mechanical constraint along x" (p. 9)

**Internal evidence.** Tension along x and compression along y, the axes of the component, produce no εxy in those axes except through elastic anisotropy, which the paper does not estimate. It also builds on the εyy of B-02.

**Alternatives.** Reconstruction error; wall inclination.

**Strongest reading.** A shear is reported; its cause is open.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 9
- **Would settle it:** Elastic model with the full stiffness tensor.
- **Summary:** Normal stresses along x and y do not by themselves give xy shear.

### B-08: Bulging domain and rotation

**Claim (verbatim).** "Inspection of the map and of the line profile of zx in Fig. 3(a) and (b), respectively, i.e. the rigid lattice rotation around the y axis, corroborates this picture" (p. 11)

**Internal evidence.** ωzx falls from about +1.1 to −1.3×10⁻³ deg over 9 µm. The slope is about −0.3×10⁻³ deg/µm in the left matrix (1.1 to 0.6 over 1.7 µm), −0.34 in the domain (0.6 to −0.55 over 3.4 µm) and −0.4 in the right matrix (−0.65 to −1.3 over 1.7 µm), about ±20 %. Both walls show an upward offset, not the opposite tilts of a bulge. A domain bulging from a matrix would curve differently, and for stripes with 10 µm period oppositely, inside and outside.

**Literature.** Basal-plane curvature across walls is reported [C-004]; surface displacement [C-003].

**Alternatives.** A uniform bend of the crystal or an angular ramp of the piezo stage or diffractometer during the raster (total 4×10⁻⁵ rad) gives exactly a uniform slope; neither is excluded.

**Standard practice.** Map a region without domains, or subtract and state the background (P-3, P-5).

**Strongest reading.** A lattice rotation ramp exists in the maps; the local dips at walls sit on it. The bulge may exist (εzz contrast) but ωzx does not show it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3(b)
- **Would settle it:** ωzx over an unpoled area, or over several periods.
- **Summary:** ωzx ramps at the same rate in matrix and domain, so it is not specific to the domain.

### B-09: ωxy and ωyz values

**Check.** Fig. 3 gives ωxy ≈ −0.8 and ωyz ≈ +0.4 in units of 10⁻³ deg, i.e. −1.4×10⁻⁵ rad and +0.7×10⁻⁵ rad. As written (10⁻⁵, rad or deg) both are wrong. ωxy is also not constant (+0.25, −0.6 to −0.9, −0.2). The abstract's "few 10-5" radians is unaffected.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3(b)
- **Would settle it:** Correct units.
- **Summary:** Numbers are Fig. 3's degrees × 10⁻³ written as unlabelled 10⁻⁵.

## Group B summary

- Verdicts: 0 Supported, 3 Partially Supported, 3 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02, D-01
- Registry changes made in this phase: none
