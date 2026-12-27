# Phase 3: Group F, Theory and interpretation

### F-01: DFT ground state is ferrimagnetic

**Claim (verbatim).** "Spin configuration 1 is the magnetic ground state that resembles the A-type antiferromagnetic order, but it is not exactly A-type antiferromagnetic." (pp. 14-15, Supplementary Table 8)

**Internal evidence.** The cell is V4Cr4Fe3Co3Ni4S28: metal fractions 0.22, 0.22, 0.17, 0.17, 0.22 and S:metal 1.56. Fig. 2h gives 0.13, 0.13, 0.16, 0.22, 0.36 and 1.20. One random arrangement and four starting spin states were relaxed.

**Literature.** The U values and their references are judged in F-04.

**Alternatives.** Other cation arrangements, more spin states or the measured composition may give another ground state.

**Standard practice.** Several random or special quasi-random cells and an energy spread; composition matched to experiment. (P-11, P-13)

**Strongest reading.** In this one cell, the lowest found state has a net moment of 3.0 µB.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 14; paper: Fig. 2h
- **Would settle it:** Calculations at the measured stoichiometry over several configurations.
- **Summary:** It is the lowest of four states in one random cell whose composition and stoichiometry differ from the samples.

### F-02: Energy barriers exclude a glassy state

**Claim (verbatim).** "The DFT calculations also show that the competing magnetic configurations differ by ~0.28 eV, more than an order of magnitude larger than kBT at room temperature." (p. 15)

**Internal evidence.** 0.283 eV / (kB × 300 K = 0.0259 eV) = 10.9, as written. But the energy is extensive, so the ratio depends on the size of the cell chosen: 0.283 eV / 18 metal atoms = 15.7 meV = 0.61 kBT. Neither figure is a flipping barrier or an ordering temperature. It compares configurations 1 and 3 only; on p. 15 configurations 2 and 4 are 'about' equal to each other. High barriers, which the next sentence invokes, favour freezing rather than exclude it.

**Literature.** Not needed; this is arithmetic.

**Alternatives.** Flipping single moments or small clusters costs far less than switching the whole cell (not computed).

**Standard practice.** Exchange constants per bond and Monte Carlo ordering and freezing behaviour.

**Strongest reading.** The four relaxed states of one cell differ in energy.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 15
- **Would settle it:** Exchange parameters and spin Monte Carlo.
- **Summary:** 0.28 eV is a total for an 18-metal cell, about 16 meV per metal; its ratio to kBT depends on cell size and says nothing about glassiness.

### F-03: Together the data indicate ferrimagnetism, not glass

**Claim (verbatim).** "Together, the DFT energetics, NV microscopy, and MPMS hysteresis consistently indicate a robust high-temperature ferrimagnetic state, not a glassy or metastable magnetic phase." (p. 16)

**Internal evidence.** Hysteresis and stray field are shared by ferro- and ferrimagnets. The DFT input is a zero-temperature single cell (F-01) and the glass argument fails (F-02).

**Literature.** No measurement such as Curie-Weiss analysis, neutron diffraction or XMCD is reported.

**Alternatives.** Ferromagnetic inclusions; uncompensated antiferromagnet; cluster glass.

**Standard practice.** Susceptibility above ordering, or element-specific or neutron measurements. (P-6, P-9)

**Strongest reading.** A ferrimagnetic state is a plausible hypothesis.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-06, F-01, F-02, E-07
- **Basis:** paper: pp. 15-16; paper: Fig. 4
- **Would settle it:** XMCD showing antiparallel element moments.
- **Summary:** None of the three lines discriminates ferrimagnetism from a ferromagnetic minority phase or a blocked glass.

### F-04: DFT+U parameters and their references

**Claim (verbatim).** "we adopted the DFT+U method using Dudarev’s rotationally invariant approach with an effective Hubbard parameter of 2.0 eV for V and 3.0 eV for other metal elements58-60." (p. 20)

**Internal evidence.** No source or test is given for the U values.

**Literature.** Ref. 58 introduces an LSDA+U treatment of NiO [C-013]. Ref. 59 concerns electron-photon and electron-phonon interactions in black phosphorus and contains no mention of Hubbard U [C-010]; ref. 60 concerns angular Raman response of black phosphorus [C-011].

**Alternatives.** A reference-manager slip.

**Standard practice.** Cite or test the chosen U values.

**Strongest reading.** The Dudarev scheme was used with the stated U values.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-010; C-011; C-013
- **Would settle it:** Correct references and a U sensitivity test.
- **Summary:** Ref. 58 defines the method; refs. 59 and 60 are black phosphorus Raman studies.

## Group F summary

- Verdicts: 0 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-01
- Registry changes made in this phase: none
