# Group A: Structure

### A-01: diffraction feature

**Check.** The caption positions follow from the bulk spacings at 1.7906 Å (recomputed: Ir(111) 47.64°, Co(100) 48.73°), and a maximum near 48.2° lies between them. The paper says it cannot separate the two.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The broad maximum lies between the two bulk positions, as stated.

### A-02: marker lines in Fig. 1

**Claim (verbatim).** "Solid and dashed lines mark the bulk positions of fcc Ir [36] and hcp Co [37]: Ir(111) at 47.65◦ , Co(100) at 48.71◦ , Ir(200) at 55.60◦ and Co(101) at 55.73◦" (Fig. 1 caption, p. 2)

**Internal evidence.** Read from a 400 dpi crop, the lines stand at 46.8, 48.6, 54.6 and 55.2° (each ± 0.1°). The Ir lines are about 0.9-1.0° too low and the Co(101) line about 0.5° too low. The caption numbers are right; the drawn lines are not.

**Literature.** Not needed.

**Alternatives.** None: this is a drawing error.

**Standard practice.** P-5.

**Strongest reading.** The caption values are correct bulk positions.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 1, p. 2
- **Would settle it:** Redraw the lines at the caption values.
- **Summary:** The Ir lines are drawn about 1° below the positions the caption states; the text analysis uses the correct numbers.

### A-03: crystallite size

**Check.** Fig. 2 and Table 1 agree (4.98 to 6.57 nm). The paper calls D an effective lower bound from a composite peak.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Figure, table and text agree, and the limits of the estimate are stated.

### A-04: XRR thickness against nominal

**Check.** Slopes read from Fig. 3b give about 11.2, 16.2, 17.8 and 24.9 nm, matching the inset table. Excess over nominal: +2.1, +3.1, +0.9, −0.4 nm.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The tabulated thicknesses follow from the plotted slopes and deviate as described.

### A-05: cause of the XRR excess

**Claim (verbatim).** "Such deviations may be associated with surface oxidation and roughness of the film" (Sec. 3.1.1, p. 3)

**Internal evidence.** Oxidation as the paper estimates it turns 1.1 nm of Co into 2 nm of oxide, adding 0.9 nm. The 2 and 4 nm stacks exceed nominal by 2.1 ± 0.3 and 3.1 ± 0.3 nm. The same oxide should be on the 10 nm stack, which shows −0.4 nm. Roughness broadens the fringes but does not add 2 nm to a mean thickness.

**Literature.** Not needed.

**Alternatives.** The thin stacks may contain more Co or Ir than nominal. The deposition rate of 3.3 nm/min makes a 2 nm layer a 36 s deposition, so shutter timing matters. Nothing in the paper tests this.

**Standard practice.** P-4, P-9. Fitting the full XRR curve would give each layer's thickness.

**Strongest reading.** Oxidation accounts for up to about 0.9 nm of the excess.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3 inset table; Sec. 3.1.3, p. 4
- **Would settle it:** Layer-resolved fits of the XRR curves, with M_S recomputed from the fitted Co thickness.
- **Summary:** Oxidation adds only 0.9 nm, not the 2-3 nm excess of the thin stacks, so their Co thickness, on which the dead-layer analysis rests, is uncertain.

### A-06: grain sizes

**Claim (verbatim).** "Lognormal fits yield median grain sizes of 4.7 nm (σ = 0.3) and 3.3 nm (σ = 0.2) for tCo = 6 and 2 nm, respectively" (Sec. 3.1.2, p. 3)

**Internal evidence.** The Fig. 4 caption assigns row (a)-(c) to 6 nm and row (d)-(f) to 2 nm. Histogram (c) reads 3.3 nm and (f) reads 4.7 nm, the reverse of the text. The outlined grains look larger in image (a), which suggests that the histograms are swapped and the text is right, but the figure as printed says the opposite. Each histogram has about 25-30 grains.

**Literature.** Not needed.

**Alternatives.** Mislabelled images or swapped histograms.

**Standard practice.** P-5, P-8: how grains were chosen for tracing is not stated.

**Strongest reading.** Grains are 3-5 nm in both stacks.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4c, f and caption, p. 5
- **Would settle it:** Correct the order of the histograms or the text.
- **Summary:** Figure 4 as labelled gives 3.3 nm for the 6 nm stack and 4.7 nm for the 2 nm stack, the reverse of the text.

### A-07: no secondary phase

**Check.** The rings shown are indexed to Ir, and to Co for the single film; the paper notes that CoO(200) would overlap Co(100) and that a thin oxide could escape detection.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** No extra ring is visible and the detection limits are stated.

### A-08: Si/Co interface taken as sharp

**Claim (verbatim).** "the HF-cleaned Si/Co interface, which we take as sharp" (Sec. 3.1.3, p. 4)

**Internal evidence.** No measurement in the paper reaches this interface: the XPS profile ends at 630 s inside the bottom Co, and the TEM films grew on carbon. The introduction says that at this interface "Co–Si intermixing is expected [20]" (p. 1).

**Literature.** A Kerr study of Co on Si(111) reports an interfacial ferromagnetic dead layer of 2.1 monolayers at 300 K, attributed to a Co-Si alloy [C-010]. That is about 0.4 nm. Those films were not sputtered, and sputtering usually mixes more, not less.

**Alternatives.** A silicide or intermixed layer that removes magnetic Co from the bottom layer.

**Standard practice.** P-27.

**Strongest reading.** It is an assumption, stated openly as one.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Introduction, p. 1; Fig. 5a; C-010
- **Would settle it:** Cross-section TEM or a depth profile through the Si/Co interface, or polarized neutron reflectometry.
- **Summary:** The interface was not measured, the introduction expects intermixing there, and a dead layer is reported for Co on Si(111); the 1.1 nm asymmetry needs it to be zero.

## Group A summary

- Verdicts: 4 Supported, 0 Partially Supported, 2 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-08, A-03
- Registry changes made in this phase: none
