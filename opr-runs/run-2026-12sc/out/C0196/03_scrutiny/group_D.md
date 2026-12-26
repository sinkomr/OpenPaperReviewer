# Group D: Magnetic field

### D-01: Lobe spacing is about three times that of the full area

**Claim (verbatim).** "No Fraunhofer periodicity corresponding to the full lithographic area of the device is observed, indicating that the device does not behave as a single two-terminal weak link from source to drain." (Sec. II.2, p. 4)

**Check.** Φ0/(3 µm × 6 µm) = 0.115 mT; the first nodes are at about 0.35 mT.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4a
- **Summary:** Lobe spacing is about three times that of the full area.

### D-02: The contours coincide; Fig. 1 shows the drain-side region switching at

**Claim (verbatim).** "reveals a zero-resistance contour that coincides with the zero-resistance region observed in the four-probe internal voltage, indicating that global switching is constrained by the central region of the device." (Sec. II.2, pp. 4–5)

**Check.** The white regions of Fig. 4a and 4c match. At zero field, however, V34 also leaves zero at that current (Fig. 1f), so the coincidence does not single out the central region. That V23 carries most of the first voltage (15 of 18 µV at 0.55 µA) does not show which region limits the current, since both switch together. No V34 field map is shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1d,f; Fig. 4a,c
- **Would settle it:** Show dV34/dI14 against field.
- **Summary:** The contours coincide; Fig. 1 shows the drain-side region switching at the same current.

### D-03: The negative band tracks the dV12 switching ridge

**Claim (verbatim).** "the onset and evolution of the negative differential longitudinal resistance closely follow the switching of the region near the source electrode." (Sec. II.2, p. 5)

**Check.** The negative band of Fig. 4c follows the ridge of Fig. 4b over the central lobe and the side lobes, and at zero field the onsets agree (A-05).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4b,c; Fig. 1c,e
- **Summary:** The negative band tracks the dV12 switching ridge.

### D-04: Negative signal disappears near ±0.35 mT

**Claim (verbatim).** "the NDLR vanishes at the Fraunhofer node, where the supercurrent of the region near the source and drain is suppressed." (Sec. II.2, p. 5)

**Check.** Colour reading of Fig. 4c shows the dV23 minimum going to zero within one colour step near ±0.3–0.37 mT, and weaker near ±0.7 mT. The nodes of Fig. 4b are offset by about +0.05 mT from symmetry, which is not discussed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b,c
- **Summary:** Negative signal disappears near ±0.35 mT.

### D-05: At a node all supercurrents are suppressed, so it does not test the ne

**Claim (verbatim).** "This further supports that supercurrent-carrying channels between multiple pairs of terminals are required for the NDLR to appear" (Sec. II.2, p. 5)

**Check.** At the node the switching currents of every region shown are small. Vanishing NDLR there shows that supercurrent is needed, not that several pairs are.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a–c
- **Would settle it:** A configuration that suppresses one coupling while keeping the others.
- **Summary:** At a node all supercurrents are suppressed, so it does not test the need for several pairs.

### D-06: Consistent with the node spacing of the 1–2 map

**Claim (verbatim).** "Mode 1 (Ic,1 (B)) exhibits a conventional sinc-like Fraunhofer dependence with a periodicity corresponding to an effective area of 5.9 µm2 , matching that observed independently in the 1 − 2 measurement." (Sec. II.2, p. 5)

**Check.** Φ0/5.9 µm² = 0.35 mT, the node of mode 1 in Fig. 4e. The nodes in Fig. 4b lie near −0.31 and +0.44 mT, a half spacing of 0.37 mT (area about 5.5 µm²). No uncertainty is given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b,e
- **Summary:** Consistent with the node spacing of the 1–2 map.

### D-07: A single Gaussian fits the data as well; the weight of mode 1 is not c

**Claim (verbatim).** "with w1 = 0.2 and w2 = 0.8, indicating that the inner/global switching boundary is dominated by the Gaussian-like mode 2, with a smaller but finite contribution from mode 1." (Sec. II.2, p. 5)

**Check.** Data points were read from the vector plot of Fig. 4e. Over |B| < 0.34 mT: the plotted two-component curve has rms residual 0.025; one Gaussian alone (σ = 0.121 mT) 0.026; sinc plus Gaussian with σ refitted gives 0.026, 0.020, 0.012 and 0.020 for w1 = 0, 0.2, 0.4, 0.5. So w1 from 0 to 0.5 all describe the data to 3 % or better, and the preferred value depends on the form assumed. The fit's side lobes (up to 0.04) are absent from the data, which are zero there. Gaussian width and fit method are not stated. P-9.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4e
- **Would settle it:** State the forms, width and criterion with confidence intervals; test a single-component model.
- **Summary:** A single Gaussian fits the data as well; the weight of mode 1 is not constrained.

### D-08: Chiodi et al. report and model Gaussian-like decay in long narrow SNS 

**Claim (verbatim).** "Such a response can arise from ensemble averaging over long Andreev trajectories that traverse the interior of the junction and enclose a distribution of magnetic areas" (Sec. II.2, p. 5)

**Check.** Worded as a possibility. The source concerns diffusive Au wires with a narrow aspect ratio [C-003]; this device (6 µm × 3 µm, near-ballistic) differs.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-003
- **Summary:** Chiodi et al. report and model Gaussian-like decay in long narrow SNS wires.

### D-09: Two switching boundaries with different shapes are shown; two areas ar

**Claim (verbatim).** "The magnetic-field dependence further reveals multiple interference modes with distinct effective areas, consistent with spatially nonuniform and nonlocal supercurrent flow." (Sec. III, p. 6)

**Check.** The source-side and inner boundaries differ in shape, which supports spatially different supercurrent paths. Both have their first node near 0.35 mT. The second component is a Gaussian with no period, and the decomposition is not identified (D-07). "Distinct effective areas" is therefore not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b,c,e
- **Would settle it:** Fourier or inverse-interference analysis of each boundary over a wider field range.
- **Summary:** Two switching boundaries with different shapes are shown; two areas are not.

### D-10: V34 is not zero above the first switching current

**Claim (verbatim).** "In contrast, V12 and V34 remain zero, indicating that the 1−2 and 3−4 regions remain locally phase locked." (Sec. II.2, p. 5)

**Check.** The sentence refers to the interval between first switching and the 1–2 boundary. V12 is near zero there; V34 is 2–8 µV (Fig. 1f). The explanation of why mode 2 is absent from the 1–2 boundary may survive for 1–2 alone.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1f
- **Would settle it:** Field maps of V34 next to those of V12.
- **Summary:** V34 is not zero above the first switching current.

## Group D summary

- Verdicts: 5 Supported, 2 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-07
- Registry changes made in this phase: none
