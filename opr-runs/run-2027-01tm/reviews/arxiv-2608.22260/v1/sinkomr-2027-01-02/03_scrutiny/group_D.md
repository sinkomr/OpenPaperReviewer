# Scrutiny, group D: Stress transport and wall conduction

### D-01: Resistivity rises under stress below TN only

**Claim (verbatim).** "the resistivity below TN increases by approximately 7 % for σ//[111] and 14 % for σ//[11̄0] compared to that at ambient pressure, despite no discernible change above TN ." (Sec. II D; Fig. 5(a))

**Internal evidence.** Read at 2.2 K (+/- 0.2 mOhm cm): 34.7, 37.1 and 39.8 mOhm cm, giving 6.9 % and 14.7 %. Above TN the three curves coincide, which argues against a geometry or contact change. A rigid shift of the zero-stress curve by the 0.3 K TN shift would give only about 0.4 of the 2.4 mOhm cm change.

**Alternatives.** Do not affect the observation. One crystal, one stress value, no repeat loading, and the order of the three runs is not stated.

**Strongest reading.** As written, for this crystal.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5(a)
- **Summary:** The differences read from Fig. 5(a) match, with unchanged resistivity above TN as an internal control.

### D-02: Bulk origin excluded by ordering of TN

**Claim (verbatim).** "However, such a scenario may lead to a larger increase of the resistivity under σ//[111] than that under σ//[11̄0] because of the higher TN ; this is inconsistent with the observed result in Fig. 5(a)." (Sec. II D)

**Internal evidence.** The two TN differ by about 0.06 K. There is no reason given for the bulk gap or mobility to scale with TN across two stress directions of different symmetry, one of them parallel to the current.

**Literature.** Aligning structural domains can change resistivity through the bulk anisotropy alone, by large factors in other systems [C-004].

**Alternatives.** Direction-dependent piezoresistance in the ordered phase; anisotropic bulk resistivity of q and m domains.

**Strongest reading.** The two stress directions give different changes.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5(a); C-004
- **Would settle it:** Resistivity of the ordered state versus stress magnitude and current direction.
- **Summary:** Stress direction, not TN, can set a bulk resistivity change.

### D-03: Bulk origin excluded by persistence after release

**Claim (verbatim).** "Furthermore, the resistivity below TN keeps unchanged after releasing stress as shown in the inset of Fig. 5(a), inconsistent with the bulk origin scenario." (Sec. II D; Fig. 5(a) inset)

**Internal evidence.** In the inset the released curve keeps not only the higher resistivity but also most of the TN shift: its jump is near 3.26 K, against 3.08 K before loading and 3.38 K under load (read +/- 0.04 K). The paper assigns this to the 25 kPa residual stress, about 1/1200 of the applied stress, retaining about 60 % of the shift. Whatever keeps TN raised is a change of the bulk thermodynamic state, so the premise that the bulk has returned to its initial state fails.

**Alternatives.** Irreversible residual strain, plastic deformation, microcracks or a mounting constraint that persists; each changes bulk transport. Domain memory in a first-order system is also possible, but the sample was presumably warmed through TN to record the curve (not stated).

**Standard practice.** Unload fully, remove from the cell, remeasure at zero stress (P-7).

**Strongest reading.** The sample state after loading differs from before.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5(a) inset
- **Would settle it:** Remove the crystal from the cell after release and repeat rho(T): TN and rho should both return, or both stay.
- **Summary:** TN also stays raised after release, so the bulk has not demonstrably returned to its initial state.

### D-04: Conducting states at magnetic interfaces

**Claim (verbatim).** "we have demonstrated the presence of anomalous metallic states at magnetic interfaces in the antiferromagnetic topological insulator candidate DyPtBi" (Conclusion; title; Sec. II D)

**Internal evidence.** The evidence is that rho below TN is higher after or during stress that changes domain populations. No wall is imaged or locally probed, wall density is not measured, and the stress also changes the lattice of the bulk.

**Authors' third argument (field).** Sec. II D states that zero-field resistivity is larger after a magnetic field has been applied, and assumes the bulk is then unchanged. The data are only in the supplement. DyPtBi has field-induced changes of magnetic structure and lattice distortion (preprint) [C-001], so an unchanged bulk after field cycling is not given.

**Literature.** In Nd2Ir2O7, conducting walls were shown by transport, optics and direct microwave imaging [C-006][C-007][C-008]. Walls can raise or lower resistivity; SrRuO3 shows an increase [C-010]. Metallic surface bands exist in DyPtBi [C-003].

**Alternatives.** (1) Bulk piezoresistance or gap change in the ordered phase. (2) Anisotropic bulk resistivity averaged differently once domain populations change; under the paper's own trigonal model a single anisotropy tensor would move the [111] and [1-10] cases in opposite directions, so this alone does not explain both, but q-dependent and lower-symmetry terms are unconstrained. (3) Irreversible damage or residual strain (D-03). (4) Surface conduction changing with domains or strain. None is excluded by measurement.

**Standard practice.** Local imaging, or a transport observable that scales with an independently measured wall density (P-1).

**Strongest reading.** rho below TN depends on uniaxial stress and on loading history. Conducting walls are a hypothesis consistent in sign with this.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(a), Fig. 4(a), Sec. II D; C-001; C-006
- **Would settle it:** Spatially resolved conductance (microwave impedance microscopy or conductive probe) on a multidomain crystal below TN.
- **Summary:** A stress-dependent resistivity with untested bulk, surface and damage explanations does not show wall conduction.

### D-05: Magnetic-field control of the resistivity

**Claim (verbatim).** "This scenario consistently explains the magnetic field dependence of resistivity as well (see Supplemental Material Note)." (Sec. II D; Abstract ('controllable by uniaxial stress and magnetic field'))

**Internal evidence.** No field-dependent resistivity data are shown in the paper. Sec. II D only states that the zero-field resistivity is larger after a field has been applied, and argues that the bulk is unchanged.

**Literature.** Zhang et al. find field-induced transitions between antiferromagnetic structure types in DyPtBi with large resistivity changes (preprint; field along [1-10]) [C-001]. Cycling through these first-order transitions could leave history effects without wall conduction.

**Alternatives.** As above, and remanent canted or type-I regions.

**Strongest reading.** Cannot be set.

- **Headline:** yes
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. II D
- **Would settle it:** The supplementary data, with field direction, maximum field and thermal history.
- **Summary:** The field evidence is only in a supplement that was not available.

### D-06: Wall-type-dependent channels

**Claim (verbatim).** "This fact suggests that different conduction channels may be realized depending on the type of DWs, unlike those in magnetic TIs which only host chiral edge currents." (Sec. II D)

**Internal evidence.** The result being explained runs against the model: the [1-10] state, said to keep more domain types, is more resistive. Walls of each type are neither counted nor probed.

**Alternatives.** The stress-direction dependence of the bulk (D-02).

**Strongest reading.** The two stress directions differ; no information on wall type.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-04
- **Basis:** paper: Sec. II D, Table I
- **Would settle it:** Wall-resolved conductance for identified wall planes.
- **Summary:** An added assumption to absorb a result opposite to the model's expectation.

### D-07: Lower limit on wall conductivity

**Claim (verbatim).** "Under this assumption, we estimate σDW = 3.6 Ω−1 cm−1 for the ambient-pressure state" (Sec. II D)

**Internal evidence.** 1/34.7 - 1/39.8 mOhm cm = 28.8 - 25.1 = 3.7 S/cm, agreeing with 3.6. This is the sample-averaged conductance difference between two states. It is a lower limit on a wall contribution only if the whole difference is wall conduction; if any part is bulk, it is not a limit of either kind.

**Alternatives.** As D-04.

**Strongest reading.** Conductivity differs by 3.7 S/cm between the two states.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-04
- **Basis:** paper: Fig. 5(a), Sec. II D
- **Would settle it:** The same as D-04.
- **Summary:** Arithmetic is right; its reading as a wall conductivity limit assumes the conclusion.

### D-08: Comparison with Nd2Ir2O7

**Claim (verbatim).** "The estimated conductivity of domain walls is much larger than that of Nd2 Ir2 O7" (Conclusion; Sec. II D)

**Internal evidence.** Both numbers are sample-averaged contributions, which scale with wall density; neither density is given, so the ratio says nothing about the walls themselves.

**Literature.** The 0.77 S/cm value was not found in the abstract of [54] [C-007] or in the preprint of [55] [C-008]; it was not verified. The sheet resistance of about 1 kOhm per square for Nd2Ir2O7 walls is confirmed [C-006].

**Strongest reading.** Two sample-averaged numbers differ by a factor of about 5.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-07
- **Basis:** paper: Sec. II D; C-006
- **Would settle it:** Wall sheet conductance from measured wall density in DyPtBi.
- **Summary:** Sample-averaged values without wall densities cannot compare wall conductivities.

### D-09: Conduction not from local destruction of order

**Claim (verbatim).** "Therefore, it is difficult to attribute the enhanced conductivity solely to the destruction of the ordered state while preserving the underlying electronic structure." (Sec. III A)

**Internal evidence.** 3.6/0.01 = 360 S/cm, and 360/166 = 2.2, as stated. The conclusion needs both the wall origin of the 3.6 S/cm and a volume fraction of at most about 2 % (3.6/166). No wall width or domain size is measured.

**Literature.** The 1 % figure for NiO is cited to a review; the preprint of it shows a 160 nm wall in NiO but I found no 1 % volume fraction [C-009]; the published version could not be opened.

**Alternatives.** Surface or bulk contributions.

**Strongest reading.** If 3.6 S/cm came from walls occupying under 2 %, they would conduct better than the paramagnetic bulk.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-04
- **Basis:** paper: Sec. III A
- **Would settle it:** Measured wall density and width in DyPtBi.
- **Summary:** Rests on an unproven wall origin and an unmeasured volume fraction.

## Group D summary

- Verdicts: 1 Supported, 1 Partially Supported, 6 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-02, D-03, D-04, D-07
- Registry changes made in this phase: none
