# Phase 3: Group D, Calculations and models

### D-01: Calculated Dirac crossings

**Check.** Fig. 4a shows a crossing at P about 0.1 eV above E_F. The same symmetry gives such points in I4/mcm SrNbO3 [C-004]. The structure used is not reported, and no irrep analysis is shown. "Near" means ~0.1 eV.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a; C-004
- **Summary:** Crossings are visible at zone-boundary points about 0.1 eV and more above the Fermi level.

### D-02: Nodal-line-like features

**Check.** Near-degenerate pairs appear along boundary segments in Fig. 4b; the caption's red dashed lines are drawn on the Brillouin-zone sketch, and no band panel identifies which degeneracies are symmetry-enforced.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Fig. 4b
- **Would settle it:** A zoom with irreducible representations along the named lines.
- **Summary:** Band pairs along zone-boundary paths are shown, but the degeneracies are not marked or analysed in the band panel.

### D-03: Evolution with strain

**Claim (verbatim).** "first-principles calculations reveal a strain-driven evolution from nodal-line band crossings in the orthorhombic phase to Dirac-electron band features in the tetragonal phase" (Abstract)

**Internal evidence.** Two structural models are compared (Methods p. 14-15). No strain is varied, and lattice constants, relaxation and the source of the structures are not given. SOC and k-mesh are stated.

**Literature.** Consistent with symmetry expectations for I4/mcm and Pnma; Ref. [28] abstract reports the two patterns [C-006].

**Alternatives.** Differences may reflect lattice parameters or relaxation choices that are not stated.

**Standard practice.** Report structures; compute along a strain path (P-14).

**Strongest reading.** DFT on I4/mcm and Pnma CaNbO3 gives point-like and line-like degeneracies respectively.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a-b; paper: Methods p. 14
- **Would settle it:** Structures and bands as a function of in-plane lattice constant.
- **Summary:** Calculations on two assumed structures show symmetry-dependent degeneracies, not a computed strain evolution.

### D-04: Two-carrier formula

**Check.** The printed right side is (µ²n + ...)/(e(µn + ...)²), with units of m³/C, which is R_H, not ρxy; an overall factor B is missing. The sign convention for n is not stated.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (1)
- **Would settle it:** The corrected equation and the code used for fitting.
- **Summary:** Eq. (1) as printed lacks the factor B and has the units of a Hall coefficient.

## Group D summary

- Verdicts: 1 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
