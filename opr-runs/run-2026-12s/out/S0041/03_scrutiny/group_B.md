# Group B: Dataset and experimental setup

### B-01: Size and extent of the series

**Claim (verbatim).** "The end-to-end test comprises 1288 detector frames collected at the Advanced Photon Source with wavelength λ = 0.3066 Å. The series spans 22 pressures from 3.5 to 50.7 GPa and 56 spatial positions in the sample chamber." (Sec. 3.1, p. 6)

**Internal evidence.** The wavelength corresponds to 12.398/0.3066 = 40.4 keV, ordinary for a synchrotron high-pressure experiment. The frame count and the stated grid do not agree: 22 pressures × 56 positions = 1232, not 1288, and 1288 = 23 × 56. Fig. 3 (p. 7), described as a "28-frame subset" of the experiment, has patterns at 1.0 and 1.5 GPa, below the stated 3.5 GPa minimum; 28 frames at eight pressures is also not 56 positions. Whether the Fig. 3 subset belongs to the 1288 frames is not stated. Beamline, detector, beam size and calibrant are not given.

**Literature.** Not applicable.

**Alternatives.** The grid may be incomplete (some pressure steps measured at fewer positions) and the 1.0–1.5 GPa frames may be a separate loading or a pressure-increase sequence not counted in the 3.5–50.7 GPa figure. Either would be a one-sentence clarification.

**Standard practice.** One consistent description of the data set (P-16, P-17).

**Strongest reading.** 1288 frames at λ = 0.3066 Å, from about 3.5 to 50.7 GPa, with a pressure grid that does not reconcile with the numbers given and a low-pressure subset outside the stated range.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.1 p. 6; Fig. 3 p. 7
- **Would settle it:** A table of frames by pressure and position, stating which frames Fig. 3 uses.
- **Summary:** Frame count and wavelength are stated, but 22 × 56 ≠ 1288 and Fig. 3 pressures lie below the stated range.

### B-02: Ruby pressure as frame metadata

**Check.** Ruby fluorescence is the standard gauge and carrying it as frame metadata is plain description. The ruby scale and its uncertainty are not named (see P-23; the community-recommended scale is Ruby2020 [C-002]), which matters for E-01 but not for this statement as written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Ruby pressure was used as metadata, as stated; the scale is unnamed.

### B-03: Fraction of frames with sample diffraction

**Claim (verbatim).** "The present count is approximately 48 of 1288 frames, or about 4%." (Sec. 3.1, p. 6; Abstract p. 1)

**Internal evidence.** 48/1288 = 3.7%, so "about 4%" is arithmetically right. What counts as "detectable UOTe diffraction", who counted (the manual analysis or SeriesXRD), and which frames these are, are not stated. The phrase "present count" suggests the value was updated, but no earlier count is given. The 28-frame subset in Fig. 3 is the only place sample-bearing frames are shown.

**Literature.** Not applicable.

**Alternatives.** If the count is taken from the automated output, the agreement claim in C-02 is circular; if from the manual analysis, it should be compared with the automated count.

**Standard practice.** A detection fraction needs its criterion and a list (P-3, P-21).

**Strongest reading.** A small fraction (a few percent) of the frames is described as sample-bearing; the criterion and the 48 frames are not given.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.1 p. 6
- **Would settle it:** The list of the 48 frame identifiers with the criterion, stating which analysis produced it.
- **Summary:** The ratio is right; the criterion, source and frames are not given.

### B-04: Thinness of the sample relative to the path

**Check.** The stated path is 2 × ~2 mm diamond plus ~10 µm medium ≈ 4.0 mm, against 30 nm of sample: 4.0×10⁻³ m / 3×10⁻⁸ m ≈ 1.3×10⁵, five orders of magnitude. The conclusion "orders of magnitude thinner" does not depend on the 30 nm figure to better than a factor of 10, so the missing thickness method does not matter here. Intensity of the sample peaks relative to the cell scattering is not quantified.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** About 4 mm of path against 30 nm of sample is a ratio near 10⁵.

## Group B summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-03
- Registry changes made in this phase: none
