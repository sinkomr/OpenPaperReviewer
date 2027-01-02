# Group D: Density functional theory

### D-01: Marked experimental modes in Fig. 7

**Claim (verbatim).** "Red and green spheres indicate experimentally observed phonon modes in α-Bi4I4 and β-Bi4I4, respectively." (Fig. 7 caption)

**Internal evidence.** Read from the 300 dpi image (+/-0.5 cm-1), the beta spheres are at 22, 39, 51, 54, 90, 106, 110 and 128 cm-1; the alpha spheres at 23, 45, 50, 52, 60, 88, 102, 107 and 120. Measured beta peaks in Fig. 5 are about 41, 56.7, 103 and 119 cm-1. The 128 cm-1 sphere equals the calculated value in Fig. 8h, not the measured 119. Several spheres (22-23, 60, 107, 110) match no peak reported in the text. Each sphere lies on a calculated branch.

**Literature.** Not needed.

**Alternatives.** A different, unreported data set could be meant; no measured spectrum in the paper shows these values.

**Standard practice.** Plot measured frequencies with their errors at Gamma (P-16).

**Strongest reading.** The spheres mark calculated modes that were assigned to experiment; they are not the measured frequencies.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 7c,d; Fig. 5; Fig. 8
- **Would settle it:** Replotting Fig. 7 with the measured frequencies, and a table of measured and calculated values.
- **Summary:** The spheres sit on calculated branches at values that differ from the measured peaks by up to about 9 cm-1.

### D-02: Frequencies and symmetries match

**Claim (verbatim).** "The experimentally observed peak frequencies and vibrational symmetries match well with the calculated values." (Sec. 2.3, p. 21)

**Internal evidence.** Measured against calculated (Fig. 8): alpha 43/45, 55/52, 102/102, 117/120; beta 41/40, 56.7/53, 103/106, 119/128 cm-1. Differences reach 3.7 cm-1 (6.5 percent) and 9 cm-1 (8 percent). The Bg mode at 84 cm-1 compares with a sphere near 88-90.

**Literature.** Differences of this size are within what is commonly seen for semilocal DFT (recollection, not checked).

**Alternatives.** With many calculated modes a near partner exists for most peaks.

**Standard practice.** A table with symmetry labels for all calculated Raman modes (P-25).

**Strongest reading.** Agreement at the level of several per cent; 'match well' is fair only in that sense.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 5, 8
- **Would settle it:** A table of all calculated Gamma-point Ag and Bg frequencies.
- **Summary:** Agreement is within about 9 cm-1 for the four chosen modes, not the coincidence Fig. 7 suggests.

### D-03: DFT reproduces shift directions

**Claim (verbatim).** "Density functional theory calculations reproduce the direction of the observed phonon renormalizations" (Abstract)

**Internal evidence.** Fig. 8 pairs 45 to 40, 52 to 53, 102 to 106 and 120 to 128 cm-1: signs -, +, +, + as measured. Calculated sizes are -5, +1, +4, +8 against measured about -2, +1.7, +1, +2. The alpha cell has twice the atoms, so each beta mode has two alpha relatives; Fig. 7 places further alpha modes near 50 and 60 cm-1, and pairing 60 with 53 would reverse the sign for the 55 cm-1 mode (if the 60 cm-1 branch is Ag, which is not stated). No eigenvector overlap or other rule for pairing is given.

**Literature.** None.

**Alternatives.** A different pairing; lattice-parameter error of the relaxed cells, which is not reported; no stated spin-orbit coupling.

**Standard practice.** Match modes by eigenvector projection after folding (P-25, unverified judgement).

**Strongest reading.** For the pairs the authors chose, the signs agree. The abstract claim survives only in that form, so Major.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 8; Fig. 7c,d
- **Would settle it:** Eigenvector-overlap matching between the two cells, with spin-orbit coupling.
- **Summary:** The chosen mode pairs have the right signs, but the pairing is not justified and sizes differ up to about fivefold.

### D-04: Sensitivity to stacking-dependent forces

**Claim (verbatim).** "confirm their sensitivity to stacking-dependent force constants" (Abstract)

**Internal evidence.** Both phases have the same atoms and masses, so different calculated frequencies follow from different force constants at the two relaxed geometries.

**Literature.** None needed.

**Alternatives.** Differences also include relaxed lattice parameters, which belong to the same structural change.

**Standard practice.** No force constants are shown or compared, and spin-orbit coupling is not mentioned although it is large for Bi.

**Strongest reading.** The calculation shows sensitivity to the structure; it does not identify which force constants matter, and the abstract does not say it does.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 7, 8
- **Summary:** Identical atoms in two stackings give different calculated frequencies.

### D-05: Eigenvectors in the ac plane

**Claim (verbatim).** "This is consistent with the strong Raman response observed when the incident polarization is aligned along the a-axis." (Sec. 2.3, p. 23)

**Internal evidence.** In C2/m with all atoms on mirror sites, Ag eigenvectors lie in the ac plane by symmetry. Raman intensity depends on the derivative of the dielectric tensor, whose diagonal elements along both a and b are allowed for Ag; displacement direction does not set which is larger.

**Literature.** Standard group theory.

**Alternatives.** Not applicable.

**Standard practice.** Would need calculated Raman tensors.

**Strongest reading.** The eigenvectors lie in the ac plane; they do not by themselves account for the stronger response along a.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 8; Sec. 4
- **Would settle it:** Calculated Raman tensors.
- **Summary:** Zero b motion is required by Ag symmetry and does not explain the polarization response.

### D-06: Dynamical stability

**Check.** Fig. 7c,d shows no branches below zero, within the harmonic, 2x2x2-supercell treatment.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 7c,d
- **Summary:** No negative branches appear in Fig. 7.

### D-07: k-mesh and periodicity

**Check.** Sec. 4 gives b = 4.414 and 4.423 A and c = 19.84 and 10.48 A; the chains run along b. The meshes themselves fit the c difference.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Sec. 4, lattice parameters
- **Would settle it:** the item named above
- **Summary:** The text says chain direction, but the chain axis b is equal in the two phases; c differs.

### D-08: Cleavage energy value

**Claim (verbatim).** "For both α- and β-Bi4I4, the cleavage energy converges to approximately 0.27 J m-2" (Sec. 2.3, p. 22)

**Internal evidence.** Only the number is in the main text.

**Literature.** The comparison with graphite cites ref. [57], an In4Se3 study whose abstract was read and gives no graphite value [C-007].

**Alternatives.** Not applicable.

**Standard practice.** Give the curves and method.

**Strongest reading.** Cannot be judged without S8.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 22
- **Would settle it:** Supplementary Fig. S8.
- **Summary:** The evidence is in Supplementary Fig. S8.

### D-09: Cleavage energy excludes a binding change

**Claim (verbatim).** "the near-identical cleavage energies of the two phases rule out a significant change in inter-unit binding strength as the origin of the" (Sec. 2.3, p. 22)

**Internal evidence.** Cleavage energy is the integral of the force over separation; a phonon frequency depends on curvature at equilibrium. Shifts of 1-4 percent need force-constant changes of about 2-8 percent (since delta k/k = 2 delta omega/omega), which two decimals of 0.27 J m-2 do not bound.

**Literature.** None.

**Alternatives.** Changes of local inter-chain force constants at equal total binding.

**Standard practice.** Compare inter-chain force constants directly.

**Strongest reading.** The total separation energy is about the same; local coupling may still differ, as the paper itself argues on p. 23.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 22
- **Would settle it:** The interatomic force constants across the gap in both phases.
- **Summary:** Equal integrated separation energies do not bound changes in the force constants that set frequencies.

## Group D summary

- Verdicts: 2 Supported, 3 Partially Supported, 1 Unsupported, 2 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
