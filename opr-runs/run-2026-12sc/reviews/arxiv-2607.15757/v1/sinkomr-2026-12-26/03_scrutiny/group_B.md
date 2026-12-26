# Group B: room-temperature wafer maps

### B-01: centre values and ranges

**Check.** 2.59/27.21 = 9.5 % and 3.11/26.95 = 11.5 %, as printed. Fig. 1(b,c) agree with these ranges. The values carry no uncertainty (Methods).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Arithmetic and figures agree.

### B-02: Std from a Gaussian fit

**Claim (verbatim).** "the solid lines are fitted with a Gaussian distribution [33], from which we obtain the standard deviation (Std.)." (Sec. III.A, p. 4; Table I)

**Internal evidence.** The histograms of wD, wF (full), wM and wN are visibly not Gaussian: wD has separated spikes (one bin with about 72 counts), wF is skewed, wM and wN are nearly flat. The fit width is given without uncertainty, and the sample standard deviation is not given.

**Literature.** No outside source is needed for the point.

**Alternatives.** A width fitted to a non-Gaussian, discretised histogram depends on binning; the paper does not test this.

**Standard practice.** Report the sample standard deviation or percentiles beside the fit (P-14).

**Strongest reading.** The fit widths rank broad and narrow wafers correctly; their second and third digits are not established.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3a–j
- **Would settle it:** The sample standard deviation or interquartile range for each map.
- **Summary:** Gaussian widths of non-Gaussian, discretised histograms; ranking holds, digits do not.

### B-03: thickness dependence

**Claim (verbatim).** "there exists a correlation between the thickness of deposited NbTiN films and their homogeneity of Rs across the wafers." (Sec. III.A, p. 4; abstract)

**Internal evidence.** Std is 0.65, 1.23, 0.54, 0.59, 2.68, 4.95 and 7.78 % for 60, 50, 40, 30, 20, 10 and 5 nm (Table I, Fig. 3k). The rise below 30 nm is a factor of more than ten and is visible directly in the maps (Fig. 2f–h).

**Literature.** No outside source needed for the observation.

**Alternatives.** One wafer per thickness, so wafer-to-wafer scatter could contribute; 50 nm wafers from one device differ by less than a factor of 1.5 (A, B), far smaller than the trend. Instrument noise is below about 0.5 %, set by the flattest wafers. Thickness variation and resistivity variation are not separated, but either is inhomogeneity of Rs.

**Standard practice.** A replicate at one thin thickness would be useful, not necessary (P-15).

**Strongest reading.** In this series, films thinner than 30 nm are markedly less uniform in Rs.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table I, Figs. 2, 3k
- **Summary:** A large, monotonic rise below 30 nm across the series.

### B-04: constant Std above 30 nm

**Claim (verbatim).** "for wafers with thicknesses larger than 30 nm, the Std. of the wafers approaches a constant value" (Sec. III.A, p. 4)

**Internal evidence.** Values at 30, 40, 50 and 60 nm are 0.59, 0.54, 1.23 and 0.65 %. Three are alike; wI is twice the others.

**Literature.** None needed.

**Alternatives.** Wafer-to-wafer scatter, as device A shows (1.77 and 2.50 %), would explain wI.

**Standard practice.** Uncertainty on Std and replicates (P-16).

**Strongest reading.** Above 30 nm Std stays between about 0.5 and 1.2 %, with no visible trend.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table I, Fig. 3k
- **Would settle it:** A second wafer at 50 nm from device B at the same map step.
- **Summary:** No trend above 30 nm, but one of four points is twice the others.

### B-05: dependence on deposition device

**Claim (verbatim).** "the deviations strongly depend on the deposition devices, as shown in Fig. 3(l)." (Sec. III.A, p. 4; abstract; Sec. IV)

**Internal evidence.** Fig. 3(l): device A 1.77 % (wC) and 2.50 % (wD); device B 1.23 % (wI), 1.10 % (wF, central 4"), but 2.66 % (wF, full 6"). Over equal 4" areas the ratio is about 1.4–2.3 from two wafers each. The A maps use a 5 mm step and the B maps 10 mm; the A histograms show the discretisation noted under A-03; power, N2 flow and rotation speed differ with the device, and film resistivity differs (A-01).

**Literature.** Thoen et al. report that uniformity differs between two sputter systems with different targets [C-004], so a tool dependence is plausible.

**Alternatives.** Ordinary explanations: growth recipe rather than the machine, wafer-to-wafer scatter, or the different analysis behaviour of the A maps. The paper's text notes the recipe was changed to compensate for geometry; it does not test the others.

**Standard practice.** More than two wafers per device, identical mapping grid, and Std uncertainties (P-8, P-15).

**Reply considered.** If 'device' means tool plus its recipe, the power, flow and rotation differences belong to it, and every device A value exceeds the device B values over equal area (Sec. II; Fig. 3l). Two wafers per device and unequal map grids still leave wafer scatter and analysis as explanations.

**Strongest reading.** Over a 4" area, the two device A wafers were somewhat less uniform in Rs than the two device B measurements.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table I, Fig. 3a,b,l, Sec. II; C-004
- **Would settle it:** Several wafers per device mapped on the same grid, with A and B films matched in Rs.
- **Summary:** A difference of about a factor of two from two wafers per device, with confounds; 'strongly depend' is not established.

### B-06: central 4-inch area against wI

**Check.** 1.10 % against 1.23 % (Table I, Fig. 3l); the text's comparison is as shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The two widths are close.

### B-07: diameter does not affect homogeneity

**Claim (verbatim).** "affect the thin-film homogeneity significantly, while the diameter of wafer does not." (Sec. IV, p. 5 (second half of the sentence is judged here; devices and thickness are B-05, B-03))

**Internal evidence.** Full 6" wF: 2.66 %. 4" wI, same device and thickness: 1.23 %. Central 4" of wF: 1.10 %. So the larger wafer as a whole is less uniform by a factor of about 2.2; only the equal-area comparison is alike, from one 6" and one 4" wafer.

**Reply considered.** Sec. III.A, p. 4, limits the comparison to 'such an area of wafers', the central 4 inches. The conclusion (Sec. IV) states it without that limit, so the qualification does not reduce the finding.

**Literature.** No outside source needed.

**Alternatives.** Radial non-uniformity that grows towards the edge of a larger wafer gives exactly this pattern, and Fig. 2(a) shows edge points high.

**Standard practice.** A statement about diameter needs more than one wafer of the other size (P-15).

**Strongest reading.** Within the central 4" area, one 6" wafer was about as uniform as one 4" wafer from device B. Over its full area the 6" wafer was less uniform.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table I, Fig. 2a, Fig. 3c,l
- **Would settle it:** Further 6" wafers from device B, reported over full and central areas.
- **Summary:** Holds for the central 4-inch area only; the full 6-inch wafer is 2.2 times broader than a 4-inch one.

### B-08: growth structure as cause

**Claim (verbatim).** "This could be due to the structure-forming process of sputter-based thin-film growth." (Sec. III.A, p. 4)

**Internal evidence.** No microstructural measurement; the sentence is hedged ('could').

**Literature.** [54]–[56], which the paper cites for nucleation and coalescence, were not opened.

**Alternatives.** Thickness gradients of the deposition flux, a relatively larger interface or surface oxide share in thin films, and substrate-surface variation would give the same trend. The first would predict equal fractional gradients at all thicknesses, which the maps do not show.

**Standard practice.** XRD, TEM or AFM across a thin wafer (P-8).

**Strongest reading.** A grain-structure origin is one possibility.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III.A
- **Would settle it:** Thickness and grain-size measurements at several positions on wL–wN.
- **Summary:** A plausible, hedged mechanism with no measurement behind it.

### B-09: 20 nm initial layer

**Claim (verbatim).** "The initial layer of the sputtered NbTiN extends to a film thickness of approximately 20 nm [57]." (Sec. III.A, p. 4)

**Internal evidence.** Imported; no data here.

**Literature.** Only the abstract of [57] could be read [C-001]. It reports films on MgO made by DC sputtering at ambient temperature, with properties that 'varied gradually between the initial and upper layers'; it gives no 20 nm figure.

**Alternatives.** Not applicable.

**Standard practice.** The full text would be needed; it was searched for (OpenAlex, arXiv title, web search) and not found open.

**Strongest reading.** The source cannot be judged on this number; its substrate and process differ from the present films.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-001
- **Would settle it:** The full text of [57].
- **Summary:** The 20 nm figure is not in the abstract and the full text was not available.

### B-10: grain overlap improves homogeneity

**Claim (verbatim).** "Beyond this thickness, the granular features are gradually less pronounced as the grains grow and overlap, which increase the film homogeneity." (Sec. III.A, p. 4)

**Internal evidence.** Asserted; no structural data.

**Literature.** Not supported by anything opened.

**Alternatives.** As in B-08.

**Standard practice.** Microstructure against thickness (P-8).

**Strongest reading.** A hypothesis consistent with the Rs trend.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III.A
- **Would settle it:** Grain-size imaging against thickness.
- **Summary:** Stated as fact without evidence; the main trend does not depend on it.

## Group B summary

- Verdicts: 3 Supported, 4 Partially Supported, 2 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-02, B-06, B-03
- Registry changes made in this phase: none
