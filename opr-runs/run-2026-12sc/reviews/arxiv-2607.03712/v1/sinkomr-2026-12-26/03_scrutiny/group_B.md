# Scrutiny, group B: Raman and DFT

### B-01: Parent Raman modes

**Check.** Fig. 2 shows the Pr peak at about 162 cm⁻¹ and the overlapping As and Fe peaks near 204 and 211 cm⁻¹ with Lorentzian fits.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The three peaks and their fits are shown.

### B-02: Softening to x = 0.3

**Claim (verbatim).** "With increasing Sb substitution up to x ≈ 0.30, all three Raman-active phonon modes exhibit a systematic shift toward lower frequencies (phonon softening)." (Sec. III(b), p. 8)

**Internal evidence.** Read from Fig. 2b: As 204.5, 204.3, 204.6, 202.8; Pr 162.5, 163.5, 162.2, 161.2; Fe 211.2, 210.5, 210.0, 208.8 cm⁻¹ for x = 0, .05, .15, .3. Total shifts are 1–2.4 cm⁻¹. The caption says errors are smaller than the symbols but no values are given.

**Literature.** None needed.

**Alternatives.** Spot-to-spot variation in a multiphase pellet could be about 1 cm⁻¹; the five-spot spread is not reported.

**Standard practice.** Peak positions with fit and spot-to-spot uncertainties (P-2).

**Strongest reading.** All three modes are 1–2.4 cm⁻¹ lower at x = 0.3 than at x = 0.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2b
- **Would settle it:** Table of positions with spot-to-spot spread.
- **Summary:** The Fe mode softens steadily; the As mode is flat to x = 0.15 and the Pr mode is not monotonic.

### B-03: Enhanced pnictogen softening above 0.3

**Claim (verbatim).** "the pnictogen-related (A₁g) mode associated with the As/Sb sublattice displays a significantly enhanced softening." (Sec. III(b), p. 8; Fig. 2b)

**Internal evidence.** Only x = 0.6 lies above 0.3. In Fig. 2a the x = 0.6 'As' feature near 196 cm⁻¹ is a small broad component under the 206 cm⁻¹ peak. The shift from x = 0.3 is about 6.5 cm⁻¹ against 3 cm⁻¹ for Fe.

**Literature.** None.

**Alternatives.** The weak component could be noise, a background term or an impurity mode, or the assignment of the two upper peaks could be exchanged in part. Nothing shown excludes these.

**Standard practice.** Data at x = 0.4 and a constrained-width fit test (P-4, P-7).

**Strongest reading.** At x = 0.6 the fit places a weak component 8 cm⁻¹ below the parent As mode.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a, 2b
- **Would settle it:** Spectra at x = 0.4 and 0.6 from several spots, with polarization to fix the symmetry.
- **Summary:** It rests on one composition, x = 0.6, where the As peak is a weak shoulder in a sample with many secondary phases.

### B-04: Abstract: Raman and DFT

**Claim (verbatim).** "Raman spectroscopy and DFT reveal lattice expansion and pronounced softening of pnictogen-related vibrational modes upon Sb substitution." (Abstract)

**Internal evidence.** Measured As-mode shifts: ≈0 to x = 0.15, −1.7 cm⁻¹ at 0.3, −8 cm⁻¹ at 0.6. The large drop (216 → 138 cm⁻¹) is a calculation for the end member PrFeSbO, which was not made. Neither Raman nor the DFT inset measures or reports lattice expansion; XRD does (A-05).

**Literature.** None.

**Alternatives.** See B-03 for the weakness of the x = 0.6 point.

**Standard practice.** DFT settings (P-12) and more compositions (P-7).

**Strongest reading.** Raman modes soften modestly with Sb, mostly at x = 0.6; calculation predicts a much lower pnictogen mode in PrFeSbO.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b; Fig. 1c
- **Would settle it:** The statement restated with the measured shifts, plus B-03 data.
- **Summary:** Measured softening is about 8 cm⁻¹ (4 %) at x = 0.6 and under 2 cm⁻¹ to x = 0.3; expansion comes from XRD, not Raman.

### B-05: DFT frequencies

**Claim (verbatim).** "predicting a pronounced reduction in the A₁g phonon frequency of the pnictogen layer from ~220 cm⁻¹ in PrFeAsO to ~140 cm⁻¹ in the hypothetical fully substituted PrFeSbO compound." (Sec. III(b), p. 8; Fig. 2b inset)

**Internal evidence.** The inset gives 216 and 138 cm⁻¹. The experimental section has no DFT paragraph: no code, functional, cutoffs, k-mesh, magnetic state, treatment of F or of the 4f electrons, or structure used. As a magnitude check, mass alone would give 216 × (74.9/121.8)^1/2 ≈ 169 cm⁻¹ for a pure pnictogen mode; 138 cm⁻¹ needs an additional force-constant softening of about a third, which may be right for an expanded cell but cannot be checked.

**Literature.** None opened.

**Alternatives.** Not applicable.

**Standard practice.** Methods and structures must be disclosed (P-12).

**Strongest reading.** A calculation of unstated setup gives 138 cm⁻¹.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Experimental section; Fig. 2 inset
- **Would settle it:** A methods paragraph and input files.
- **Summary:** No computational method is described anywhere in the paper.

### B-06: Size and mass effects

**Claim (verbatim).** "the enhanced phonon softening observed at higher Sb concentrations originates from the combined effects of lattice expansion (size effect) and the larger atomic mass of Sb (mass effect)." (Sec. III(b), p. 8)

**Internal evidence.** A linear interpolation of the DFT end points predicts about −47 cm⁻¹ at x = 0.6; the measured shift is −8 cm⁻¹. No calculation at intermediate x, at fixed volume or with fixed mass is shown.

**Literature.** None.

**Alternatives.** Two-mode behaviour (separate As-like and Sb-like modes) would leave the As peak nearly in place and put an Sb mode near 140–170 cm⁻¹, under the Pr peak; a low actual Sb content would also reduce the shift. Neither is discussed.

**Standard practice.** Fixed-volume or virtual-mass calculations.

**Strongest reading.** Softening is compatible in sign with a heavier, larger pnictogen.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b and inset
- **Would settle it:** Calculations varying mass and volume separately; a search for an Sb mode.
- **Summary:** No calculation or experiment separates the two effects, and the measured shifts are far below the end-member interpolation.

### B-07: Two regimes

**Claim (verbatim).** "At low Sb concentrations (x ≤ 0.30), the frequency shift appears to be dominated by lattice expansion, whereas at higher Sb doping levels (x > 0.30), both lattice expansion and mass effects contribute significantly" (Sec. III(b), p. 8)

**Internal evidence.** c is unchanged to x = 0.2 (A-05) while the Fe mode falls by about 1 cm⁻¹ and the As mode does not move.

**Literature.** None.

**Alternatives.** Fit scatter, or F/impurity variation between samples.

**Standard practice.** Grüneisen-type estimate or calculations (P-5).

**Strongest reading.** The shifts at low x are too small to apportion.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1c; Fig. 2b
- **Would settle it:** As for B-06.
- **Summary:** The Fe mode shifts where c does not change (x ≤ 0.2), and only one composition lies above 0.3.

### B-08: Luminescence above 0.6

**Check.** No spectrum is shown; the statement only limits the data set and nothing rests on it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Summary:** A report of a measurement limit, plausible for samples with large impurity content.

## Group B summary

- Verdicts: 2 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
