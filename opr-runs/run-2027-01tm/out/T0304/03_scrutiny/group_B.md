# Group B: STM

### B-01: Hexagonal array of clover motifs

**Check.** Fig. 3 shows the hexagonal array; FFT of Fig. 3a gives three wave vectors 60 degrees apart.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a, b
- **Summary:** Fig. 3 shows the hexagonal array; FFT of Fig. 3a gives three wave vectors 60 degrees apart.

### B-02: Motif assigned to Fe(DCA)3

**Claim (verbatim).** "We assign the clover-leaf motif to an Fe atom coordinated with three DCA molecules, as schematically depicted in Figure 1b." (Results, p. 8)

**Internal evidence.** The three-lobed appearance matches a trimer of DCA. The text does not point to a resolved Fe feature at the centre, and no simulated image is given. Fig. S5 shows the appearance changes strongly with tip condition.

**Literature.** Similar M(DCA)3 units are reported with Ni on NbSe2 [C-003].

**Alternatives.** Metal-free DCA trimer; Bi-coordinated trimer; twisted Fe2DCA3 imaged as symmetric lobes at these biases. None is tested.

**Standard practice.** Compare with simulated STM (P-7) and a chemical probe (P-9).

**Strongest reading.** The motif is consistent with three DCA molecules in a threefold arrangement, plausibly around Fe.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3b, 5; no simulated STM image; no chemical probe
- **Would settle it:** Simulated STM images of each DFT model at 1.0 and 1.8 V compared with data, and a core-level measurement.
- **Summary:** A threefold DCA arrangement fits the lobes; the central atom's identity and presence are not established.

### B-03: Sub-monolayer islands resolved at low temperature

**Check.** Fig. S4 shows an unresolved room-temperature image and a periodic low-temperature one; the Methods mention only room temperature.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S4
- **Summary:** Fig. S4 shows an unresolved room-temperature image and a periodic low-temperature one; the Methods mention only room temperature.

### B-04: 38 degree domains are phase B

**Claim (verbatim).** "approximately 38° corresponding to two domains of phase B (38.2°)" (Results, p. 9; Fig. 4a)

**Internal evidence.** Fig. 4a gives 38.1 degrees. Between equivalent hexagonal cells the predicted alternatives (modulo 60) are 13.2, 38.2 (B-B), 12.5 and 34.3 (A-B, the latter shown as 25.7 in Fig. 2b). In Fig. 4b the authors accept 10.2 against 13.2 or 12.5, so the angle error is at least 2-3 degrees.

**Literature.** None.

**Alternatives.** An A-B boundary at 34.3 degrees is not clearly excluded.

**Standard practice.** Quote angle uncertainty and drift correction (P-6).

**Strongest reading.** Fig. 4a is consistent with two phase-B domains.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a, b
- **Would settle it:** Drift-corrected angles with spread over several domain pairs.
- **Summary:** 38.1 degrees matches, but no uncertainty is given and the next-nearest possibility is only 3.8 degrees away.

### B-05: 10 degree pair is A-A or A-B

**Claim (verbatim).** "~10° corresponding either to two domains of phase A (13.2°) or to an interphase of A and B (12.5°)" (Results, p. 9; Fig. 4b)

**Internal evidence.** The paper states the two phases cannot be told apart in this image. No image is identified unambiguously as phase A.

**Literature.** None.

**Alternatives.** Drift or a different boundary.

**Standard practice.** Uncertainty (P-6).

**Strongest reading.** The image may contain phase A.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b
- **Would settle it:** A large single-domain phase-A image with calibrated lattice constant.
- **Summary:** 10.2 degrees differs from both predictions by 2.3-3.0 degrees with no stated error, so the assignment is tentative.

### B-06: Both phases share the Fe(DCA)3 motif

**Claim (verbatim).** "both phases A and B have similar clover-leaf motifs, featuring three-fold-coordinated Fe with three DCA molecules" (Results, p. 9)

**Internal evidence.** The only candidate phase-A image (Fig. 4b) is stated to be either A-A or A-B. STM was done on a mixed sample, and its 1.81 against 1.90 nm difference is within STM accuracy, as the paper says.

**Literature.** None.

**Alternatives.** The image could show one phase only; A-01 alternatives apply.

**Standard practice.** Independent identification of each phase (P-14).

**Strongest reading.** Similar three-lobed motifs are seen on a sample that LEED shows contains both phases.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-02
- **Basis:** paper: Fig. 4b caption: A-A or A-B undecided
- **Would settle it:** STM of a phase-A-majority area (as in Fig. 2c) alongside a phase-B-only sample, plus chemical analysis.
- **Summary:** Phase A is never imaged unambiguously, and Fe coordination is not shown for either phase.

### B-07: Phase B looks symmetric in all images

**Claim (verbatim).** "all STM images show phase B to be highly symmetric, which contradicts the twisted motif found in calculations" (Results, p. 13)

**Internal evidence.** Fig. 3b shows near-symmetric lobes, with visible scan-line noise. Symmetry is judged by eye against a ball model (Fig. 5d), not against a simulated image.

**Literature.** STM maps local density of states, not atomic positions [C-014].

**Alternatives.** At 1-1.8 V the contrast of a twisted network could look more symmetric than the ball model.

**Standard practice.** Tersoff-Hamann simulation (P-7).

**Strongest reading.** The images shown have no obvious chiral twist.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 3b, 5d; no simulated STM
- **Would settle it:** Simulated STM of the twisted MHK model.
- **Summary:** Images look threefold symmetric, but how the twisted model would look in STM is not calculated.

### B-08: No interwoven structure in most images

**Claim (verbatim).** "the MHK lattice is expected to have not only a larger unit cell size but also an interwoven structure (as seen in our results from Au(111) in Figure S6 in the Supporting Information), which is absent in the majority of our STM images" (Results, p. 13)

**Internal evidence.** 'Majority' sits against 'all STM images show phase B to be highly symmetric' in the same paragraph. The Au(111) comparison is the untwisted network.

**Literature.** None.

**Alternatives.** Minority images could be the twisted or planar MHK in small domains.

**Standard practice.** Report exceptions (P-13).

**Strongest reading.** The typical image does not look like the Au(111) network.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 13; Fig. S6
- **Would settle it:** Show the minority images and say what they contain.
- **Summary:** Only a majority is said to lack the structure, and the other images are not shown or explained.

### B-09: Motif orientations differ from Au(111) MHK

**Claim (verbatim).** "the angle between the individual clover motifs (marked by triangles) is different for the MHK structure on Au(111) and Phase B on Bi2Se3" (SI Section 6; Fig. S7)

**Internal evidence.** Fig. S7 marks shapes rather than measured angles; the Au(111) crop is pixelated and streaked, and no triangles are visible although the text mentions them.

**Literature.** None.

**Alternatives.** Twisted MHK, the candidate that fits the B cell, is not compared.

**Standard practice.** Quantify (P-6).

**Strongest reading.** Bi2Se3 data differ in appearance from planar MHK on Au(111).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S7
- **Would settle it:** A quantitative angle for both images, and the same comparison against the twisted model.
- **Summary:** The comparison is with the planar network only, using a low-resolution Au(111) crop and no numbers.

## Group B summary

- Verdicts: 2 Supported, 7 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02, B-06, B-07
- Registry changes made in this phase: none
