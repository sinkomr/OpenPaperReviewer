# Phase 3: Group C, Crystals and characterization

### C-01: Boule photograph and a Laue pattern support a centimetre-scale crystal

**Check.** A boule about 2 cm long and a sharp Laue pattern are shown. 'High purity' is qualified by the composition and resistivity (C-04, C-05).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Ext. Data Fig. 2a,b
- **Summary:** Boule photograph and a Laue pattern support a centimetre-scale crystal.

### C-02: Powder pattern shows no extra peaks; lattice constant agrees with literature

**Check.** a = 5.8226 Å agrees with 5.819 Å in Barth et al. [C-003]. The degree of L21 order is not quantified.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Ext. Data Fig. 2c; C-003
- **Summary:** Powder pattern shows no extra peaks; lattice constant agrees with literature.

### C-03: M(T) at 0.5 T gives a broadened transition; low-field literature values are 371-380 K

**Claim (verbatim).** "revealing a robust ferromagnetic phase transition with a Curie temperature of TC ≈ 400 K" (Ext. Data Fig. 2 caption)

**Internal evidence.** A 0.5 T field smears the transition, and no criterion for TC is given.

**Literature.** Barth et al. report 380 K at 10 mT [C-003]; Roy et al. report 371 K [C-004].

**Strongest reading.** TC lies near 370-400 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Ext. Data Fig. 2d inset; C-003; C-004
- **Would settle it:** A low-field M(T) or Arrott plot.
- **Summary:** M(T) at 0.5 T gives a broadened transition; low-field literature values are 371-380 K.

### C-04: The measured composition has fewer valence electrons, which lowers EF in a rigid-band picture, not raises it

**Claim (verbatim).** "revealing a slight cobalt sub-stoichiometry that shifts of the actual Fermi level to EF=0.4473 eV" (Ext. Data Fig. 3a caption)

**Internal evidence.** Calculation (s+d, s+p valence counts Co 9, Ti 4, Ge 4): Co1.88Ti1.07Ge1.05 has 1.88x9 + 1.07x4 + 1.05x4 = 25.40 electrons per formula unit against 26 for Co2TiGe, i.e. 0.6 fewer. A rigid shift is then negative. No defect or supercell calculation is given.

**Literature.** Barth et al. use the Slater-Pauling count M = Z - 24 for this family [C-003]. The measured M of about 1.87 µB suggests the true deficiency may be smaller than EDS indicates, which would give a shift near zero, still not +0.447 eV.

**Alternatives.** Antisite defects could act non-rigidly; this is not calculated.

**Standard practice.** A Fermi-level placement should be consistent with composition (P-18).

**Strongest reading.** The crystal is slightly off stoichiometry.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Ext. Data Fig. 3a; C-003
- **Would settle it:** A supercell or CPA calculation of EF for the measured composition, or ARPES/Hall carrier counting.
- **Summary:** The measured composition has fewer valence electrons, which lowers EF in a rigid-band picture, not raises it.

### C-05: Residual resistivity of about 197 µΩ cm and RRR of 1.55 show strong disorder

**Claim (verbatim).** "This robustness fundamentally manifests the high crystallographic perfection of our single crystals, where extrinsic skew-scattering and side-jump contributions are largely suppressed" (Results, p. 7)

**Internal evidence.** ρxx is about 197 µΩ cm at 2 K and 305 µΩ cm at 400 K: RRR = 305/197 = 1.55 (about 1.41 at 300 K). That is a strongly scattering metal. A constant σxy is expected for side jump as well as for the intrinsic term, so it cannot show that side jump is small.

**Literature.** Polycrystalline Co2TiGe in Roy et al. has a lower 2 K resistivity, 141 µΩ cm [C-004].

**Alternatives.** Side-jump and intrinsic terms are both independent of σxx and are not separable by dc measurement [C-010]. σxx here is about 5×10³ S/cm, in the range that review calls the bad-metal regime (below 10⁴).

**Standard practice.** Separation needs σxy against σxx on samples of different disorder (P-17).

**Strongest reading.** σxy changes little between 2 and 300 K in this crystal.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Ext. Data Fig. 3b; C-004; C-010
- **Would settle it:** Scaling of the anomalous Hall signal over crystals of different residual resistivity.
- **Summary:** Residual resistivity of about 197 µΩ cm and RRR of 1.55 show strong disorder.

## Group C summary

- Verdicts: 2 Supported, 1 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-04
- Registry changes made in this phase: none
