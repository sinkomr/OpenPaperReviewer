# Scrutiny, group A: Sample geometry, twist and strain

### A-01: STM/S of HTG at ∼1.7°

**Check.** Figs. 1-4 show STM and dI/dV data of supermoiré domains; the moiré period gives 1.74° (Fig. S2) and the two interface angles 1.74° and 1.61° (S3), consistent with ∼1.7°.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Abstract
- **Summary:** Shown directly by topographs, maps and spectra.

### A-02: Domain size ∼120 nm

**Check.** Fig. 1c labels sides near 120 nm and Fig. S2a 104, 122 and 123 nm. From the lattice vectors of S2.2 this review computes beat periods of about 104 nm for two of the three directions and 56 nm for the third difference vector, consistent in order of magnitude.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 2, Fig. 1c
- **Summary:** Sides read from two topographs agree with the quoted scale.

### A-03: Rigid overlay reproduces the triangle

**Claim (verbatim).** "a rigid overlay of two uniform moiré lattices reproduces both the size of the supermoiré triangle and the orientations of its three edges relative to the moiré lattice vectors" (p. 2, Fig. 1f)

**Internal evidence.** Fig. 1e and f show matching triangles. The quoted vectors give |a_b|/|a_t| = 1.072 and 1.070 and a relative rotation of 1.12°, so the beat period is about 8.4 nm / sqrt(0.071² + 0.0196²) ≈ 115 nm (calculation of this review), close to the observed sides.

**Literature.** Moiré beating is geometric; no outside source is needed.

**Alternatives.** The overlay uses vectors measured on the same image, so this is a consistency check of the geometry and not an independent prediction.

**Standard practice.** No uncertainty is given on size or angle. (P-12)

**Strongest reading.** The claim as written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1e,f; S2.2
- **Summary:** Beat geometry from the quoted vectors gives the observed scale.

### A-04: Interface twists 1.74° and 1.61°

**Claim (verbatim).** "The unique solution satisfying these limitations gives twist angles of 1.74◦ for the top–middle interface and 1.61◦ for the middle–bottom interface" (p. 3)

**Internal evidence.** This review reproduced both solutions of Table S1 from Eqs. S16-S21 (the model moiré vectors match the measured ones). Both give 1.737° and 1.614°.

**Literature.** The construction follows the standard strain modelling of [34] [C-005].

**Alternatives.** Scan-frame distortion: applying random symmetric distortions of 1% to the measured vectors moves the twists by about 0.013° (standard deviation); rescaling the frame to make the Fig. 2b atomic cell ideal gives 1.761° and 1.635°.

**Standard practice.** No uncertainty is stated; about ±0.02° follows from the tests above. (P-3, P-4, P-5)

**Strongest reading.** The claim as written, with an uncertainty of order ±0.02°.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: S3; review recalculation
- **Summary:** Both S3 solutions give these angles and they are insensitive to calibration at the 0.02° level.

### A-05: Layer strains

**Claim (verbatim).** "with uniaxial strains of approximately −0.10%, +0.05% and +0.05% in the top, middle and bottom layers, respectively" (p. 3)

**Internal evidence.** S3.6 finds two solutions with different strains (−0.049, +0.094, +0.091% and −0.102, +0.046, +0.049%). S3.7 prefers solution 2 because its predicted second atomic direction is 0.143° from the measured one against 0.191°. The 0.048° difference is about a third of the residual of the preferred solution. Measured |l2| in Eq. S14 is 0.2521 nm, 2.5% above a = 0.246 nm, while |l1| is 0.2460 nm, although p. 2 puts the calibration limit at a fraction of a percent.

**Literature.** p. 2 cites [34] for the degeneracy under a common strain.

**Alternatives.** Calibration or drift: shifting the single atomic direction used by ±0.15° (the size of the residual) changes the preferred-solution strains to (−0.09, 0.04, 0.02)% and (−0.11, 0.06, 0.08)%. At +0.15° the other S3 solution then matches the second direction better than the preferred one. Rescaling the frame so that the atomic cell is ideal gives (−0.12, −0.01, −0.05)% (calculations of this review).

**Standard practice.** An error budget for the strains is absent (P-4). (P-4, P-5)

**Strongest reading.** Heterostrain of order 0.1% is compatible with the moiré vectors; individual layer values and which solution applies are not fixed.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: S3.6, S3.7, Eq. S14
- **Would settle it:** Calibrate the scan frame on the atomic lattice in the same images as the moiré vectors and quote strain uncertainties.
- **Summary:** Order of magnitude holds; individual layer strains depend on calibration and a weak choice between two solutions.

### A-06: Effect of strain on bands

**Claim (verbatim).** "These small strain values are expected to marginally increase the flat-band width without affecting the topology of the band structure" (p. 3)

**Internal evidence.** No calculation with the measured strain is shown; the bulk model uses equal twists and no strain (S1.1).

**Literature.** [38] and [39] study heterostrain in twisted bilayers near 1° and find that sub-percent heterostrain changes flat-band spectra noticeably (splitting, larger band separation) [C-006][C-007]. Neither treats a helical trilayer near 1.7° or its Chern numbers.

**Alternatives.** The effect in this trilayer may be small at 0.1%, but nothing shown tests it.

**Standard practice.** A strained-domain band calculation with Chern numbers would be routine. (P-19)

**Strongest reading.** Small strain is not obviously large enough to close the remote gaps; the stated size of the effect and the unchanged topology are expectations.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3, S1.1; C-006; C-007
- **Would settle it:** Recompute the bands and Chern numbers with the measured strain and unequal twists.
- **Summary:** Rests on bilayer studies; no calculation for this trilayer.

### A-07: Origin of small, distorted domains

**Claim (verbatim).** "the reduced size and distortion of the supermoiré arise from a combination of an approximately 0.12◦ interface twist-angle mismatch and heterostrain" (p. 3)

**Internal evidence.** The 7% period ratio of the two moiré lattices implies the mismatch (0.07 × 1.7° ≈ 0.12°) independently of the strain solution, and the ideal equal-twist period (267 nm) is more than twice what is observed.

**Literature.** [34] reports strain-dependent supermoiré sizes [C-005].

**Alternatives.** Calibration cannot change a ratio of two periods measured in one frame.

**Standard practice.** Adequate. (P-4)

**Strongest reading.** The claim as written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: S2.2, S3; review recalculation
- **Summary:** A 7% moiré period ratio implies the mismatch and accounts for the domain size.

## Group A summary

- Verdicts: 5 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
