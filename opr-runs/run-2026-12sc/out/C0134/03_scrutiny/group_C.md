# Phase 3: Group C, Angular dependence and hole ratio

### C-01: Angular dependence imaged

**Claim (verbatim).** "The integrated Ni intensity exhibits a pronounced angular dependence, with similar values along z and along x and a minimum near 45° ." (p. 2; title)

**Internal evidence.** Fig. S2 shows a clear peak near θ = 0–20° and 70–90° and little or none at 38–48°. In this review's digitised refit the near-x summed area is comparable to or larger than the near-z area whether or not the width is free.

**Literature.** [27] establishes s-NIXS as a direct image of the empty 3d density [C-001].

**Alternatives.** Sample-volume and absorption changes are removed by the La normalisation (B-01).

**Standard practice.** Only one scattering plane is measured; that suffices for the two-lobe pattern (P-13 is optional here).

**Strongest reading.** As written, with "similar" read loosely: the model with a direction-dependent width favours more intensity along x (see C-02).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 3, S2; C-001
- **Summary:** Two lobes and a deep minimum are visible in the spectra under any line-shape choice.

### C-02: Equality of z and x intensities

**Claim (verbatim).** "The fitted intensity contrast, I(z)/I(x) = 0.95 ± 0.05, is substantially larger than the value of 0.73 expected for a hole occupancy ratio hz2 /hx2 −y2 = 2/3." (p. 2)

**Internal evidence.** 4r/(r+3) gives 0.954 for r = 0.939 and 0.727 for 2/3 (recomputed). The raw grouped values quoted (0.45 at 5°, 0.45 at 81°) are not equidistant from the two axes, and the θ labels include the fitted offset; the point at 88° is 0.54 ± 0.05.

**Literature.** None needed.

**Alternatives.** Line shape, as in B-03: with direction-dependent widths and no added baseline the implied ratio is 0.80–0.85, a contrast of 0.84–0.88, still above 0.73. With a baseline it can be lower but is poorly constrained.

**Standard practice.** P-24.

**Strongest reading.** With one Gaussian shape for all directions, I(z)/I(x) = 0.95 ± 0.05.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 2, Fig. 3; C-002
- **Would settle it:** The refit of B-03.
- **Summary:** Holds under a common line shape; a direction-dependent width lowers the contrast.

### C-03: No t2g holes

**Check.** SM 5: At/Az = −0.03 ± 0.06, χ²r 1.13, ratio 0.938 ± 0.062. The wording "no evidence" matches the result; it inherits the line-shape model of B-03.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: SM 5
- **Summary:** At = −0.03 ± 0.07 and the ratio is unchanged.

### C-04: Hole ratio

**Claim (verbatim).** "hz2 /hx2 −y2 = 0.94 ± 0.06 (stat) +0.08 −0.01 (syst)." (Eq. (2); abstract)

**Internal evidence.** Az/Ax = 1.19/1.27 = 0.937; with correlation −0.25 the propagated uncertainty is 0.061 (both recomputed). Symmetrised fit 0.935 ± 0.056. Fourteen variants span 0.932–1.020 (Table S2). This review's digitised refit with the common shape gives 0.940 ± 0.055, so the arithmetic is sound.

**Reanalysis (calculation on digitised data).** Letting the width follow the dx2−y2 share between the near-z and near-x widths gives 0.84 ± 0.05 (no added baseline; 0.80–0.85 across groupings, windows and leave-one-out; 0.83 in a global two-component fit). With a constant baseline the value runs from 0.43 to 0.82 with window and grouping, while a common width then gives 1.0 or more: baseline variants do not fix the ratio.

**Literature.** [28] finds different M1 energies for the two eg components in La2NiO4 [C-002]; [27] extracts integrated intensities and needs no line-shape model [C-001].

**Alternatives.** Unsubtracted isotropic La signal is limited by the dxz test. Twin imbalance (A-04) is probably small. A direction-dependent Ni line shape is not excluded.

**Standard practice.** The systematic budget lacks the direction dependence of the line shape (P-4, P-24). The exclusions (13 of 36 scans) are disclosed, and the variants listed change little.

**Strongest reading.** If the Ni M1 peak has the same position and width for all q directions, hz2/hx2−y2 = 0.94 ± 0.06 (+0.08/−0.01).

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eq. (2), SM 3, Table S2, Fig. S2; C-001; C-002
- **Would settle it:** Raw-spectrum refit with direction-dependent line shape, or window integration.
- **Summary:** Reproducible under one common line shape; the uncertainty omits direction dependence of that shape.

### C-05: Above the filled-bonding value

**Claim (verbatim).** "thus significantly above the expected value of 2/3 for a filled dz2 orbitals models" (abstract; summary)

**Internal evidence.** (0.939 − 0.667)/0.061 = 4.5 (paper: 4.4); χ² rises from 21.7 to 53.0 for one parameter. All Table S2 variants exceed 2/3.

**Literature.** 2/3 follows from one dz2 and 1.5 dx2−y2 holes; recomputed.

**Alternatives.** Direction-dependent width (B-03): 0.84 ± 0.05 without an added baseline, still 3.6σ above 2/3 by the fit error (which omits the width uncertainty). With a baseline some fits reach or cross 2/3 (0.78 ± 0.06, 0.67 ± 0.06, lower for short windows), but these are poorly constrained.

**Standard practice.** P-11, P-24.

**Strongest reading.** The data lie above 2/3 with a common line shape and, without an added baseline, with direction-dependent widths too; the quoted 4.4σ is not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 3, Table S2; C-002
- **Would settle it:** As C-04.
- **Summary:** The 4.4σ assumes a common line shape; direction-dependent fits lower the ratio and leave the significance uncertain.

### C-06: Offset agrees with diffraction

**Check.** (7.7 − 6.6)/1.0 = 1.1. Fixing θc at 6.6° gives 0.977 ± 0.068 (Table S2).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 2, Table S2
- **Summary:** 7.7 ± 1.0° against 6.6° is a 1.1σ difference.

## Group C summary

- Verdicts: 3 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-04
- Registry changes made in this phase: none
