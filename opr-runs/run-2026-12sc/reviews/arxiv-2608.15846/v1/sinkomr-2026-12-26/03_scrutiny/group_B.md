# Group B: Junction transport against width

### B-01: width and Ic range

**Claim (verbatim).** "Across the set, wAFM increases from approximately 40 to 100 nm, whereas Ic decreases from approximately 140 to 31 µA" (p. 4)

**Internal evidence.** Fig. 3b: widths 48 to 98 nm (±2), Ic 138 to 32 uA, monotonic. RSJ fits to the Fig. 3a curves (digitized for this review) give Ic of 120-122, 30-33, 142-145, 44-47, 92-94 uA for D1-D5, within 5% of Fig. 3b. The lower width end is 48 nm, not 40.

**Literature.** None needed.

**Alternatives.** Not applicable to the values.

**Standard practice.** No uncertainty on Ic and no statement of how it was extracted (P-3).

**Strongest reading.** Ic falls from about 138 to 32 uA as wAFM rises from about 48 to 98 nm.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3b
- **Would settle it:** a table of the five devices.
- **Summary:** Holds except the lower width, which is 48 nm, not about 40 nm.

### B-02: normal resistance range

**Claim (verbatim).** "the normal-state resistance varies over a comparatively narrow range of approximately 0.31–0.49 Ω, and shows no monotonic dependence on wAFM" (p. 4)

**Internal evidence.** The non-monotonic order holds. The values do not follow from Fig. 3a. Fitting V = Rn sqrt(I^2 - Ic^2) to the digitized curves gives Rn (D1..D5) = 0.50, 0.37, 0.50-0.52, 0.47, 0.53 ohm against plotted 0.48, 0.31, 0.45, 0.41, 0.49. Without any fit: D2 at 199 uA reads 72 uV, while Rn = 0.312 and Ic = 32 uA give 61 uV; its slope between 150 and 199 uA is 0.37 ohm. D4 reads 90 uV against 80 uV predicted. The discrepancy is 5-18%, well above the reading uncertainty (about 1%).

**Literature.** None needed.

**Alternatives.** Rn may have been defined another way, for example fitted over a different range or with an excess-current term. No definition is given, and the large-bias slopes (which an excess current does not change) are still above the plotted values for D2 and D4.

**Standard practice.** State the Rn extraction (P-2, P-12).

**Strongest reading.** Rn lies between about 0.37 and 0.53 ohm and is not monotonic in width.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3a against Fig. 3b, c
- **Would settle it:** the I-V data and the Rn fitting procedure.
- **Summary:** The plotted I-V curves give Rn 5-18% above Fig. 3c.

### B-03: IcRn range

**Claim (verbatim).** "the characteristic voltage Ic Rn decreases strongly, from approximately 0.063 mV at the narrow end of the data set to approximately 0.010 mV" (p. 4)

**Internal evidence.** Fig. 3d equals the product of Fig. 3b and 3c (for example 138 uA x 0.452 ohm = 62 uV). With Rn from the curves (B-02) the ends are about 72 and 11 uV, so the decrease stands and the values shift.

**Literature.** Comparable YBCO junctions about 1 um wide on 22.6 degree SrTiO3 bicrystals at about 78 K have IcRn of 95-139 uV and Rn of 1.7-5.5 ohm [C-001]. The present values are lower (about 1.5 to 14 times in IcRn, using the plotted values). The paper does not mention this.

**Alternatives.** A different misorientation angle, film quality, normal-metal shunt or wide junctions could lower IcRn or Rn; none is stated (P-10, P-16).

**Standard practice.** State film, angle and junction dimensions.

**Strongest reading.** IcRn falls by about a factor of six across the five devices.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3a, d; C-001
- **Would settle it:** refitted Rn with its definition.
- **Summary:** The strong decrease holds; the absolute values inherit the Rn discrepancy.

### B-04: narrower gives larger Ic and IcRn

**Claim (verbatim).** "with narrower regions consistently yielding larger critical currents and characteristic voltages" (Abstract)

**Internal evidence.** Five devices, perfectly monotonic in Ic and IcRn (Fig. 3b, d). For a rank ordering of five points the two-sided exact probability by chance is 2/120 = 0.017, assuming independent devices and no selection among devices. The paper speaks of a "designed bridge geometry" (p. 3) but never states it, or that it was the same for D1-D5; and Ic is proportional to junction cross-section; Rn varies by about 1.6 times, which does not show equal areas. Whether the five share a chip, film and tip is not stated. The paper says the set does not establish a universal dependence (p. 4).

**Literature.** Ref 16 links deeper grooves to worse noise [C-003]. Spatial variation of Ic along grain boundaries is established, so a local morphology dependence is plausible [C-020].

**Alternatives.** (1) Different junction widths or film thicknesses. (2) Chip-to-chip or batch variation in oxygen content, correlated with width. (3) Choice of which devices to report. Nothing in the paper excludes these (P-6, P-7, P-14).

**Standard practice.** State that junctions share a design width and chip; give Jc; report all devices made.

**Strongest reading.** In five reported junctions, Ic and IcRn fall monotonically with the fitted width.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3, p. 4; Methods (junction width not given)
- **Would settle it:** junction widths, chip identity and Jc for all patterned junctions.
- **Summary:** Monotonic in five junctions of unstated width and provenance; "consistently" is broader.

### B-05: width as a ranking metric

**Claim (verbatim).** "The apparent grain-boundary width provides a practical morphology metric" (Abstract)

**Internal evidence.** Fig. 3 gives the correlation. But the width scale is not consistent across the paper: every continuous segment in Fig. 2d is 105-134 nm, while the Fig. 3 devices are 48-98 nm, and the Fig. 2 caption presents this FWHM as the width "used in subsequent analyses", so the two sets are the same quantity. A Gaussian FWHM of a feature about 1 nm deep and about 100 nm wide depends on tip shape, pixel size and levelling, none given (P-4, P-15). The quoted standard errors cover only the fit. The caption sentence defines the quantity used later; it need not mean these five values, and the Fig. 2 sites may come from another film or imaging session, which the paper does not say.

**Literature.** Tip-induced distortion of AFM images is significant when feature aspect ratios are comparable to the tip's [C-012]. These depressions are very shallow (about 1 nm over about 100 nm), so a sharp tip should matter less here than pixel size, noise, filtering and the fit; the paper gives none of these. Prior work used groove depth [C-003]; the depth is divided out here.

**Alternatives.** The difference between Fig. 2 and Fig. 3 widths could be a different sample, scan setting or tip. Either way a threshold in nm would not transfer between images without a fixed, stated imaging and fitting procedure.

**Standard practice.** Stated scan and fit settings with a repeatability test.

**Strongest reading.** Within the set used for Fig. 3, the fitted width ordered junction Ic.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2d, 3b; C-012
- **Would settle it:** scan and fit settings, repeat widths of the same sites, and the Fig. 3 profiles.
- **Summary:** The correlation is shown; the width scale is not reproducible from the paper and differs by about two between figures.

### B-06: screening bands

**Claim (verbatim).** "sites with wAFM below 60 nm are preferentially selected, regions in the approximately 60–80 nm range are treated as intermediate candidates, and substantially wider regions, approaching 90–100 nm, are assigned lower priority" (p. 4)

**Internal evidence.** The bands rest on five points (two below 60 nm). Applied to Fig. 2, all four continuous segments (105-134 nm) would fall outside every preferred band. The paper calls the bands process-specific and provisional.

**Literature.** None.

**Defence.** The paper calls the ranges "process-specific screening bands rather than universal material thresholds" (p. 4), and its Conclusions rest on the ordering (narrower first), not on these numbers. A stated caveat that the conclusions do not overrun is Minor.

**Alternatives.** Thresholds chosen to fit five points.

**Standard practice.** Thresholds tested on devices not used to set them (P-13).

**Strongest reading.** A provisional ordering, narrower first, within one imaging set-up.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 2d, 3b
- **Would settle it:** prediction of Ic for new sites from widths measured beforehand.
- **Summary:** Numerical bands are untested and incompatible with the Fig. 2 widths.

### B-07: pores mark bad sites

**Claim (verbatim).** "pore-like defects identify unfavorable locations" (Conclusions)

**Internal evidence.** No junction or SQUID on a pore-containing segment is reported. Fig. 2 and 3 give morphology and pore-free junction data only.

**Literature.** Ref 16 reports higher noise for deeper grooves [C-003], which makes the expectation reasonable but is not a measurement of these pores.

**Alternatives.** A junction several um wide with a 0.4 um pore might lose area (lower Ic) without worse noise; nothing decides.

**Standard practice.** Measure junctions placed on pores as the control (P-5).

**Strongest reading.** Pores are visible and are plausibly undesirable.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Results (no transport on pore sites)
- **Would settle it:** transport and noise of junctions patterned over pores beside pore-free ones.
- **Summary:** No device on a pore-like defect is measured.

### B-08: limits of the five-device set

**Check.** The text states that five devices show an ordering but not a functional law or threshold. Fig. 3 agrees. The limitation is stated by the paper.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The stated scope matches the data.

## Group B summary

- Verdicts: 1 Supported, 5 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-04, B-05
- Registry changes made in this phase: none
