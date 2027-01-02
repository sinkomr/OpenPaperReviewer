# Phase 3: Group F, Topology and spin Hall response

### F-01: nodal ring

**Claim (verbatim).** "A quantized Berry phase of π is obtained, establishing the presence of a topologically nontrivial nodal-line semimetal phase in GdGaSi." (p. 10, Fig. 8)

**Internal evidence.** Fig. 8d,e show crossings forming a loop. No loop or Berry-phase values are shown. The text cites mirrors My, Mxy and Mxy-bar; the diagonal mirrors exchange the spin sublattices and so cannot label states within one spin channel.

**Literature.** Not checked against other work.

**Alternatives.** Accidental near-degeneracy.

**Standard practice.** Show the Berry phase and the one mirror whose plane contains the ring. Checklist: P-2.

**Strongest reading.** A loop of crossings without SOC.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Fig. 8
- **Would settle it:** Mirror eigenvalues on the ring plane.
- **Summary:** Crossings and gap-plane contours are shown; the Berry-phase run and the protection argument are not.

### F-02: multiple Weyl points

**Claim (verbatim).** "multiple Weyl points, and nontrivial topological surface states near the Fermi level." (Abstract; p. 10, Tables S2-S3)

**Internal evidence.** No energies or coordinate convention are given, so nearness to EF cannot be checked. Moments along [010] leave a mirror and two antiunitary two-fold operations, so nodes should come in sets; testing the 80 points under Cartesian and primitive reciprocal readings, no such operation maps the list onto itself.

**Literature.** Not applicable.

**Alternatives.** Unconverged node search or a Wannier model that breaks symmetry.

**Standard practice.** Energies, convention, symmetrized Wannier model (P-19). Checklist: P-19.

**Strongest reading.** The calculation returns many chiral band crossings.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Tables S2-S3, p. 11
- **Would settle it:** Energies of all nodes from a symmetrized model.
- **Summary:** Points with chirality are listed, but without energies, and the set lacks the expected symmetry.

### F-03: number of Weyl pairs

**Check.** Tables S2-S3 run from W1 to W40, each with + and - members: 80 points. The conclusions say twenty Weyl points.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Tables S2-S3
- **Would settle it:** a corrected value or statement from the authors' own files.
- **Summary:** The tables list forty pairs.

### F-04: topological surface states

**Claim (verbatim).** "The persistence of the extended Fermi-arc-like features for both surface terminations indicates that the topological surface states are robust against the choice of surface termination." (p. 11, Figs. 9, S15; Abstract)

**Internal evidence.** No projected node positions with chirality are overlaid and no arc is traced between partners.

**Literature.** Not applicable.

**Alternatives.** Trivial surface resonances.

**Standard practice.** Overlay projected nodes and count Chern numbers on slices. Checklist: P-9.

**Strongest reading.** Both terminations host surface-weighted features near EF.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 9, S15
- **Would settle it:** Arc connectivity between projected nodes.
- **Summary:** Surface spectral features are shown; their link to particular Weyl nodes is not.

### F-05: spin Hall values

**Claim (verbatim).** "their values are −221.64, 196.91, 254.37, −176.46, −448.25, and 448.59 (ℏ/e) S cm−1 , respectively." (p. 11, Fig. 10, Table S4; Abstract)

**Internal evidence.** Table S4 and Fig. 10d-f agree with the text, maxima 640 and 653 at +0.073 eV. The k mesh of the Kubo integral and the Wannier fit quality are not given, so five digits are not justified. The values hold for assumed AFM1 order with moments along [010].

**Literature.** Of the order of computed values for other metallic antiferromagnets [C-007].

**Alternatives.** Numerical noise from avoided crossings.

**Standard practice.** Convergence test. Checklist: P-2, P-3.

**Strongest reading.** The model gives a spin Hall conductivity of a few hundred (ħ/e) S/cm.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 10, Table S4
- **Summary:** Text, figure and table agree as outputs of the stated model; convergence is not reported.

### F-06: origin in Weyl and spin-split states

**Claim (verbatim).** "Weyl and spinsplit states produce spin Berry-curvature hot spots yielding an intrinsic spin Hall conductivity" (Abstract; p. 11, Fig. 10a-c)

**Internal evidence.** Fig. 10a-c follow high-symmetry paths, while the listed nodes lie off them. No comparison with the paramagnetic or non-split case is made, although a spin Hall effect needs neither.

**Literature.** Not applicable.

**Alternatives.** Ordinary SOC avoided crossings, which the text also names.

**Standard practice.** Momentum-integrated decomposition or a paramagnetic comparison. Checklist: P-7.

**Strongest reading.** The SHC comes largely from SOC-split near-degeneracies near EF.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 10a-c
- **Would settle it:** Compute the paramagnetic SHC with the same settings.
- **Summary:** Curvature peaks at near-degeneracies are shown; no analysis ties them to Weyl nodes or spin splitting.

### F-07: comparison with antiferromagnets

**Check.** The IrMn3 preprint of [42] gives a calculated 315 (ħ/e) S/cm [C-007]. [41], [43], [44] were not opened.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-007
- **Summary:** IrMn3 values near 315 (ħ/e) S/cm are of the same order.

## Group F summary

- Verdicts: 2 Supported, 4 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-02, F-05
- Registry changes made in this phase: none
