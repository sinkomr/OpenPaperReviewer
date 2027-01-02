# Phase 3: Group A: Model and calculation foundations

### A-01: TB flat band without SOC

**Check.** Fig. 1c shows a doubly degenerate flat band at +2 and two dispersive bands from -6 to +2 mirrored about -2. A nearest-neighbour s-orbital pyrochlore model reproduces this (reviewer's numerical check).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Standard pyrochlore result.

### A-02: SPs at K and U in the TB model

**Claim (verbatim).** "further SPs are identified at K1, U1, K2 and U2" (p. 4, Fig. 1c)

**Internal evidence.** Fig. 1c,d mark K and U with open circles, which the caption does not define; one arrow labelled 'Saddle points' points to a U circle. SM §2, cited for the 3D band structures, is not available.

**Literature.** Ref. [62], the source of Fig. 1c,d, states that 'non-TRIM points K and U exhibit noncritical singularities, with a nonvanishing gradient along a single direction' [C-001]. The same source calls band 4 at K an "in-plane saddle" noncritical singularity [C-001]. A saddle point in the usual three-dimensional sense needs a vanishing gradient.

**Alternatives.** The authors may mean saddle points in a wider sense: p. 7 calls the U-point one "a noncritical SP", and p. 3 defines a saddle point by concave and convex dispersion along different directions.

**Standard practice.** P-24. Reviewer's calculation (nearest-neighbour s-orbital model without SOC, H_mn = 2t cos(k·d_mn), a = 1): |grad E| of the two dispersive bands is 0 at L and 0.50|t|a at both U and K. The little group at U and K (mm2) leaves one velocity component free by symmetry, with or without SOC. The two curvatures normal to the gradient have opposite signs (bands 1 and 2), so these are saddles within a plane.

**Strongest reading.** At U and K the bands are saddle-like in two directions and disperse linearly in the third: noncritical (in-plane saddle) singularities, not three-dimensional saddle points.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c,d; C-001
- **Would settle it:** A gradient plot at U and K for all three momentum components.
- **Summary:** U and K are saddle-like in a plane but have a nonzero gradient: noncritical singularities, not 3D saddle points.

### A-03: SOC gives quasi-flat segments

**Check.** Fig. 1d shows the former flat band dispersing, with nearly level segments between U and K. Hopping parameters are not given here; ref. [62] gives the model [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Visible in Fig. 1d.

### A-04: 'Nearly divergent' DOS

**Claim (verbatim).** "DOS remains nearly divergent at energies near the locally-formed flat bands and newly-emerged SPs around 2 and 4 eV" (p. 4, Fig. 1d)

**Internal evidence.** Fig. 1d (DOS column) shows finite peaks of differing height. No scaling, broadening or mesh convergence is given. 'Around 2 and 4 eV' is hard to match to the Fig. 1c,d energy axis, which runs from +2 to -6 eV.

**Literature.** In three dimensions ordinary saddle points give finite cusps in the DOS, not divergences [C-001].

**Alternatives.** A peak of finite height from a narrow band segment; histogram or broadening choice in the DOS.

**Standard practice.** P-13: a divergence claim needs an asymptotic analysis or a convergence study.

**Strongest reading.** The model DOS has sizeable finite peaks at energies of the flatter segments.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d; C-001
- **Would settle it:** DOS on successively finer k meshes with stated broadening.
- **Summary:** No evidence of near-divergence; 3D peaks shown are finite.

### A-05: Dirac points at X, quadratic contacts at Γ

**Check.** Fig. 1e shows fourfold contacts at X and Γ. Young et al. identify X of space group 227 as a symmetry-enforced Dirac point [C-002]; Oh et al. report the X Dirac points and a Γ quadratic crossing in RbBi2 by ARPES [C-003].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Established symmetry result, consistent with Fig. 1e.

### A-06: No ideal flat band; DOS hump and spikes

**Check.** Fig. 1e has no band flat over the whole path; Fig. 1f shows a small hump 0.1-0.2 eV below E_F and several sharp peaks at higher binding energy.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Direct reading of the calculation.

## Group A summary

- Verdicts: 4 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-03
- Registry changes made in this phase: none
