# Group A

### A-01: co-sputtering

**Check.** Methods (p. 2) give power-controlled contents, substrate, pressures and thickness; the dataset lists 7 Zr, 9 Ta and 8 W films plus one Cu film.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. 2; C-012
- **Summary:** Standard preparation, described well enough to follow.

### A-02: potentials fitted for each binary

**Claim (verbatim).** "force fields fitted for Cu-Zr [41] (Finnis-Sinclair), Cu-Ta [42] (angular-dependent generalization of embedded atom method) and Cu-W [43] (classical embedded atom method)."

**Internal evidence.** Asserted by citation. The Cu-Zr and Cu-Ta potentials are binary potentials by their titles.

**Literature.** The abstract of [43] is a CoFe/NiFe/Cu multilayer study, not a Cu-W fit [C-006]. The Zhou database builds element pairs by a mixing rule from elemental functions, which gives no separate control of the mixing enthalpy [C-007]. The group's Cu-Zr-W study calls the same potential realistic for W-Cu solid solutions, citing other works [C-008].

**Alternatives.** A mixing-rule cross term can still give a positive Cu-W mixing enthalpy and clustering; the MD results may be qualitatively right.

**Standard practice.** P-15: state that the Cu-W cross interaction is not fitted to Cu-W data and check its mixing enthalpy against DFT.

**Strongest reading.** Cu-Zr and Cu-Ta use binary potentials; Cu-W uses a general multi-element EAM potential.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2; C-006; C-007
- **Would settle it:** The Cu-W mixing enthalpy and solute-solute binding given by this potential, compared with DFT.
- **Summary:** The Cu-W potential is a general mixing-rule EAM set, not one shown to be fitted to Cu-W.

### A-03: stress-free lattice parameter

**Claim (verbatim).** "The figure compares stress-free aexp values measured for the actual grains"

**Internal evidence.** Sec. 2 describes only Cu(111) peak broadening. No geometry, reflections, stress model or uncertainty source for a stress-free value is given; no patterns are shown or deposited. The dataset lists errors of 0.0005 to 0.005 Å.

**Literature.** Ref. [34], by the same group, states that it evaluated the strain-free parameter by glancing-incidence XRD [C-001]; the paper under review does not say what it did.

**Alternatives.** Residual stress, stacking faults or twins (dense in Fig. 1b) can shift apparent lattice parameters by the 0.001 to 0.003 Å that the discussion turns on.

**Standard practice.** P-9, P-12: give the procedure and its uncertainty.

**Strongest reading.** Lattice parameters of some stated precision were obtained; how they were corrected for stress cannot be judged.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 2; C-001
- **Would settle it:** A description of the XRD geometry and stress correction, with the patterns deposited.
- **Summary:** The method that makes the values stress-free is not given.

### A-04: ordering of mixing enthalpies

**Claim (verbatim).** "systems with negative (Cu-Zr), slightly positive (Cu-W) and large positive (Cu-Ta) mixing enthalpy [32,33]"

**Internal evidence.** Stated as input; the same ordering is implied where the text calls Cu-Ta the highest (p. 5).

**Literature.** Sources opened in this run give Ta-Cu +2 kJ/mol and W-Cu +22 kJ/mol [C-009], Ta/Cu +2 [C-013] and Cu-Ta +12 [C-010]; all put Cu-Ta below Cu-W. Ref. [33]'s main text gives no value for either pair [C-004]; ref. [32] was read only as an abstract [C-005].

**Alternatives.** Different models give different magnitudes (Cu-Ta +2 to +12 kJ/mol in the sources read), but none of those read ranks Cu-Ta above Cu-W.

**Standard practice.** Quote the values used and their source.

**Effect.** The conclusions (p. 11) use only the signs of the mixing enthalpies, which are right, so no conclusion changes when the order is corrected.

**Strongest reading.** Cu-Zr is negative; Cu-Ta and Cu-W are positive, with Cu-W the larger.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-009; C-010; C-013
- **Would settle it:** The numerical values taken from [32] or [33].
- **Summary:** Sources opened here give Cu-W a larger positive mixing enthalpy than Cu-Ta, the reverse of the stated order.

## Group A summary

- Verdicts: 1 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-02, A-03, A-04
- Registry changes made in this phase: none
