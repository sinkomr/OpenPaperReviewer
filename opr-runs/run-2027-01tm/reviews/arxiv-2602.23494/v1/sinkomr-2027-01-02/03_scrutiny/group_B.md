# Group B: Homogeneous strain doping

### B-01: He gives c-axis strain

**Check.** Ref 24 shows reversible single-axis c expansion by He implantation in an epitaxial oxide film [C-005]; Fig. 2 shows the same behaviour here.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-005; paper: Fig. 2
- **Summary:** Established technique, reproduced in Fig. 2.

### B-02: fringes and damage

**Check.** Fringes persist up to 40x10^15 cm^-2 in Fig. 2a, which shows that the film keeps a well-defined thickness and smooth interfaces. They do not test point defects, and no damage threshold is given or measured.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2a
- **Would settle it:** A defect-sensitive probe (rocking curves, RBS/channelling, transport) against dose.
- **Summary:** Fringes show interface quality, not absence of He-induced defects.

### B-03: c strain versus dose

**Check.** The 4.3 % end value matches Fig. 2c. The curve is not linear: about 1.55 % is reached at 5x10^15 (0.31 % per 10^15), then the slope falls to about 0.08 % per 10^15.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2c
- **Would settle it:** Quote the two slopes, or say the increase is monotonic.
- **Summary:** 4.3 % holds; the dose dependence is monotonic but not linear.

### B-04: a nearly constant

**Check.** Most doses give eps_xx of about -0.3 % or less, but Fig. 2c shows about -0.95 % at 5x10^15 (+/-0.05 %), which the text's range of -0.2 to -0.3 % (p. 3) leaves out. No uncertainty is given.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2c, p. 3
- **Would settle it:** Error bars on a, and a statement about the 5x10^15 point.
- **Summary:** One plotted point reaches about -0.95 %, outside the quoted range.

### B-05: uniform strain keeps AFM

**Claim (verbatim).** "SQUID measurements reveal that this uniform uniaxial strain, even as large as 4.3%, preserves the antiferromagnetic ground state, with only small shifts in TN" (p. 3; abstract)

**Internal evidence.** Fig. 4a shows the 2 % film with a peak near 7 K and no excess above it. The published supplement's Fig. S3 shows capped films at 0.8, 1.5 and 4.3 % and uncapped films at 2.0 and 2.6 %, all with a cusp between about 7.5 and 8.5 K.

**Literature.** S3 belongs to the published version [C-014]; v1 itself shows only the 2 % film.

**Alternatives.** A cusp in M(T) at 100 Oe could come from a spin-glass-like state rather than long-range AFM order; no ac susceptibility or neutron data address this. Either way no ferromagnetism appears.

**Standard practice.** Several strains measured, with and without cap: adequate for the limited statement (P-10). Uncertainties on TN are absent (P-2).

**Strongest reading.** Uniformly dosed films show no ferromagnetic-like excess and keep a low-temperature cusp that moves by about 1 K.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a; C-014
- **Summary:** Uniform films keep a low-temperature cusp; no ferromagnetism.

### B-06: DFT uniaxial

**Claim (verbatim).** "the antiferromagnetic configuration remains as the ground state under uniaxial strains out-of the plane up to 10%" (p. 3)

**Internal evidence.** The published Fig. S4 gives E_FM - E_AFM of 10.5 meV at zero strain, about 8.9 meV at 4 % and about 0.1 meV at 10 %, comparing one A-type AFM state with FM.

**Literature.** The published calculation (VASP, PBE, U = 6 eV) is not the one described in v1 (ABINIT, LDA, U = 10 eV) [C-013, C-014], so v1's own calculation cannot be inspected. Ref 18 notes that the AFM structure of GdAuGe is unsolved [C-001].

**Alternatives.** Other AFM configurations, U value and functional can move a margin that has vanished by 10 %.

**Standard practice.** A convergence and U-dependence statement would be expected (P-2).

**Strongest reading.** Within one calculation and one AFM model, A-type AFM stays below FM up to just under 10 %, with a margin that shrinks to nearly zero.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-014: Fig. S4; C-013
- **Would settle it:** The energy differences for v1's settings, over several AFM states and U values.
- **Summary:** Only one AFM state compared, and the margin nearly vanishes at 10 %.

### B-07: DFT biaxial

**Check.** The published supplement repeats the statement in its text, but its Fig. S4 plots only uniaxial and shear strain; no biaxial result is shown in any material read.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-014
- **Would settle it:** The biaxial-strain energy curve.
- **Summary:** No biaxial result is shown anywhere read.

## Group B summary

- Verdicts: 2 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-01, B-05, B-06
- Registry changes made in this phase: none
