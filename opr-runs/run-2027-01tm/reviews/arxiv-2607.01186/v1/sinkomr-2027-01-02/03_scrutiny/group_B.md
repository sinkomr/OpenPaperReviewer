# Phase 3: Group B, Band-structure calculations

### B-01: Two calculated Fermi surfaces

**Check.** Fig. 2a and 2c differ in the surface features, as expected for the two faces of a polar layered crystal.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a,c
- **Summary:** The two calculated surface spectra differ visibly.

### B-02: Eight Weyl points in the calculation

**Claim (verbatim).** "The calculations predict eight Weyl points in TaRhTe4 , the locations of which are contained in Table 1." (Results, p. 5)

**Internal evidence.** Table 1 lists two quartets.

**Literature.** Zhang et al. report three quartets at +125.2, -43.0 and -63.7 meV for bulk TaRhTe4 [C-004]. The lattice constants and functional differ (A-05).

**Alternatives.** Weyl-point number and energy are sensitive to lattice constants, functional, mesh and Wannier model.

**Standard practice.** A comparison with published calculations would be expected (P-15). Chern numbers are quoted in the Fig. 2 caption, not shown.

**Strongest reading.** The authors' calculation gives eight Weyl points.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table 1; C-004
- **Summary:** This is what the stated calculation gives; published calculations give a different set, which the paper does not discuss.

### B-03: Points above E_F unresolvable

**Check.** 13 meV is about 30 kT at 5 K, so equilibrium ARPES cannot see these points.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table 1, Fig. 3c
- **Summary:** States 13 meV above E_F are unoccupied at 5 K (kT about 0.4 meV).

### B-04: Flat bands absent from DFT

**Claim (verbatim).** "the observed flat bands were not predicted by density functional theory calculations." (Abstract)

**Internal evidence.** Fig. 3 g-i show termination-A calculations at ky = 0, 0.087 and 0.2 1/Å. The flat bands are shown at ky of about -0.105, -0.155 and -0.255 1/Å (Fig. 4a-d; by symmetry +0.105 etc.) and -0.15 to -0.21 (Fig. 5d). No calculated cut is at those momenta. The paper's best reply is that the calculated Fermi-surface map (Fig. 2c) covers these momenta and lacks the extra feature (p. 5). That map is at one energy, E_F, so it cannot show whether the calculation has a flat state shifted in energy from there.

**Literature.** In the sister compound NbIrTe4, a later preprint finds a surface flat band about 8 meV below E_F that its slab DFT reproduces and that changes with surface stacking [C-006]. So a DFT result can depend on the structural model.

**Alternatives.** A surface band present in DFT but displaced in energy, a different surface stacking, or different lattice constants would each remove the disagreement; none is tested.

**Standard practice.** Theory and data are normally compared at matched momenta (P-15).

**Strongest reading.** None of the calculated cuts shown contains a flat band just below E_F.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3, 4, p. 7, p. 9; C-006
- **Would settle it:** Calculated slab spectra at ky = -0.105, -0.155 and -0.255 1/Å on the same energy scale as Fig. 4b-d, for the lattice constants in use and those of Shipunov et al.
- **Summary:** The calculated E-k cuts are at ky = 0, 0.087 and 0.2 1/Å, not at the ky of the flat-band cuts, and one setup was used.

## Group B summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02
- Registry changes made in this phase: none
