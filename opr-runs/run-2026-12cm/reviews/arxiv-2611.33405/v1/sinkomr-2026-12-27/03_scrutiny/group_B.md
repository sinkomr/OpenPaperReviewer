# Group B: Atomic-resolution STEM

### B-01: Opposite out-of-plane asymmetry after Program and Erase

**Claim (verbatim).** "In the out-of-plane direction, the two In–SeC separations in a QL differed by 6.0 ± 0.9 pm after Program and by 4.8 ± 1.2 pm after Erase, with opposite signs" (Results p.5; Supp. Figs. 5, 6)

**Internal evidence.** The histogram means reproduce the values: Program 2.01 − 1.95 Å = 6 pm, Erase 1.98 − 2.03 Å = −5 pm. The quoted errors are standard errors over sequences within one image per state. The outer bonds, which a central-Se shift need not split, also differ (Se1–In1 vs In2–Se2: −3 pm Program, +2 pm Erase).

**Literature.** Sub-picometre precision is reported for registered image series [22, 23]; those sources were not opened, and precision is not accuracy.

**Alternatives.** Specimen mistilt, which differs between two separately prepared lamellae, residual scan distortion, probe aberration and bias in the residual-image fitting of Se next to In can each shift column centres by picometres. The simulated reference is an ideal, untilted crystal and tests none of these. No unpoled region and no repeat image is shown.

**Standard practice.** Picometre offsets are normally checked with a region expected to be nonpolar, repeat images and a tilt estimate (P-13). The poling voltage, duration and device are not stated.

**Strongest reading.** In the two images analysed, the mean In–SeC separations differ by about 5 pm with opposite sign.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Supp. Figs. 5, 6; Methods p.21–23
- **Would settle it:** The same lamella (in situ biasing), or several lamellae per state plus unpoled ones, analysed blind, with tilt series or tilt-resolved simulation.
- **Summary:** Values reproduce, but errors are within-image only and systematics are untested.

### B-02: The offsets exceed measurement error

**Claim (verbatim).** "averaged over more than 200 QLs, the displacements measured here have standard errors of only 0.4–0.6 pm, and the 5.4 pm difference between the two states lies well outside the measurement error" (Results p.5)

**Internal evidence.** The arithmetic is right (3.0 − (−2.4) = 5.4 pm). A standard error over ~200 sequences of one image measures within-image scatter only. The number of independent units per state is one lamella.

**Literature.** No source opened shows that within-image standard error bounds the between-specimen systematic error.

**Alternatives.** Any offset common to a whole image (tilt, distortion, aberration) does not average down with the number of columns.

**Standard practice.** The uncertainty of a between-specimen comparison normally includes specimen-to-specimen and image-to-image scatter (P-9).

**Strongest reading.** The difference is large compared with the within-image statistical error.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** B-01
- **Basis:** paper: p.5, Methods p.22–23
- **Would settle it:** Scatter of the mean offset over repeated images and several lamellae.
- **Summary:** Within-image standard error is not the measurement error.

### B-03: Uniformly aligned displacement vector maps

**Claim (verbatim).** "show the vectors aligned in one direction after Program and in the opposite direction after Erase, uniformly across the imaged region of ≈8.6 × 8.6 nm2" (Results p.5; Fig. 1e)

**Internal evidence.** Fig. 1e draws opposite arrows for Erase and Program in both components. For in-plane, Supp. Figs. 7 and 8 give In1–SeC − SeC–In2 = 1.23 − 1.05 Å (Program, offset +9 pm) and 1.18 − 1.16 Å (Erase, +1 pm): the same sign, or zero. Out of plane the means do reverse (+3.0, −2.4 pm), but the per-sequence standard deviation of the offset (standard error × √N) is about 6 pm and 9 pm, so only about 70% and 61% of sequences should share the mean sign, against every drawn arrow. The arrow length L = Lmin + (Lmax − Lmin)tanh(|u|/u0) gives a zero displacement a 1.8 Å arrow, two thirds of the maximum.

**Literature.** None needed.

**Alternatives.** The arrows may be spatial averages, or have a sign assigned per layer; neither is stated. A mirrored lamella would flip the lab direction, but both images show the same column slant.

**Standard practice.** Vector maps normally show each measured vector, including small and reversed ones, with length proportional to magnitude (P-5).

**Strongest reading.** The mean out-of-plane offset has opposite sign in the two images. The maps do not show a measured in-plane reversal or per-cell uniformity.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1e; Supp. Figs. 5–8; p.5
- **Would settle it:** The per-sequence vectors with true lengths and the code that drew Fig. 1e.
- **Summary:** Supp. Figs. 5–8 give no in-plane reversal and much larger scatter than Fig. 1e shows.

### B-04: Scan distortion cannot produce the sign change

**Claim (verbatim).** "Because each component was measured from an image whose fast-scan direction was parallel to it, and because the two states were imaged in independent lamellae, scan distortion cannot account for the opposite signs." (Results p.5)

**Internal evidence.** Measuring along the fast axis reduces slow-scan drift errors. It does not remove fast-axis nonlinearity or flyback distortion, and independent lamellae make other errors (tilt) independent too, so they can have either sign.

**Literature.** [69], [70] were not opened.

**Alternatives.** Mistilt and random residual distortion can give opposite signs by chance with one image per state.

**Standard practice.** Orthogonal-scan correction or repeat acquisitions would bound the residual.

**Strongest reading.** The chosen geometry suppresses the largest scan-distortion term.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Methods p.22
- **Would settle it:** Repeat images with reversed and rotated scan on the same area.
- **Summary:** Fast-scan geometry suppresses but does not exclude image artefacts.

### B-05: In-plane difference explained by variants

**Claim (verbatim).** "In-plane, the Program lamella shows a SeC offset of ≈9 pm whereas the Erase lamella shows ≈1 pm (Supplementary Figures 7 and 8), which is consistent with the two lamellae sampling different in-plane variants of the polar structure." (Results p.5)

**Internal evidence.** The offsets reproduce from the histograms. No variant assignment or predicted projection for each variant is given, and the two numbers have the same sign where Fig. 1b predicts reversal.

**Literature.** None cited.

**Alternatives.** No in-plane switching at all, or a lamella-dependent artefact of the size of the Erase–Program difference (8 pm), which exceeds the out-of-plane signal.

**Standard practice.** A variant explanation is normally tested by imaging a second zone axis or the same area before and after switching.

**Strongest reading.** The two lamellae have different in-plane offsets.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Supp. Figs. 7, 8
- **Would settle it:** Predicted projected offsets for all Cm variants and two zone axes on one switched region.
- **Summary:** An assumed variant change is offered where reversal was not observed.

## Group B summary

- Verdicts: 0 Supported, 2 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-03, B-05
- Registry changes made in this phase: none
