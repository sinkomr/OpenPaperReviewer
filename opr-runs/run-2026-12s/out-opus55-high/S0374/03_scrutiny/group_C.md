# Phase 3, Group C: Room-temperature polarized Raman and mode assignment

### C-01: Atom count and the irreducible representation

**Claim (verbatim).** "The primitive unit cell of Ta2NiSe7 consists of thirty atoms occupying the 4i Wyckoff positions. According to the group theory analysis, the irreducible representation of the optical vibrational modes … is represented as Г𝑜𝑝𝑡𝑖𝑐𝑎𝑙 = 20𝐴𝑔 + 9𝐴𝑢 + 10𝐵𝑔 + 20𝐵𝑢" (p. 6)

**Internal evidence.** In C2/m, each 4i orbit contributes 2Ag + Au + Bg + 2Bu to the primitive-cell modes, from two atoms.
- The paper's own 20Ag + 10Bg therefore implies 10 orbits, which is 20 atoms in the primitive cell (2 formula units; Z = 4 in the conventional cell).
- Thirty atoms would give 30Ag + 15Bg.
- Table S1 lists exactly 20 calculated Ag and 10 Bg modes (counted here). That confirms 20 atoms.
- With 20 atoms there are 60 modes. Taking off the acoustic Au + 2Bu leaves Γ_optical = 20Ag + 9Au + 10Bg + 18Bu = 57. The printed sum is 59 (20Bu), which equals neither 57 nor 87 (3 × 30 − 3).

**Literature.** [28], [38] not opened. The count above follows from the space group alone.

**Alternatives.** "Thirty" might refer to the 30 Raman-active modes. Even so, the Bu count is still wrong.

**Standard practice.** Not applicable.

**Strongest reading.** The Raman-active count, 20Ag + 10Bg, is right and is what the analysis uses. The atom count and the Bu count are wrong.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 6; Table S1 (20 Ag + 10 Bg calculated modes)
- **Would settle it:** a corrected statement: 20 atoms per primitive cell and Γ_optical = 20Ag + 9Au + 10Bg + 18Bu.
- **Summary:** The paper's own 20Ag + 10Bg (Table S1) implies 20 atoms per primitive cell, not thirty. The Bu count (20) is also inconsistent.

### C-02: Nineteen modes in HO, fifteen in VO

**Claim (verbatim).** "The room temperature Raman spectra (Figure 4b) show a total of nineteen Raman modes when … the incident laser coincides with the b-axis (HO configuration, along intrachain direction), whereas fifteen Raman modes are detected when 𝐸⃗𝑖 coincides with the c-axis" (p. 7)

**Internal evidence.**
- Fig. 4a labels N1–N19 in HO, including N13. The text says N13 "remains undetectable" in HO, which would leave 18.
- Table S1 marks N8, N10, N15 and N18 as HO-only, and M1 and M2 as VO-only. That leaves 15 N-modes plus M1 and M2, which is 17 for VO, not 15.
- The text also says N5 "disappear[s]" in VO, although Table S1 gives N5 no HO-only mark.
- The sentence cites "Figure 4b" for both orientations.

**Literature.** None needed.

**Alternatives.** The counts may have been made under a different criterion, but none is stated.

**Standard practice.** One consistent list of modes per geometry (P-16).

**Strongest reading.** HO shows more modes than VO at 300 K, and several modes are specific to one orientation. The exact counts are not consistent across the text, Fig. 4 and Table S1.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 7; Fig. 4; Table S1
- **Would settle it:** one table of the modes seen in each orientation, matching the figure labels.
- **Summary:** HO shows more modes than VO, but the counts of 19 and 15 do not match Table S1 (19 and 17) or the text's own N13 and N5 remarks.

### C-03: Symmetry agreement with the calculation

**Claim (verbatim).** "All the experimentally observed characteristic Raman modes and their symmetry analysis show good agreement with the phonon calculation (listed in Supporting Information Table-S1, and see Figure S2) and the earlier reports." (p. 7)

**Internal evidence.** Frequencies agree with the calculation to within about 10 cm⁻¹ (Table S1). The SI admits two symmetry mismatches (119 and 227 cm⁻¹). Table S1 also pairs N7, 80 cm⁻¹ (Ag), with a calculated 86.32 cm⁻¹ Bg, a third mismatch that is not acknowledged.
- The Bg tensor given in the SI, (0 e 0; e 0 f; 0 f 0), has zero bb and cc elements. A Bg mode should therefore be absent in both parallel geometries, HO and VO.
- Fig. S2 agrees: N2 and N11 (Bg) have nodes at 0° and 90°.
- Table S1 nevertheless lists N2, N11 and N17 (Bg) without an orientation mark, which by its own convention means they "appear in both orientations". Fig. 4a labels N2 and N11 in HO.

**Literature.** [28], [38] not opened.

**Alternatives.** Leakage from imperfect alignment or depolarization would let forbidden Bg modes appear weakly. That is plausible but not stated.

**Standard practice.** Assignments consistent with the selection rules for the geometry used (P-26).

**Strongest reading.** Frequencies match the calculation well, and most symmetry assignments are consistent with the polar plots.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table S1; Fig. S2; SI p. 5 (Raman tensors)
- **Would settle it:** cross-polarized (b–c) spectra confirming the Bg modes, and a corrected Table S1.
- **Summary:** Frequencies agree, but there is a third unacknowledged symmetry mismatch, and Bg modes are listed in parallel geometries where their tensor forbids them.

### C-04: Axis identification

**Check.** The Ag polar plots in Fig. S2 (N1, N3, N12, N15, N18) are two-lobed, with their maxima along a common axis. Fig. 4 shows the orientation-selective modes. Taken together, they identify the b and c directions, the standard use of polarized Raman for such crystals. The needle growth axis (b) gives an independent check (p. 4).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Polar plots and orientation-selective modes identify the in-plane axes, consistent with the needle (b) axis.

## Group C summary

- Verdicts: 1 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-03 (selection rules bear on E-06)
- Registry changes made in this phase: none
