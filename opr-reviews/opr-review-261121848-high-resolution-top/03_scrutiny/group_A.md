# Group A: HSQ process development

Re-read before this group: Sec. II.A, Sec. III.A, Fig. 1(b), Fig. 2 (viewed at 100 and 300 dpi).

### A-01: 70-nm-pitch superconducting grids fabricated

**Claim (verbatim).** "Dense superconducting nanowire grids with pitches down to 70 nm were fabricated" (Abstract; Sec. III.A)

**Internal evidence.** Fig. 1(b) shows a 504-nm-wide strip with a regular 70-nm-pitch square grid over its patterned length; Fig. 2(e-h) shows the same pitch after etch for four PEC strategies; Fig. 4(a) TEM and Fig. 4(b,c) AFM show the grid on other chips (AFM peak spacing read from Fig. 4(c): peaks near 175, 245, 315, 385, 455, 525, 595, 665 nm, spacing 70 nm). That these grids are superconducting is shown by Fig. 5 (three devices on HSQ11) and Fig. 6 (HSQ14). Evidence is shown, from several chips and three techniques.

**Literature.** Sub-100-nm-pitch HSQ grids are within established HSQ capability (ref. 24, sub-10-nm half pitch in the resist) [C-011]; the paper does not claim a record.

**Alternatives.** Incomplete etching (NbN bridging the holes) would leave a continuous film; TEM (C-01) and the increased RN and reduced Isw (D-02, D-04) argue against it.

**Standard practice.** Imaging plus electrical function on more than one chip is what a fabrication claim of this kind needs (P-11, P-46). Device yield is not stated (P-46); optional for this claim.

**Strongest reading.** As written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1(b), Fig. 2(e-h), Fig. 4, Fig. 5, Fig. 6

### A-02: 2% HSQ/TMAH reproducible at 70 nm; denser patterns failed

**Claim (verbatim).** "The negative-tone 2% HSQ process with 25% TMAH development at room temperature yielded reproducible fabrication of 70-nm-pitch grids in nanostrip devices, while attempts to increase the pattern density resulted in reduced pattern fidelity and incomplete development and etching of the holes." (Sec. III.A)

**Internal evidence.** Reproducibility at 70 nm is supported by devices on HSQ6, HSQ10, HSQ11 and HSQ14 (Figs. 1, 2, 4-6), though no yield is given. The failure at higher density is stated without an image, pitch value or count.

**Literature.** Not applicable beyond A-01.

**Alternatives.** None material; this is a process report.

**Standard practice.** A process-limit statement is normally backed by an image of the failing pitch (P-12).

**Strongest reading.** 70-nm-pitch grids were made on at least four chips with this recipe; the density limit is the authors' report.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III.A; Figs. 1, 2, 4-6
- **Would settle it:** an SEM image of a denser (for example 50- or 60-nm-pitch) grid showing the incomplete development, and the device yield at 70 nm.

### A-03: Delamination of HSQ on bare NbN

**Claim (verbatim).** "When patterning dense HSQ features directly on epitaxial NbN, delamination was frequently observed after development." (Sec. III.A)

**Internal evidence.** No image, frequency or comparison is shown.

**Literature.** Ref. 31 is cited for substrate-dependent HSQ adhesion; only its record and title were reached [C-008], so it is unverified here. Ref. 32 reports a Si interlayer improving HSQ adhesion on diamond (abstract, [C-003]), which implies adhesion problems on some substrates.

**Alternatives.** Not applicable.

**Standard practice.** An SEM image of delaminated features (P-12).

**Strongest reading.** The authors report frequent delamination; the paper shows no evidence of it. The claim is plausible and low in consequence.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III.A (no figure)
- **Would settle it:** an SEM image of delaminated 40- or 70-nm-pitch features on uncapped NbN.

### A-04: Si capping layer improves HSQ adhesion

**Claim (verbatim).** "A thin Si capping layer was found to significantly improve HSQ adhesion on epitaxial NbN." (Abstract; Sec. III.A)

**Internal evidence.** Sec. II.A describes a well-designed test: a nominally 2 nm Si layer deposited in situ, half the chip masked, 40-nm-pitch lines written in 1% HSQ on both halves on the same substrate. Sec. III.A then states "Introducing a 2 nm layer of sputtered Si substantially improved adhesion and preserved the patterned features after development." No image, survival fraction or other metric from this test is shown anywhere in the paper. It is also not stated whether the Si cap was used on the devices of Figs. 1-6 (Q-3): Sec. III.A calls the 2% HSQ/TMAH process the baseline without mentioning Si, and the TEM of Fig. 4(a) labels HSQ, NbN, Au and Pt but no Si layer. The word "significantly" is not tied to any statistic.

**Literature.** Ref. 32 (Radtke et al.) reports in its abstract that a silicon interlayer "significantly enhances the adhesion" of HSQ on single-crystal diamond [C-003]: a different substrate, so it supports the plausibility of the claim but not the result on NbN. Ref. 31 could not be read beyond its record [C-008].

**Alternatives.** Differences in surface preparation, development time or exposure between halves would be controlled by the same-chip design, if the results had been shown.

**Standard practice.** A claimed improvement normally shows both arms of the comparison: paired SEM images of the capped and uncapped halves and a count of surviving lines (P-7, P-12). The control was designed but its outcome is not presented.

**Strongest reading.** The paper describes a same-chip comparison and reports, without showing data, that Si capping helped; this is consistent with the effect reported for diamond in ref. 32.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. II.A, Sec. III.A (no figure or metric); C-003
- **Would settle it:** paired SEM images of the capped and uncapped halves of the test chip with the fraction of 40-nm-pitch lines surviving development on each.

### A-05: Mechanism of Si-promoted adhesion

**Claim (verbatim).** "likely through the formation of a native SiO2 surface that provides favorable Si–O–Si bonding with the exposed HSQ resist." (Sec. III.A)

**Internal evidence.** No surface characterization (for example XPS of the capped surface) is reported. The statement is hedged ("likely").

**Literature.** The abstract of ref. 32 reports the adhesion effect but not this mechanism [C-003].

**Alternatives.** Changed wetting or surface roughness, or reduced charging (ref. 32 mentions avoiding charging), could also help.

**Standard practice.** A mechanism would need a surface-chemistry measurement; for a hedged aside this is optional.

**Strongest reading.** A plausible hypothesis, untested here, and resting on an effect (A-04) that is not shown.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** A-04
- **Basis:** paper: Sec. III.A
- **Would settle it:** XPS of the Si-capped NbN surface before HSQ coating, together with the A-04 comparison.

### A-06: 30-nm pitch with salty development

**Claim (verbatim).** "30-nm-pitch structures were successfully resolved using 1% HSQ developed for 30 s in a 4% NaCl–1% NaOH solution after optimization of the exposure dose. However, the resulting mask still exhibited substantial distortion, local delamination, and edge defects." (Sec. III.A)

**Internal evidence.** No figure; it is not stated whether these were the 40-nm-pitch test lines or grids, or whether they were etched.

**Literature.** Salty development giving 7 nm half pitch in HSQ is reported in ref. 24 (abstract) [C-011], so 30 nm pitch is well within the known capability of the chemistry.

**Alternatives.** Not applicable.

**Standard practice.** An SEM of the 30-nm-pitch mask (P-12).

**Strongest reading.** Plausible by the literature; not shown.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III.A (no figure); C-011
- **Would settle it:** an SEM image of the 30-nm-pitch HSQ mask.

### A-07: Without PEC, intersections are overexposed and corners round

**Check.** Fig. 2(e) shows visibly rounder openings than Fig. 2(f-h), and the paper's own metric gives the largest corner radius (10.2 nm) for no PEC. Overexposure at line crossings is the textbook proximity effect.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-08: Corner-radius values

**Claim (verbatim).** "The minimum corner radius resulted 10.2 nm for Fig. 2(e), 8.8 nm for Fig. 2(f), 9.1 nm for Fig. 2(g), and 7.7 nm for Fig. 2(h)." (Sec. III.A)

**Internal evidence.** The values match the Fig. 2 labels. The pipeline is described in unusual detail (2-pixel median filter, automatic ImageJ threshold, 70 x 70 nm crops, Contour Curvature with 8 coefficient pairs, mean of the four strongest curvature maxima, about 100 openings per device). Three gaps: the metric is called "minimum corner radius" and "minimum radius of curvature" (Fig. 2 caption), but as described it is the radius corresponding to a mean of four peak curvatures, not a minimum; no spread over the ~100 openings is given; and the SEM pixel size and threshold algorithm are not stated (P-40, P-42), so it cannot be judged whether 1-2.5 nm differences exceed the resolution. The median filter of 2 pixels will itself round corners at the pixel scale (P-41).

**Literature.** Not applicable.

**Alternatives.** Differences in Au coating or SEM focus between images could shift a curvature metric; images were taken on one chip (HSQ10) under stated conditions.

**Standard practice.** Mean and spread over the analysed openings, and pixel size (P-18, P-20, P-40).

**Strongest reading.** As reported values of the authors' metric, these stand; their precision is not given.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. III.A; Fig. 2(e-h)

### A-09: Dose-based and ODUS PEC improve corners, ODUS best

**Claim (verbatim).** "The dose-based and over-dose under-size approaches both improve the corner sharpness, with the latter showing the best result." (Sec. III.A)

**Internal evidence.** The ordering follows from A-08: 7.7 < 8.8 < 9.1 < 10.2 nm. Each strategy is one device in a dose series; no spread is given, so whether 7.7 vs 8.8 nm (or 8.8 vs 9.1 nm) is a real difference cannot be judged. Shape PEC (9.1 nm) also lies below no PEC but is not mentioned as improving. ODUS also kept subwire width (19.4 nm) near the uncorrected value, which is a practical point in its favour. Visually, Fig. 2(h) openings are the squarest.

**Literature.** ODUS (exposing narrower than target at higher dose) improving line-width control is reported in ref. 30 for thick PMMA (abstract) [C-010]: a different resist and geometry; supports the approach, not the ranking here.

**Alternatives.** Dose-series position (each strategy at one dose) rather than strategy could drive the differences.

**Standard practice.** Standard deviation over openings, and more than one device per strategy (P-18, P-43).

**Strongest reading.** All corrections reduced the corner-radius metric relative to no PEC on this chip, and ODUS gave the smallest value and visually the squarest openings; the significance of the differences between corrections is not shown.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III.A; Fig. 2; C-010
- **Would settle it:** the distribution (mean and standard deviation) of the corner metric over the ~100 openings for each strategy.

### A-10: Narrower subwires with shape PEC

**Check.** Subwire widths 18.6, 20.0, 16.0 and 19.4 nm match Fig. 2 labels. Fig. 2(c) shows the shape-corrected layout with narrowed segments, so a reduced written area with an unchanged base dose would narrow the lines in a negative resist; the reasoning is ordinary.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

## Group A summary

- Verdicts: 4 Supported, 2 Partially Supported, 4 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01 (G-01), A-04 (G-02), A-08 (C-05)
- Registry changes made in this phase: none
