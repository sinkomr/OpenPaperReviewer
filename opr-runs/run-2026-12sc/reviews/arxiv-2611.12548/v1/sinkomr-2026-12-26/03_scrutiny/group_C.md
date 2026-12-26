# Group C: Competing orders at f = 1/4

### C-01: 4×4 and 2×4 orders coexist

**Claim (verbatim).** "At f = 1/4, two structurally distinct vortex orders with 4×4 and 2×4 unit cells coexist"

**Internal evidence.** Both motifs are visible in Fig. S6(a), (c), (d) as well as in the image duplicated in Fig. 2(d) and S6(b). Exact-match windows I read from the images make up 0.25-0.31 (2×4) and 0.18-0.29 (4×4) of each.

**Literature.** Vu et al. [C-007] report ordered regions with walls at 1/4 in arrays, without identifying two motifs in the abstract.

**Alternatives.** Chance: a random 4-in-16 window matches the 4×4 set with probability 0.009 and the 2×4 set with 0.004, far below the observed fractions.

**Standard practice.** Images from one device only, once A-07 is taken into account (P-6).

**Strongest reading.** As written, for at least one device.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 2d, 2h, S6a, c, d
- **Summary:** Both motifs appear in several images and in S(q).

### C-02: Area fractions 33, 26, 41 %

**Claim (verbatim).** "Quantitative analysis of multiple images yields average ordered-area fractions of 33±4% and 26±3% for the 2×4 and 4×4 configurations, respectively, with the remaining 41 ± 2% classified as disordered or ambiguous"

**Internal evidence.** The analysis lists Fig. 2(d) and S6(a)-(d), which hold four distinct scans, not five (A-07). Whether ± is a standard deviation or a standard error is not stated. My re-reading of the images gives 0.28 and 0.22 on pooled windows, lower than quoted but of the same order; my occupancy extraction is approximate.

**Literature.** Not applicable.

**Alternatives.** The fractions depend on the window size (4×4) and describe exact local matches, not domain areas.

**Standard practice.** Number of independent images and the uncertainty definition (P-2, P-5).

**Strongest reading.** The two motifs occupy comparable fractions, roughly a quarter to a third each, in device S1.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. S8, Fig. 2d, Fig. S6b
- **Would settle it:** Fractions recomputed over distinct scans, with per-image values.
- **Summary:** One scan is counted twice and the meaning of ± is not given.

### C-03: Fractions insensitive to criteria

**Claim (verbatim).** "The reported fractions are not sensitive to the specific classification criteria: varying the minimum-correlation threshold and the required difference between the two correlation scores over a reasonable range produces only minor changes"

**Internal evidence.** Enumerating all 65,536 binary 4×4 windows against the two template sets, W takes no value between 0.856 and 1, so every threshold from 0.86 to 1.0 selects exactly the 16 perfect 4×4 and 8 perfect 2×4 windows, whatever the margin from 0 to 0.3. On the images, lowering the threshold to 0.83 moves my pooled fractions from 0.28/0.22 to 0.33/0.28.

**Literature.** Not applicable.

**Alternatives.** Not applicable.

**Standard practice.** The range of thresholds tried and the resulting values should be given (P-4).

**Strongest reading.** The fractions are exact-match fractions and are unchanged for thresholds from 0.86 to 1.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. S8, Eq. S4
- **Would settle it:** A table of fractions against threshold down to 0.7.
- **Summary:** Above 0.86 the invariance is arithmetic; below it the fractions shift more than the quoted ±.

### C-04: Equal XY energies

**Check.** Relaxing both patterns gives -1.36603 EJ per site, equal to -(1+√3)/2. The attribution of this degeneracy to earlier work [C-004] could not be checked beyond the abstract.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. S9
- **Summary:** Reproduced independently to five digits.

### C-05: Neither motif strongly favoured

**Check.** Both the quoted and my re-read fractions are comparable for 2×4 against 4×4. Within 2×4, one of the two rotations supplies nearly all matches (see C-06), which the paper does not report.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. S8
- **Summary:** The two motifs' fractions differ by a few points only.

### C-06: Anisotropy could favour 2×4

**Check.** With EJ(1±0.05) I find one 2×4 orientation at -1.3776, the other at -1.3564 and 4×4 at -1.3685 EJ per site. In the S6 and Fig. 2(d) images exact 2×4 windows are 0.24-0.29 in one orientation and 0.005-0.02 in the other, as one anisotropy would produce; reporting this would test the proposal.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. S9
- **Summary:** Reproduced; the images' one-sided 2×4 orientation fits it.

### C-07: S(q) shows both wavevector sets

**Check.** Fig. 2(h) has strong peaks at (±1,±1/2), shared by both motifs, and weaker broad weight near (0,±1), particular to 2×4, and near (±1/2,±1), particular to 4×4.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2h, Fig. S8
- **Summary:** Weight appears at positions particular to each motif.

## Group C summary

- Verdicts: 5 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01
- Registry changes made in this phase: none
