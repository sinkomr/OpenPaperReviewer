# Scrutiny, group E: calculations

### E-01: easy-plane ground state

**Claim (verbatim).** "The calculations show that the total energy is minimized when the magnetic moments lie within the xy plane, in agreement with experiment" (Sec. III, p. 13)

**Internal evidence.** No table of total energies. Experiment does show easy-plane behaviour (B-07).

**Literature.** None.

**Alternatives.** —

**Standard practice.** Energies against angle.

**Strongest reading.** Experiment shows an easy plane.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III p. 13
- **Would settle it:** E(θ) table with U and k-mesh.
- **Summary:** No energies are given, and p. 16 states a canted ground state.

### E-02: symmetry constraint

**Check.** Derivation: the Hall vector (σyz, σzx, σxy) transforms as magnetization; for this orthorhombic ferromagnetic group with M//y only σzx survives. The SM is not needed for this.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** With M along y the Hall pseudovector must lie along y, so σxy = 0.

### E-03: canting angle from anisotropy

**Claim (verbatim).** "by an angle of 25°, a value consistent with the canting angle inferred from the experimental magnetic anisotropy ratio" (Sec. III, p. 14)

**Internal evidence.** No section defines the ratio or derives an angle. Fig. 6a B//c rises quickly to about 0.4-0.5 µB at low field, which the paper does not analyse.

**Literature.** None.

**Alternatives.** 25° may be a working assumption: p. 14 also says a "comparative analysis" with calculations at 0°, 15° and 35° (SM, not available) suggests it, without saying what is compared. If the comparison is with the measured AHC, agreement with experiment is not an independent test.

**Standard practice.** State the derivation and test other angles (SM mentions 0°, 15°, 35°, not available).

**Strongest reading.** 25° is an assumed value.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. III p. 14, Fig. 6a
- **Would settle it:** Show the inference, or neutron refinement of the moment direction.
- **Summary:** No anisotropy ratio, inference or angle is shown anywhere in the paper.

### E-04: canted ground state

**Claim (verbatim).** "first-principles calculations, which reveal that the magnetic ground state of Fe2Ge prefers a ferromagnetic state with a slight canting toward the c-axis" (Sec. III, p. 16)

**Internal evidence.** p. 13: 'total energy is minimized when the magnetic moments lie within the xy plane'. p. 16 and p. 17: ground state slightly canted. Both are attributed to first-principles calculations. Fig. 5a's 25° tilt is imposed, not relaxed.

**Literature.** None.

**Alternatives.** The SM might contain a relaxation with canting; the main text does not say so.

**Standard practice.** One stated ground state with energies.

**Strongest reading.** The calculations as shown do not establish any canting.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. III p. 13 vs p. 16
- **Would settle it:** Total energy against canting angle.
- **Summary:** p. 13 says the calculated energy is minimized with moments in the xy plane; no calculation showing canting is presented.

### E-05: calculated against measured AHC

**Claim (verbatim).** "integrating the Berry curvature over the occupied states yields an in-plane AHC of 228 Ω-1·cm-1, a magnitude close to the intrinsic AHC extracted from the experiment" (Sec. III, p. 14)

**Internal evidence.** 228/523 = 0.44. It is near 201.5, but that is the B//ab, I//c value, a different tensor component. The calculation also has moments 65° from c, while the measured state is saturated along c. Fig. 5d shows σxy changing by several hundred Ω⁻¹cm⁻¹ within 0.1-0.2 eV of E_F, and U = 1 eV is a single unvaried choice.

**Literature.** None.

**Alternatives.** A shifted Fermi level or different U could raise the value; not tested.

**Defence.** "In-plane AHC" might mean the B//ab, I//c configuration, where 228 is near 201.52. But the paper computes σxy (Ωz), the component for current in the plane and B//c; with the B//ab reading the numbers agree for a different tensor component.

**Standard practice.** M//c, convergence, U and E_F dependence (P-11).

**Strongest reading.** The calculation gives the same order of magnitude.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d, Fig. 5d, Sec. III p. 14
- **Would settle it:** σxy computed for M//c.
- **Summary:** 228 is 44% of the 523 extracted for the in-plane Hall component (B//c).

### E-06: Weyl ferromagnet

**Claim (verbatim).** "We obtained ℤ4 = 3, indicating that Fe2Ge is a Weyl semimetal, with Weyl points located at generic momentum points" (Sec. II, p. 6; title)

**Internal evidence.** One pair of points with coordinates is listed, without energies. The state used is neither the stated zero-field ground state (in-plane, p. 13) nor the saturated c-axis state. Fig. 5b is metallic with many bands crossing E_F.

**Literature.** Weyl points are generic in ferromagnetic band structures; their relevance depends on distance from E_F (reviewer's judgement, unverified).

**Alternatives.** Different moment direction or U moves or removes them.

**Standard practice.** Energies of the points, dependence on angle and U; photoemission for an experimental claim.

**Strongest reading.** For the assumed state, the calculated band structure has Weyl points.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. II p. 5-6, Sec. III p. 13-14
- **Would settle it:** Energies of the Weyl points for M in plane and along c.
- **Summary:** A calculation for an assumed 25° canting and U = 1 eV finds Weyl points; their energies are not given and no experiment probes them.

## Group E summary

- Verdicts: 1 Supported, 1 Partially Supported, 1 Unsupported, 2 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: E-05
- Registry changes made in this phase: none
