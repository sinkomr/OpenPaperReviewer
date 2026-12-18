# Group E: DFT model and electronic structure

### E-01: The relaxed model has enhanced symmetry

**Claim (verbatim).** "Upon full structural relaxation, the system converges to a state with enhanced symmetry: the oxygen atoms adjacent to W sites become coplanar along both the [100] and [010] directions" (p. 9)

**Internal evidence.** Fig. 3a-c draws the relaxed model; the W-O rows look straight in the [100] and [010] views. The composition, the supercell, the number and positions of removed oxygens, the space group of the relaxed structure and any distortion amplitudes are not given; the Methods mention "Bi₂WO₅.₅" and an 8×8×3 k-mesh, which suggests the 36-atom cell with two oxygens removed. The statement that the symmetry is "enhanced" cannot be checked without the structure file.

**Literature.** C-008 gives the P2₁ab pristine structure for comparison.

**Alternatives.** n/a.

**Standard practice.** Give the structure (CIF) and the symmetry found by a symmetry finder (P-2, P-36).

**Strongest reading.** The drawn relaxed model has flatter W-O rows than the pristine structure.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a-c; Methods p. 18
- **Would settle it:** the relaxed structure file and its space group, with the vacancy positions.
- **Summary:** A relaxed model is drawn; its symmetry and composition are not specified.

### E-02: Model agrees with the images

**Claim (verbatim).** "These relaxed structural features are in excellent agreement with the atomic-resolution images presented in Figs. 2d–f, validating the fidelity of our theoretical model." (p. 9)

**Internal evidence.** The comparison is by eye. No simulated iDPC image from the model is shown, the model was built to include the pattern seen (so agreement is partly built in), and the relation between the model's oxygen content and what the images imply is not stated. The model's O loss (Bi₂WO₅.₅, 0.5 per formula unit) and the "pairs to singles" description in the images (one of two flanking oxygens per W, which would be more oxygen than 0.5 per formula unit) are not reconciled.

**Literature.** None.

**Alternatives.** n/a.

**Standard practice.** Multislice or iDPC image simulation of the model at matched conditions (P-26, P-36).

**Strongest reading.** The relaxed model has features similar in kind to those described for the images.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Depends on:** E-01, C-05
- **Basis:** paper: Fig. 2d-f, Fig. 3a-c, p. 9
- **Would settle it:** simulated iDPC images of the model, with and without the proposed vacancies, compared quantitatively with the measured images.
- **Summary:** "Excellent agreement" is a visual judgement without simulation.

### E-03: Calculated gap against optical gap

**Claim (verbatim).** "The pristine insulating phase exhibits a clear bandgap of ~2.9 eV (Fig. 3d), in reasonable agreement with our optical measurements (Fig. 1d)." (p. 9)

**Internal evidence.** Fig. 3d shows a gap of about 2.9 eV (read ± 0.1 eV). The "optical measurement" is the PL band at 2.66 eV (Fig. 1d), which is an emission energy, not an absorption edge. Gaps from the PBE functional used (Methods) are expected to fall below the measured gap, not above it [C-015, full text, which states that the gap is "strongly and comparably underestimated by LSDA and GGAs"]. A PBE gap 0.2-0.25 eV *above* the measured value is unusual; the cause (the structure used, spin-orbit or other settings) is not discussed.

**Literature.** C-015.

**Alternatives.** n/a.

**Standard practice.** Compare with an absorption-edge (Tauc) measurement, and state what the calculated gap is (P-36).

**Strongest reading.** The calculated gap (≈ 2.9 eV) is within about 0.25 eV of the measured PL band (2.66 eV) and the quoted optical gap (2.75 eV, ref. 34 not read).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d, Fig. 1d; C-015
- **Would settle it:** an absorption-edge measurement on the pristine films and a statement of the settings and the structure for the calculation.
- **Summary:** The numbers are close, but a PBE gap above the measured one is unexpected and the "optical measurement" is a PL band.

### E-04: Gap closure as evidence for the insulator-to-conductor transition

**Claim (verbatim).** "the bandgap closes completely, and the Fermi level cuts through the conduction bands (Fig. 3e, red line). This provides direct electronic-structure evidence for the insulator-to-conductor transition" (p. 9)

**Internal evidence.** Fig. 3e shows a metallic band structure for an idealised ordered Bi₂WO₅.₅. Removing oxygen donates electrons, and any electron donation of that size to a d⁰ oxide fills its W 5d band, so the result follows from the doping and not from the ordering. The paper itself states that the measured film is not metallic and that DFT "does not account for the disorder inherently present" (p. 12), which is a limitation the paper states; it also says that "this expectation is, however, not borne out by the transport measurements" (p. 12). Thus the calculation shows what electron doping does to an ideal crystal.

**Literature.** C-015 on the limits of the functional (not central here).

**Alternatives.** Doping by hydrogen or any reducing species gives the same filled band in the same calculation (P-7).

**Strongest reading.** For an idealised ordered model with the oxygen deficiency of Bi₂WO₅.₅, a partially filled W 5d band results; the real film is not shown to have it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Depends on:** E-01
- **Basis:** paper: Fig. 3e, p. 12
- **Would settle it:** a calculation with hydrogen in place of vacancies, or a disordered vacancy arrangement at the same density, to see which features need the ordering.
- **Summary:** The idealised model is metallic, as electron doping would make it; it is not evidence that the ordering is needed.

### E-05: Charge confined to the W-O layers

**Check.** Fig. 3f shows the charge density within ±0.1 eV of E_F concentrated on the W-O layers, and Fig. S6 gives W ≈ 62.5 % of the PDOS at E_F (text) with the plotted PDOS consistent (W ≈ 6.7 of about 10.7 states/eV, read ± 1). For the model, this holds.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The model's states at E_F sit mainly on the W-O layers.

## Group E summary

- Verdicts: 1 Supported (E-05), 3 Partially Supported (E-01, E-03, E-04), 1 Unsupported (E-02), 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01 (E-02, E-04), E-04 (F-06, F-07)
- Registry changes made in this phase: none
