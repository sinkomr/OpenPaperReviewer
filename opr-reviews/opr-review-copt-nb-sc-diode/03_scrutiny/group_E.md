# Group E: Symmetry analysis and phenomenological model

Re-read: pp. 11–15, Fig. 4 (rendered), equations on p. 12 and p. 14 (rendered at 130–150 dpi).

### E-01: Magnetic point group 3m′

**Check.** For a C3v structure with magnetization along the threefold axis, vertical mirrors reverse the axial Mz, mirror × time reversal preserves it, and C3 preserves it; the resulting group {E, 2C3, 3m′} is the standard magnetic point group 3m′. Note 6 (SI) is missing but the result follows directly.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### E-02: ΔIc ∝ Mz cos 3θ

**Claim (verbatim).** "As a result, the leading symmetry-allowed form of the field-free critical-current asymmetry is ∆Ic(θ, Mz) ∝ Mz cos 3θ." (p. 14)

**Internal evidence.** Recomputed: (i) C3 gives ΔIc(θ + 120°) = ΔIc(θ); (ii) by definition, reversing the current axis gives ΔIc(θ + 180°) = −ΔIc(θ); together ΔIc(θ + 60°) = −ΔIc(θ), so only odd multiples of 3θ survive. (iii) For current along a mirror trace (the <11-2>-type directions at 30°, 90°, 150° with x ∥ [1-10]), Tm maps +I to −I with Mz unchanged, forcing ΔIc = 0 there; cos 3θ vanishes at 30°, 90°, 150° and sin 3θ does not, so cos 3θ is the correct lowest harmonic. (iv) Time-reversal oddness gives the factor Mz. The statement is correct; "∝ Mz" is the leading (linear) form, not a requirement of linearity.

**Literature.** Same symmetry analysis as for the 3m torque in CoPt [C-002].

**Alternatives.** n/a.

**Standard practice.** n/a.

**Strongest reading.** As written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 14, Fig. 1b; C-002

### E-03: Orientation-dependent GL boundary condition gives inequivalent Bean–Livingston barriers

**Claim (verbatim).** "Rather, the crystallographic-orientation-dependent boundary condition at the CoPt/Nb interface reshapes ψ(r) in the finite-thickness Nb film, thereby leading to inequivalent Bean–Livingston barriers for vortex entry and motion." (p. 11)

**Internal evidence.** Asserted. No boundary-condition parameter, calculation, simulation or estimate of the barrier difference is given, and no measurement isolates the interface (e.g. interface characterization, spacer layers or thickness dependence of Nb). The step from a C3v-symmetric bottom interface to a difference between the two lateral edges of the strip is not derived: a uniform interfacial extrapolation length is the same under both edges; what distinguishes the edges is the orientation of the edge facets relative to the lattice, which is an edge property. Fig. 4a labels "crystal-field environments" without defining them. Intermixing at a CoPt/Nb interface deposited at room temperature is not characterized (P-29).

**Literature.** The paper cites GL boundary-condition papers [40]–[42] for the general point that boundary conditions shape ψ(r); their records were checked but they were not opened in this review, and the paper does not say which result in them would give a crystal-orientation dependence. No outside source is relied on for this verdict.

**Alternatives.** Orientation-dependent edge morphology from milling an epitaxial film; anisotropic stray fields from CoPt domain structure at the edges; anisotropic Nb growth on oriented CoPt.

**Standard practice.** P-9: an alternative mechanism should be tested, not only argued.

**Strongest reading.** A hypothesis compatible with the symmetry of the data; not established.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 11, p. 14, Fig. 4a
- **Would settle it:** a calculation of the edge-barrier difference from a specified interface boundary condition, or an experiment varying the interface (spacer, Nb thickness) while keeping the edges.

### E-04: Edge-barrier equations give Δjc = δjc

**Claim (verbatim).** "Specifically, for the upper edge, j+ext + αBz = jC + δjC; whereas for the lower edge, j−ext + αBz = jC. Thus, ∆jC = j+ext − j−ext = δjC." (p. 12)

**Internal evidence.** The text states that the Meissner current has opposite directions at the two edges and that the local current is jext ± αBz, but both equations carry +αBz. The result Δjc = δjc is independent of Bz and contains no magnetization, so as written it neither explains the field dependence of Fig. 2h (ΔIc changes sign with field) nor the sign reversal with M (F-02); the M dependence is added verbally on p. 13.

**Literature.** Hou et al.'s model, which the paper cites for this superposition, gives ΔIc = 2SaBz for aBz < δjc/2 (zero at Bz = 0) and ΔIc = Sδjc only for aBz ≥ δjc/2, with the sign reversed for reversed field [C-003]. The paper's equations correspond to that large-field branch with the condition and the sign dependence on Bz left out. With Bz supplied by the CoPt edge stray field, the corrected model would give sign(ΔIc) = sign(δjc) × sign(Mz), which is the behaviour the paper reports.

**Alternatives.** n/a.

**Standard practice.** State the regime and the field (stray-field) magnitude required.

**Strongest reading.** In the regime where the effective (stray) field exceeds δjc/2a, an edge-barrier difference δjc gives ΔIc = Sδjc with a sign set by the field direction; this is consistent with the data, but the printed equations omit the field-sign dependence and the regime condition.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 12, Fig. 4b, Fig. 2h; C-003
- **Would settle it:** the model rewritten with the field-sign dependence and an estimate of the edge stray field relative to δjc/2a.

## Group E summary

- Verdicts: 2 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-02, E-03 (D-04)
- Registry changes made in this phase: none
