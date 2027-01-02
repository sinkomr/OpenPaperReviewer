# Group A: Samples, implantation and analysis

### A-01: hydrogen content of the glasses

**Check.** The value is stated without a measurement or supplier document; §2 gives ≤ 1 ppm for Suprasil and nothing specific for the GE 124 sample. No datasheet was opened in this run.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §1 footnote 1; §2
- **Would settle it:** Cite the supplier specification or an infrared OH measurement for both samples.
- **Summary:** A supplier-type value with no source shown.

### A-02: hydrogen content of the crystal

**Check.** Ref. [1] does not measure the crystal's hydrogen: it says it 'can be as high as 0.25% relative to Si', citing literature, and its Table II lists '< 2500' ppm [C-001]. That is an upper limit, not 'on the order of 2000 ppm'.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: §1 footnote 1; C-001
- **Would settle it:** An infrared or SIMS measurement of the crystal, or the wording 'up to about 2500 ppm'.
- **Summary:** The source gives an upper limit, not a measured value.

### A-03: trace Li concentration

**Check.** Recomputed: 10⁷ s⁻¹ × 1.21 s ≈ 1.2×10⁷ live nuclei in a 2 mm spot and an assumed ≈ 110 nm depth spread (3.5×10⁻⁷ cm³) in SiO2 (6.6×10²² atoms cm⁻³) gives ≈ 0.5 ppb. 8Li leaves no Li behind on decay. Natural Li impurities in the glasses are a separate matter and were not reported.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: §2, §4
- **Summary:** The estimate reproduces the bound to within its assumptions.

### A-04: XRD structure factor

**Check.** Figure 7 shows the two glasses overlapping in raw intensity and S(Q), with a first peak near Q·r(Si–O) ≈ 2.4 (Q ≈ 1.5 Å⁻¹), as expected for vitreous silica. Refs [49, 50] were seen only as abstracts, which give no curve to compare with [C-011, C-012]; the paper states a ∼20 % uncertainty on magnitude.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 7
- **Summary:** The two glasses are indistinguishable by XRD as shown.

### A-05: amplitude grows on cooling

**Check.** Figure 3 shows A(0) ordered by temperature in both glasses with a stated common axis; Ref. [1] used a temperature-independent initial asymmetry for the crystal [C-001]. The global fit imposes the smooth A0(T) curve, which is not shown (see Methods).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3; C-001
- **Summary:** Visible in the plotted data.

### A-06: goodness of the global fit

**Check.** Reduced χ² of 1.01 and 0.97 on about 3×10⁴ degrees of freedom is close to 1; the standard deviation of reduced χ² there is ≈ 0.008, so 0.97 is slightly low (about −3.8σ), which would suggest errors marginally overestimated. This does not affect the fit's adequacy. The amplitude constraint's form is not given (P-2).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: §3
- **Summary:** The fits describe the data; the constraint used is not specified.

### A-07: axis assignment in Figure 7 caption

**Check.** The caption gives the crystal the left scale and the glasses the right. In the figure the glass traces follow the left linear axis ('Intensity (counts)') and the crystal the right logarithmic axis ('α-SiO2 intensity'). The caption also calls (001) and (002) 'higher order' peaks, although they lie below the (003) reflection in angle and order.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 7
- **Would settle it:** Swap 'left' and 'right' in the caption.
- **Summary:** Caption has the two axes swapped.

## Group A summary

- Verdicts: 4 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-01 (E-04)
- Registry changes made in this phase: none
