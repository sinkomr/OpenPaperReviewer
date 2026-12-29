# Group A: Material and phonons

### A-01: Indirect gap of about 2 eV

**Claim (verbatim).** "It exhibits an indirect electronic gap of approximately 2 eV associated with its correlated electronic structure" (p. 1)

**Internal evidence.** Asserted by citation.

**Literature.** Glawion et al. state that optical absorption experiments reported a charge gap of about 2 eV; the passage does not call it indirect [C-004]. Amirabbasi and Ekholm find indirect gaps in DFT+U, but of about 1.2 eV for U_eff = 2 eV, dependent on U, and say they could not reproduce an indirect Γ–X gap reported earlier [C-005]. The abstract of [16] gives no gap value [C-009].

**Alternatives.** The quoted 2 eV may be an optical charge gap whose direct or indirect character is not fixed by these sources.

**Standard practice.** A gap value is given with the measurement that determined it and its character.

**Strongest reading.** A charge gap of about 2 eV has been reported from optics; its indirect character is not shown by the sources opened.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-004; C-005
- **Would settle it:** The source that measured an indirect gap of this size, cited at this sentence.
- **Summary:** The ~2 eV optical gap is reported; "indirect ~2 eV" is not established by the sources opened.

### A-02: Magnetic and structural transition

**Check.** Komarek et al. report T_N = 80 K with an orthorhombic-to-monoclinic distortion (space group P2/n, γ = 90.2°) [C-007]; Wang et al. give 79 K [C-008].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-007; C-008
- **Summary:** Matches the opened literature.

### A-03: Mode count

**Check.** The decomposition 3Ag + 6Bg + 2Au + 4Bu given in S1 is the expected one for the monoclinic cell, and Table S1 lists nine Raman modes.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Standard symmetry result, consistent within the paper.

### A-04: Three Ag modes

**Check.** Fig. 1d and Fig. S2 show the three peaks; calculated values (189.5, 367.0, 395.5 cm⁻¹) are 3–5 % low, which keeps the ordering.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Peaks are clear and the calculation orders them correctly.

### A-05: Displacement patterns

**Check.** Only schematics and a projected density of states are given; no eigenvector amplitudes. The description is taken from the calculation and could not be recomputed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Calculation output consistent with the schematics; not independently checked.

### A-06: Measured B1g and B2g

**Check.** Table S1 gives 'measured' B1g = 93.5 and B2g = 135.5 cm⁻¹. No spectrum in the paper reaches below about 180 cm⁻¹ (Figs. 1d, 2a, S2), and S3 lists only B3g–B6g as appearing on tilting.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table S1; Figs. S2, S3 text
- **Would settle it:** The spectrum showing the 93.5 and 135.5 cm⁻¹ peaks, with its geometry.
- **Summary:** Two tabulated "measured" frequencies have no spectrum in the paper.

### A-07: Z-point activation on tilting

**Claim (verbatim).** "The activation of these modes upon tilting the sample indicates that Raman scattering from phonons at the Z point of the Brillouin zone becomes allowed" (S3, p. 10)

**Internal evidence.** Fig. S2 shows B3g–B6g appearing at 30° tilt. S3 itself labels them Bg, and S1 counts Bg as Γ-point Raman-active modes whose calculated Γ frequencies are those of Table S1.

**Literature.** The abstract of [48] concerns magnetic zone-folded phonons in CrOCl, not tilt-activated modes in CrSBr, the material the sentence names with it; the full text was not read [C-016].

**Alternatives.** Calculation: the largest momentum light can give is q = 4πn/λ = 4π × 2.5 / 515 nm ≈ 0.0061 Å⁻¹ (n = 2.5 assumed). The zone boundary is π/c = π / 7.89 Å = 0.40 Å⁻¹, so q is about 1.5 % of it (3 % even for n = 5). Tilting turns q but cannot bring it to Z. The ordinary explanation is the selection rule: with the c axis unique, Bg tensors have only xz and yz elements, which need a field component along c; tilting supplies one. Magnetic zone folding would not depend on tilt.

**Standard practice.** Selection-rule analysis of the tilted geometry.

**Strongest reading.** Tilting activates the Γ-point Bg modes through their xz and yz tensor elements.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: S1 factor-group analysis and c = 7.89 Å; S3; Table S1
- **Would settle it:** Replace the Z-point statement with the selection-rule argument, or show a tilt-dependent frequency that requires finite momentum.
- **Summary:** Tilting cannot reach Z-point momentum; it lifts the selection rule for Γ-point Bg modes.

## Group A summary

- Verdicts: 4 Supported, 1 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
