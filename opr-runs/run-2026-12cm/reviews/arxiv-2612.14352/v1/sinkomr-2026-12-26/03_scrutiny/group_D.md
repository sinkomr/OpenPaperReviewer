# Phase 3: Group D, Band-structure calculations

### D-01: Bands cross E_F and disperse along Γ–Z

**Check.** Fig. 3a shows bands of both spins crossing 0 eV and Γ–Z variations of order 0.1–0.2 eV. Ref. 28 independently found the dispersion more prominent out of plane [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a
- **Summary:** Visible in Fig. 3a as an output of the calculation; ref. 28 also found stronger out-of-plane dispersion.

### D-02: Metallic electronic structure

**Claim (verbatim).** "indicating a metallic electronic structure and enhanced interlayer electronic coupling in the ideal crystal" (Results, p. 4; abstract)

**Internal evidence.** Figure 3 shows bands crossing E_F and a finite DOS. The functional, any +U, dispersion correction and magnetic ordering are not given in the main text. 'Enhanced' has no comparison framework computed.

**Literature.** Ref. 28 computed the bulk Cu2 framework of the same ligand with HSE06 and a high-spin state and obtained an indirect gap of about 0.61 eV (alpha) and 0.45 eV (beta), with a measured optical gap near 0.5 eV [C-001]. Its monolayer was also gapped.

**Alternatives.** Semi-local functionals commonly close or shrink gaps in open-shell Cu–semiquinoid solids by over-delocalizing (established DFT limitation, stated from field knowledge). A different magnetic order or relaxed geometry may also explain the difference. The measured activated behaviour below 266 K is not what an ordinary metal does, though grain or defect effects could cause it.

**Standard practice.** P-16: state the functional and test a hybrid or +U with several magnetic orderings.

**Strongest reading.** With the authors' settings, the ideal crystal comes out metallic with bands dispersing along Γ–Z. Whether the material is a metal is not settled by that.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3; C-001
- **Would settle it:** The same band structure with HSE06 (or PBE+U) and the lowest-energy magnetic order, with all settings stated.
- **Summary:** The calculation shown is metallic, but an HSE06 study of the same framework found a gap; functional and settings are not stated.

### D-03: Ligand character at E_F

**Check.** At the Fermi line in Fig. 3b the C and O curves are much larger than Cu. The split between metal and ligand can change with functional (see D-02).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b
- **Summary:** Fig. 3b shows C and O weight dominating at E_F for the calculation as run.

### D-04: Origin of spin asymmetry

**Claim (verbatim).** "The asymmetry between the two spin channels may arise from exchange interactions involving the Cu 3d orbitals" (Results, p. 4)

**Internal evidence.** No spin-density map or orbital analysis is shown; Cu weight at E_F is small in Fig. 3b.

**Literature.** Refs 35 and 36 concern Cu–triphenylene systems (not opened).

**Alternatives.** Unpaired spin on ligand (semiquinoid) states would also give a spin asymmetry; ref. 28 places unpaired spins on Cu and O centres [C-001].

**Standard practice.** Spin-density or Mulliken/Bader spin populations.

**Strongest reading.** The calculation is spin polarized; the origin is not analysed.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 4
- **Would settle it:** Spin density and atomic spin populations for the converged magnetic state.
- **Summary:** A hedged suggestion with no analysis of spin density or exchange to test it.

## Group D summary

- Verdicts: 2 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-02
- Registry changes made in this phase: none
