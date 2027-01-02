# Group F: Symmetry, mechanism, conclusions

### F-01: only shear allowed

**Claim (verbatim).** "where only a shear strain gradient ∂εzx /∂x is allowed to produce a linear change in the out of plane magnetic susceptibility χzz. Normal strain gradient is symmetry forbidden for a linear response in χzz" (p. 6, Eq. 4)

**Internal evidence.** chi_zz is invariant under rotation about z; d/dx is an in-plane vector, so it can form an invariant only with another in-plane vector, (eps_zx, eps_zy), not with the scalar eps_zz. The supplement's tabulation gives the same single element, gamma_3x5.

**Literature.** [C-014] S5; general flexomagnetic symmetry analysis [C-007].

**Alternatives.** None: this is symmetry for the ideal 6mm paramagnet.

**Standard practice.** Adequate.

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. 4; C-014
- **Summary:** Follows from 6mm symmetry.

### F-02: rank-5 more permissive

**Check.** A time-even rank-5 tensor of this type vanishes in every centrosymmetric group, and the published S5 says inversion absence is necessary. The comparison set ('larger than which?') is not named, so rank alone does not give the statement.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-014: S5
- **Would settle it:** Name the tensor compared and count the allowing groups.
- **Summary:** No baseline is named, and odd rank requires broken inversion.

### F-03: symmetry breaking cause

**Claim (verbatim).** "This implies a symmetry breaking may be the cause for the strong apparent dependence on normal strain gradient ∂εzz /∂x." (p. 7)

**Internal evidence.** The inference takes shear as negligible (C-07) and the transition as established (D-02). Neither holds on the evidence shown, and which symmetry breaks is not said.

**Literature.** None.

**Alternatives.** The allowed shear-gradient term; a cause unrelated to gradients.

**Standard practice.** A named order parameter with a testable consequence.

**Strongest reading.** A hypothesis, hedged with 'may'.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** C-07, D-02
- **Basis:** paper: pp. 6-7
- **Would settle it:** A determination of the magnetic structure at an edge.
- **Summary:** Hedged hypothesis resting on two unestablished premises.

### F-04: exchange unaltered by strain

**Claim (verbatim).** "we find that the uniform out-of-plane strain does not change the antiferromagnetic ground state configuration, indicating that homogeneous lattice expansion alone is insufficient to alter the exchange interactions here" (p. 4)

**Internal evidence.** Unchanged ground state is supported (B-05). It does not follow that exchange is unaltered: TN varies between about 7.5 and 8.5 K and the published DFT energy difference falls from 10.5 to about 0.1 meV between 0 and 10 % strain.

**Literature.** [C-014].

**Alternatives.** None.

**Standard practice.** Exchange constants would be needed.

**Strongest reading.** Uniform strain up to 4.3 % does not change the ordered state.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-014: Figs. S3, S4
- **Would settle it:** Computed exchange constants against strain.
- **Summary:** Ground state is kept, but exchange energies do change.

### F-05: 4f-5d mechanism

**Claim (verbatim).** "These gradient-induced distortions modify the local 4f −5d hybridization and conduction-electron polarization, thus reshaping indirect exchange interactions and stabilizing the ferromagnetic order at temperatures far above TN ." (pp. 4-5)

**Internal evidence.** No calculation or spectroscopy addresses hybridisation or exchange in a gradient. The gradient is also small: even 10^6 m^-1 changes strain by about 0.04 % across one 0.44 nm cell. The paper later says a microscopic description is beyond its scope (p. 7), but states this mechanism as fact here.

**Literature.** None.

**Alternatives.** Extrinsic phase (D-02).

**Standard practice.** Supercell or model calculation, or element-specific spectroscopy (P-7).

**Strongest reading.** A conjecture.

**Severity note.** p. 7 says a microscopic description is beyond the paper's scope, and the Summary does not rely on this mechanism, so the conclusions stand without it once it is marked as a conjecture.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** D-02
- **Basis:** paper: pp. 4-5, p. 7
- **Would settle it:** XMCD at Gd edges on patterned and control films, and an exchange calculation.
- **Summary:** Mechanism is asserted with no supporting measurement or calculation.

### F-06: induced phase transition

**Claim (verbatim).** "we uncover a strain-gradient–induced magnetic phase transition that drives the native low-temperature antiferromagnet to a ferromagnetic-like state with a transition temperature extending to room temperature" (Summary, p. 7)

**Internal evidence.** Restates D-02 as a phase transition. The data show a small excess moment (D-01) on top of a response that still has the 7 K cusp; no thermodynamic or order-parameter evidence of a transition of the film or of a defined region is given, and the cause is not isolated.

**Literature.** As for D-02.

**Alternatives.** As for D-02.

**Standard practice.** As for D-02.

**Strongest reading.** One patterned film has a weak ferromagnetic-like component up to about 320 K.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** D-02
- **Basis:** paper: Fig. 4a-c, Methods A
- **Would settle it:** The controls and scaling tests of D-02.
- **Summary:** Depends on an attribution that the controls do not establish.

### F-07: deterministic route

**Claim (verbatim).** "establishes patterned helium implantation as a robust and deterministic route to engineer flexomagnetic responses in thin films of quantum materials" (p. 7)

**Internal evidence.** Patterning of strain is shown (C-01). 'Flexomagnetic' rests on D-02 and E-09; 'robust and deterministic' would need repeat films and a controlled dependence on a design parameter, and there is one of each film type.

**Literature.** None.

**Alternatives.** As for D-02.

**Standard practice.** Replication and a dose/period series (P-10).

**Strongest reading.** Patterned He implantation is a way to write strain stripes.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** D-02, E-09
- **Basis:** paper: Figs. 3-5
- **Would settle it:** A series of patterns in which the magnetic signal follows the design as predicted.
- **Summary:** Neither the flexomagnetic origin nor determinism is shown.

## Group F summary

- Verdicts: 1 Supported, 1 Partially Supported, 5 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-01
- Registry changes made in this phase: none
