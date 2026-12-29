# Group F: Substrate effects (STM, DFT)

### F-01: The values are as read

**Claim (verbatim).** "The apparent step heights range from ~0.3 nm for 1L, ~0.4 nm for 2L, and approach the expected ~0.5 nm for thicker regions" (p. 20)

**Internal evidence.** Histogram peak separations read 0.53-0.54 nm for thick terraces.

**Literature.** Experimental c = 5.897 A, as quoted in [C-011].

**Alternatives.** z-piezo calibration (9% low).

**Standard practice.** P-3.

**Strongest reading.** Thick-terrace steps are about 0.54 nm, about 9% below the bulk spacing.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-011
- **Would settle it:** State the bulk spacing and the z calibration.
- **Summary:** The values are as read, but the expected bulk layer spacing is 0.59 nm, not 0.5 nm.

### F-02: Fig. 4c

**Check.** Figs. 4c,d and S12c show the same motif. All are FFT-enhanced, which favours periodic features.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 4c,d show the same hexagonal motif as the bulk image; the images are FFT-enhanced.

### F-03: Rows are visible in the one published image

**Check.** Visible in Fig. 4e over one area. Rotated-scan and second-tip checks are not shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Summary:** Rows are visible in the one published image; reproducibility with another tip or area is not shown.

### F-04: Graphene is a plausible cause, but not shown to be the most likely one

**Claim (verbatim).** "This modification is most likely induced by the interaction between the 1L 1T-TaS2 and the underlying graphene" (p. 22)

**Internal evidence.** Fig. 4e is compared with the free-standing model (Fig. S12a,b) and with thicker regions (Fig. 4c,d), and DFT with graphene (p. 23, Fig. 4f,g) predicts a distorted, stripe-like pattern. That supports graphene as a possible cause. Fig. 4e is at 78 K and 0.9 V; the conditions of Fig. 4c,d are not stated, and the only other stated STM condition is room temperature, 0.3 V (Fig. 3a). Bias and temperature both change STM contrast in this CDW system.

**Literature.** Refs. 37 and 50 study graphene on bulk TaS2 [C-005, C-006].

**Alternatives.** Bias-dependent LDOS; tip asymmetry; strain from STM thinning; leftover oxygen substitution (the area was oxidized and then scraped).

**Standard practice.** P-6, P-20.

**Strongest reading.** Graphene is a plausible cause of the row contrast, supported by a calculation for one stacking registry; it is not shown to be more likely than the measurement and residue explanations.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c-g; Fig. S12a,b; Methods p. 31
- **Would settle it:** 1L and 3L imaged in the same session at the same temperature, bias and tip, at several biases and scan angles.
- **Summary:** DFT makes graphene a plausible cause, but images are not at stated matched conditions and tip, strain and residue are not tested.

### F-05: A calculated result as stated

**Check.** Reported DFT energies. 9.2 meV per cell of 89 atoms is about 0.1 meV per atom, comparable to method choices, and the commensurate cell fixes the twist angle and strains graphene 1.4%.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A calculated result as stated; the margins are tiny and only one twist angle is computed.

### F-06: Fig. 4g is a map of sulfur heights

**Claim (verbatim).** "The close correspondence between the experimental STM contrast (Figure 4e) and the DFT-calculated sulfur displacement pattern (Figure 4g) supports the interpretation of substrate-induced modifications" (p. 23)

**Internal evidence.** Fig. 4g encodes calculated S z-displacements. The calculation without graphene gives the usual Star of David (Fig. S12a,b), so the calculated distortion with graphene is a real model prediction. The same height-map method without graphene matches the bulk STM image well (SI, Fig. S12b,c), which favours the authors' use of it. But p. 22 says the 1L image as a whole closely resembles that free-standing pattern apart from the rows, while p. 23 says the graphene model replaces the Star of David with a different motif. The two maps are not compared quantitatively against Fig. 4e.

**Literature.** STM current follows the surface LDOS at the tip position, not atomic heights alone [C-009].

**Alternatives.** Electronic (LDOS) contrast at 0.9 V with an unchanged lattice; a different twist angle.

**Standard practice.** P-19: simulated STM and a null comparison.

**Strongest reading.** DFT predicts that this particular commensurate graphene registry distorts the 1L CDW, and the predicted sulfur pattern resembles the one STM image.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4g caption; SI p. 68; C-009
- **Would settle it:** Tersoff-Hamann simulated images at 0.9 V for the relaxed 1L with and without graphene, compared quantitatively with Fig. 4e.
- **Summary:** Fig. 4g is a map of sulfur heights, not a simulated STM image, and the match is judged by eye.

### F-07: Ref. 50 reports a CDW induced in graphene and a reduced Mott gap

**Claim (verbatim).** "consistent with earlier reports on strong proximity coupling in graphene-covered bulk 1T-TaS2 flakes.37,50" (p. 23)

**Internal evidence.** Used to make a modified TaS2 CDW/PLD plausible.

**Literature.** Ref. 50 (arXiv v2) [C-005]. Ref. 37 abstract says graphene protects the surface and does not interfere with the native electronic properties [C-006].

**Alternatives.** Not applicable.

**Standard practice.** Not applicable.

**Strongest reading.** Earlier work shows proximity coupling between graphene and bulk TaS2, mainly as an effect on graphene.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-005
- **Would settle it:** Cite a report of graphene altering the TaS2 distortion, or narrow the sentence.
- **Summary:** Ref. 50 reports a CDW induced in graphene and a reduced Mott gap, with weak interlayer coupling, not a changed TaS2 lattice distortion.

## Group F summary

- Verdicts: 3 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-06
- Registry changes made in this phase: none
