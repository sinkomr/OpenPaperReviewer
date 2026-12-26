# Group B: ET-informed segmentation

### B-01: pore delineation improves

**Claim (verbatim).** "…the ET-informed nano-CT result (Figure 3c; Supplementary Video 9), obtained with adapted parameters (Table 3), more closely follows ET-resolved boundaries and suppresses halo-induced over-segmentation." (Sec. 2.2)

**Internal evidence.** Fig. 3d and S5 overlay the two nano-CT outlines on a nano-CT slice. Neither shows the ET boundary, so "follows ET-resolved boundaries" cannot be judged from them. No overlap score, boundary distance or porosity is given for either segmentation against ET (P-20). The videos cited are not available. The ET-informed masks deposited as patches, after patch-wise registration, have mean IoU 0.70 (validation) and 0.76 (test) with ET and nearly the same silica fraction (0.27/0.26 versus 0.27/0.27) [C-009]; the uninformed masks are not deposited, so no comparison can be made.

**Literature.** ET-guided nano-CT pore segmentation on the same particle was reported in 2021 [C-001].

**Alternatives.** The two pipelines differ in more than ET labels: sigma 1.5 versus 1 and threshold 16 % versus 21 %, each fixed "based on visual validation performance" (Sec. 4.6.2, Table 3; P-6, P-9). Nothing separates the effect of the labels from that of the two hand-set parameters. The abstract and Sec. 3 call the baseline thresholding; Sec. 2.2 says it was a random forest trained without ET.

**Standard practice.** A score against the reference, on regions not used for labelling, with the baseline tuned by the same rule (P-5, P-20).

**Strongest reading.** The ET-informed pipeline gives visibly smaller pores than the nano-CT-only pipeline, in the direction the known bright halo would call for.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.2; Fig. 3d; Table 3; Sec. 4.6.2
- **Would settle it:** IoU or boundary distance against ET for both segmentations on unlabelled slices, with sigma and threshold chosen by one stated rule.
- **Summary:** Visual overlays without an ET outline or any score; baseline also differs in hand-set parameters.

### B-02: pore-size estimates improve

**Claim (verbatim).** "…improving pore delineation and pore-size estimates relative to uninformed thresholding." (Abstract; pore-size part)

**Internal evidence.** Fig. S6 (read from a 600 dpi crop, about ±5 %): informed nano-CT peaks near 270 nm; uninformed has a broad maximum near 650 nm; Hg porosimetry peaks near 415 nm; ET has its tallest spikes near 695 nm and much of its macropore weight above 400 nm. The informed curve moves away from the ET curve at large diameters. The paper explains that the ET volume is small and truncates pores (Supplementary Sec. 5), which makes ET a weak reference for macropore sizes, not evidence for the informed result.

**Literature.** Intrusion measures throat diameters [C-004], so image-based pore sizes are expected at or above the Hg value; the plotted informed peak lies below it, but on a different measure (see B-05), so porosimetry does not settle which segmentation is better.

**Alternatives.** The paper's answer, that registered slices show uninformed pores to be too large (Sec. 2.2; Supplementary Sec. 5), supports the direction of the shift but is not quantified. The shift can come from the higher threshold and smaller sigma (Table 3) rather than from a more accurate boundary.

**Standard practice.** A reference pore size measured on the same region (registered ET sub-volume, both cropped identically) (P-11, P-21).

**Strongest reading.** ET-informed segmentation shifts the nano-CT pore size distribution to smaller diameters and narrows it. That it is more accurate is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S6; Supplementary Sec. 5; C-004
- **Would settle it:** Pore size distributions of ET and both nano-CT segmentations over the identical registered sub-volume.
- **Summary:** Sizes shift smaller, but Fig. S6 shows no reference they move towards.

### B-03: FWHM values

**Check.** The half-maximum widths read from Fig. S6 are consistent with about 590 and 720 nm. No uncertainty is given, and a narrower distribution is not by itself a more accurate one (see B-02).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Widths are consistent with the plotted curves.

### B-04: mesopore agreement with physisorption

**Check.** In Fig. S6 both ET and N2 curves peak near 20 nm; the ET peak is much broader and flatter, which the paper notes. Different y axes (relative frequency and dV/dlog d) limit the comparison to peak position.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Peak positions agree.

### B-05: macropore agreement with porosimetry

**Claim (verbatim).** "In the macropore range, ET and nano-CT agree with mercury intrusion porosimetry (red)." (Supplementary Sec. 5)

**Internal evidence.** Fig. S6 shows a sharp Hg peak near 415 nm. ET spikes reach their maximum near 695 nm, uninformed nano-CT near 650 nm and informed nano-CT near 270 nm (each ±5 %): +68 %, +57 % and −35 %. They overlap in covering the same broad range.

**Literature.** The paper's three reasons for broader image-based distributions concern width. Intrusion reports throat sizes [C-004], which would put Hg below image values.

**Alternatives.** The two axes are different measures, and the paper does not say how they relate. If the image frequencies are per linear bin, weighting them by diameter moves the informed peak to about 590 nm and leaves the uninformed one near 660 nm (rough conversion of the plotted curves). No image curve then peaks at the Hg value either, and the informed one would lie above it. A loose reading, agreement in order of magnitude, would be true. The main text rests no conclusion on this sentence (Secs. 2.2 and 3 rest the improvement on the ET reference).

**Standard practice.** Both distributions expressed on the same measure, with peak or median values quoted (P-14, P-21).

**Strongest reading.** All methods find macropores of a few hundred nanometres.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S6; C-004
- **Would settle it:** Median pore diameters from all curves on a common volume-weighted dV/dlog d measure.
- **Summary:** The plotted peaks differ from the porosimetry peak by about 35 to 70 percent; no conclusion rests on it.

## Group B summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-02
- Registry changes made in this phase: none
