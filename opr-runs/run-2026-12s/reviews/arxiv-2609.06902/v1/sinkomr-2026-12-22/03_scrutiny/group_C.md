# Group C: Electronic-structure calculations

### C-01: Without SOC, no gap to 3 eV

**Claim (verbatim).** "Matched nonmagnetic calculations show that PBE+U without spin–orbit coupling remains metallic or semimetallic up to Ueff = 3 eV" (Abstract)

**Internal evidence.** Fig. 3e: Δ ≈ −0.21 eV at all five values; Fig. S1 shows bands crossing EF.

**Alternatives.** Orbitally polarized or magnetic solutions could open a gap without SOC; the paper states they were not searched, and the claim is worded for nonmagnetic calculations.

**Standard practice.** Inputs are mostly given; pseudopotential files and Hubbard projectors are not (P-2).

**Strongest reading.** As written, for spin-unpolarized solutions at the experimental structure.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3e; Fig. S1
- **Summary:** Shown for the stated solution class; not recomputed here.

### C-02: SOC+U gap of 55 meV

**Claim (verbatim).** "…PBE+SOC+U exhibits a strong Ueff dependence and opens a direct gap of approximately 55 meV at Γ for Ueff = 2.5 eV." (Abstract)

**Internal evidence.** Fig. 3d shows band edges at Γ about −0.03 and +0.03 eV; Fig. 3e and S3 give Δ ≈ +0.055 eV, stable between 18³ and 20³ meshes. Δ is near zero from 2.0 to 2.3 eV.

**Literature.** DFT+U results depend on the chosen U and projectors [C-009].

**Alternatives.** The value belongs to the chosen U and to oxygen coordinates with large uncertainty (C-07); the claim states U, and the structure used is stated in Methods.

**Standard practice.** U is not determined; a sweep is shown (P-26). Sensitivity to structure is not (P-27).

**Strongest reading.** As written, as a result of this calculation on this structure.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d, e; Fig. S3
- **Summary:** The calculated result is shown consistently; its transfer to the material is judged under E-03.

### C-03: SOC enhances correlation sensitivity

**Claim (verbatim).** "Spin–orbit coupling therefore markedly enhances the correlation sensitivity of the non-cubic Ru t2g manifold." (Abstract)

**Internal evidence.** Two series on one structure differ only in SOC: Δ moves by about 0.34 eV over 0–3 eV with SOC and about 0.01 eV without (Fig. 3e).

**Literature.** Coulomb enhancement of spin-orbit splitting in a 4d oxide is established [C-006], so the direction is expected.

**Alternatives.** The no-SOC branch is restricted to an unpolarized solution in which U has little to act on; a symmetry-broken no-SOC solution could respond more strongly. The paper states this restriction.

**Standard practice.** The SOC-off series is a proper control (P-6).

**Strongest reading.** Within nonmagnetic PBE+U at the refined structure, SOC greatly increases the U dependence.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3e; C-006
- **Summary:** A matched on/off comparison shows it within the stated calculation.

### C-04: Neither alone gives a gap

**Check.** Fig. 3e shows Δ < 0 for SOC at U = 0 and for U ≤ 3 eV without SOC. "Physically motivated range" is not justified by a U calculation but the range is stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Follows from the plotted series.

### C-05: U = 0 metal agrees with ref. [13]

**Check.** Fig. 3a, c show bands crossing EF. Ref. [13] reports a metal for CdRuO3 from LDA+SOC on a relaxed P-1 cell [C-001]; functional and structure differ, and the qualitative agreement holds.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Qualitative agreement with the opened source.

### C-06: k-mesh convergence

**Check.** Figs. S2 and S3 show overlapping bands and gaps for 1.5, 2.0, 2.5 and 3.0 eV. Smearing and cutoff tests are not shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Shown in the supplement.

### C-07: Relaxed structure differs

**Claim (verbatim).** "The relaxed structure differs from the Rietveld structure, particularly in the oxygen coordinates and the resulting RuO6 distortion." (Sec. C.1)

**Internal evidence.** No coordinates, distances, functional settings or bands for the relaxed cell appear in the text or supplement.

**Alternatives.** The difference may be small, or large enough to move the gap onset; nothing shows which.

**Standard practice.** The relaxed coordinates and the gap on them would be reported (P-27).

**Strongest reading.** Cannot be formed; the evidence is not shown.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. C.1
- **Would settle it:** A table of relaxed coordinates and Δ(Ueff) computed on them.
- **Summary:** The comparison is announced and not shown.

### C-08: Cooperative mechanism in the non-cubic manifold

**Claim (verbatim).** "The resulting gap should therefore be understood as a cooperative self-consistent reconstruction of the SOC-entangled, non-cubic t2g manifold, rather than as a rigid Hubbard splitting of three independently identifiable bands." (Sec. D)

**Internal evidence.** Band evolution in Fig. S1 shows a non-rigid change. No orbital or j projections, occupation matrices, or calculation with a less distorted octahedron are shown.

**Alternatives.** The same SOC plus U response could arise with little dependence on the non-cubic field; this is not tested.

**Standard practice.** Projected bands and a distortion control (P-6, P-7).

**Strongest reading.** SOC and U together change the bands non-rigidly and open a gap. The specific role of the non-cubic field is a proposed explanation.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S1; Sec. D
- **Would settle it:** Orbital-projected bands and occupations, plus the same series on an idealized octahedron.
- **Summary:** Non-rigid reconstruction is shown; the roles assigned to the distortion are not tested.

## Group C summary

- Verdicts: 6 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-02, C-07
- Registry changes made in this phase: none
