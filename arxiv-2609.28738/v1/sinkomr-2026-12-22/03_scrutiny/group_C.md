# Group C: Extended-kagome design

### C-01: Kagome plaquette states are incomplete

**Check.** Follows from the shared sites and the known band touching.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a
- **Summary:** Established flat-band result.

### C-02: C6 eigenvalue places the centre at 1a

**Check.** An alternating state on the six hexagon sites changes sign under a 60° rotation, so eigenvalue -1 about the hexagon centre, which carries no site.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3b
- **Summary:** Direct from symmetry.

### C-03: On-site potential opens the gap

**Check.** Reproduced with Eq. 2 (Methods Topic 4): gap 0.088 energy units at εI = 0.26, about 0.007 at εI = 0, flat band at 1.946. 'Small' is loose: εI is 0.74 t.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. 2, Fig. 3d
- **Summary:** Recomputed from the stated parameters.

### C-04: Engineered isolated flat band

**Claim (verbatim).** "Here we engineer an acoustic metamaterial hosting an isolated flat band, in which the Wannier orbitals become energy eigenstates." (Abstract)

**Internal evidence.** Fig. 3c-e: a flat band at 5.780 kHz above the dispersive bands in COMSOL and tight binding, with eigenstate on the inner hexagon. Recomputed tight binding gives the same structure.

**Literature.** Ref. 24 simulates extended kagome lattices with an isolated flat band [C-005].

**Alternatives.** None for the eigenvalue spectrum. The separate question of isolation in the measured, lossy response is D-01 and D-03.

**Standard practice.** Simulation plus measured band map (P-13, P-24).

**Strongest reading.** The designed lossless lattice has an isolated flat band with compact eigenstates.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3; C-005
- **Summary:** The design has the stated band; its isolation in the damped measurement is treated separately.

### C-05: Simulated frequency and gap

**Check.** Measured from Fig. 3e the top dispersive point is near 5.713 kHz against the flat band at 5.780 kHz, 67-72 Hz allowing 3 Hz per point and the tick placement.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3e
- **Summary:** Figure agrees with the quoted values within reading error.

### C-06: Same cavities in both lattices

**Check.** No cavity length or radius is given for either lattice. The SSH chain works at 3.3-3.8 kHz with 36 mm spacing and the kagome lattice at 3.9-5.8 kHz with 18 mm spacing; coordination shifts could account for part of the difference, and it cannot be checked (P-2).

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Methods; Figs. 2b, 4a
- **Would settle it:** Cavity and channel dimensions, or design files.
- **Summary:** Dimensions are not reported.

## Group C summary

- Verdicts: 5 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-03, D-09
- Registry changes made in this phase: none
