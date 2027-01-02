# Group F: Structure and first-principles

### F-01: Structural anomalies near T*

**Claim (verbatim).** "our temperature-dependent single-crystal Laue diffraction reveals subtle but distinct anomalies in the lattice parameters (a and c), unit-cell volume, Se–Se dimer bond length, and the dihedral angle between consecutive Se4 planes near the T ∗" (Sec. III)

**Internal evidence.** Fig. S1 has one temperature (95 K) below 145 K, so nothing locates a change at 100 K. Between 145 and 95 K, c changes by about 0.03 Å and a by about 0.017 Å, while the text quotes a = 9.53(7) Å and c = 12.77(10) Å. The Se-Se change is about 0.001 Å and the dihedral angles evolve gradually. No error bars are plotted. Temperatures in Fig. S1 (145, 250 K) and Table S1 (270, 220 K) do not match.

**Literature.** Not needed.

**Alternatives.** Ordinary thermal contraction and refinement scatter.

**Authors' best reply.** c is flat from 300 to 145 K and drops only at 95 K, which looks anomalous. It is one point, without error bars, and the only stated uncertainties exceed the change.

**Standard practice.** Error bars and dense points through the transition (P-2, P-12).

**Strongest reading.** The lattice contracts between 145 and 95 K.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S1, Supplement S1
- **Would settle it:** lattice parameters with uncertainties every few kelvin from 70 to 130 K.
- **Summary:** One point below 145 K, without error bars, cannot show an anomaly at 100 K.

### F-02: I422 to C2 distortion via I4

**Claim (verbatim).** "First-principles calculations reveal a structural distortion from the high-symmetry I422 phase to a low-symmetry C2 phase, via an intermediate I4 symmetry." (Abstract)

**Internal evidence.** The calculations do not find the distortion: the text says "we explicitly incorporate the displacement of Ta atoms along the Ta chain (along the c-axis) to depict the crystal structure change due to the CDW transition". No relaxation, phonon instability or energy comparison between C2, F222 and I222 is reported. The I4 choice rests on experiment, and the text says this "eliminates the possibility first two intermediate phases", but Table S1 marks I222, F222 and C2 "NA" at every temperature. The only refinement below T* (95 K) is I4, with the same R1 as I4 at 175 K (4.41 and 4.43 %); no temperature refines in C2. The path is therefore not derived by the calculations and not observed.

**Literature.** Published refinement of the CDW state at 110 K uses a monoclinic superspace group on an F-centred supercell, with incommensurate modulation setting in at 263 K [C-001]; it is a description of the CDW itself.

**Alternatives.** The imposed Ta pattern is the known CDW tetramerization [C-002]; the caption of Fig. 5 itself calls C2 the "low temperature (C2) CDW phase".

**Authors' best reply.** The distorted cell is 71 meV lower in energy than I422, and C2 is reachable through I4. That supports a model of the CDW distortion; it is not a narrower form of the claim about the 100 K transition, which the abstract's next sentence ties it to.

**Standard practice.** Superlattice reflections or a refinement with significance tests, plus a stated DFT set-up (P-12, P-13).

**Strongest reading.** C2 is a subgroup reachable from I422 through I4, and an assumed Ta displacement pattern can be computed in it.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Sec. II.D, Table S1; C-001; C-002
- **Would settle it:** a structure refinement at 80 K and 120 K testing C2 against I4 and the published monoclinic CDW model.
- **Summary:** The C2 structure is put in by hand and no refinement shows it at any temperature.

### F-03: Gap opening in the hidden-order phase

**Claim (verbatim).** "This leads to renormalization of the electronic structure near the Fermi level and opening of a bandgap in the hidden-order phase." (Abstract)

**Internal evidence.** The gap of Fig. 5(b) belongs to a structure built to represent the CDW distortion (F-02). Nothing ties it to temperatures below 100 K. The measured resistance is activated, and the crystal gapped, from T_CDW downward.

**Literature.** Published structural work places Ta tetramerization in the CDW phase [C-001, C-002].

**Alternatives.** The computed gap is the CDW gap.

**Standard practice.** Gap measured or computed for an experimentally determined structure (P-13).

**Strongest reading.** A Ta-displaced model structure has a gap of about 0.1 eV in this calculation.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** F-02
- **Basis:** paper: Sec. II.D, Fig. 5(b); C-002
- **Would settle it:** spectroscopy of the gap across 100 K.
- **Summary:** The computed gap belongs to the CDW distortion, not to a demonstrated 100 K phase.

### F-04: Energy of the distorted cell

**Check.** No code, functional, spin-orbit treatment, k-mesh or structure file is given. The 71 meV is stated for the 22-atom primitive cell.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II.D
- **Would settle it:** the DFT input files and structures.
- **Summary:** No computational details are given.

### F-05: I422 and I4 bands identical

**Check.** Expected for displacements of order 0.007 Å, and Fig. 5(a) shows overlapping curves.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(a)
- **Summary:** Overlapping bands are shown, as expected for a tiny distortion.

### F-06: Se displacements point to a lattice-driven origin

**Claim (verbatim).** "atomic displacements of 8c Wycoff positions of Se atoms which causes the lowering of symmetry from D4 to C4 . This strongly suggests a lattice-driven origin for the observed hidden-order transition near T ∗" (Sec. II.D)

**Internal evidence.** The quoted 0.007 Å is an order of magnitude below the stated lattice-parameter uncertainty. Table S1 prefers I4 already at 220 and 175 K, so whatever the I4 distortion is, it does not set in at 100 K. A lower R factor for a subgroup with more parameters needs a significance test.

**Literature.** Not needed.

**Alternatives.** Over-parameterised refinement.

**Standard practice.** Hamilton R-ratio test and positional uncertainties (P-12).

**Strongest reading.** The I4 refinement fits better than I422 at 175 K.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. II.D, Table S1
- **Would settle it:** refined coordinates with uncertainties above and below 100 K.
- **Summary:** The I4 fit appears far above T*, so it cannot drive a 100 K transition.

### F-07: 216 meV close to 0.1 eV

**Check.** The values differ by a factor of about 2, the 216 meV applies to 190-240 K (B-02), and the text later gives the computed gap as "∼0.2 eV" (p. 7) against ∼0.1 eV elsewhere.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II.D, Sec. III
- **Would settle it:** one gap value for each, compared at the same temperature.
- **Summary:** A factor-of-two difference, with two different computed gaps in the text.

## Group F summary

- Verdicts: 1 Supported, 0 Partially Supported, 4 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: F-02, F-03
- Registry changes made in this phase: none
