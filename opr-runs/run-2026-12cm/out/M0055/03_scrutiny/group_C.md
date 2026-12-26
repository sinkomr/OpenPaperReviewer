# Group C scrutiny

### C-01: Debye-Scherrer rings

**Check.** Fig. 3a and c show continuous rings, sharp at 25 GPa and broad at 50 GPa.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a, c
- **Summary:** Rings are visible in both images.

### C-02: HD mass fractions from refinement

**Claim (verbatim).** "The relative HD mass fraction increases from 18.9% at 25 GPa to 68.4% at 50 GPa, indicating a change from CD-dominated to HD-dominated products." (Abstract; Sec. 3.2, p. 9; Table 1)

**Internal evidence.** Table 1 and Fig. 4d give 18.9 to 68.4 % with no uncertainty; the model is two ordered phases (p. 6). The paper's own second decomposition, Fig. 4b, does not agree with it. Component centres read from the vector paths at 50 GPa are 1.972 (101), 2.052 (CD 111), 2.084 (002) and 2.124 Å (100). Table 1 lattice parameters require 1.930, 2.074, 2.078 and 2.179 Å. With d(101) = [4/(3a²) + 1/c²]^-1/2, a = 2.516 Å and c = 4.155 Å give [0.2106 + 0.0579]^-1/2 = 1.930 Å. So (101) is off by +0.042, (111) by −0.022 and (100) by −0.055 Å; (002) agrees within 0.006 Å. The component areas, converted with powder structure factors (ideal z = 1/16, random orientation; the three HD lines per unit mass total 0.97 of CD (111)), give an HD mass fraction near 86 % at 50 GPa and 40 % at 25 GPa, against 68.4 and 18.9 %. The area shares without any structure-factor correction are 85 and 39 %.

**Literature.** Stacking-disordered diamond is not a mixture of two ordered phases; its diffraction is analysed with stacking-probability models (Salzmann et al. [C-016]; Murri et al. [C-017]).

**Alternatives.** The broad 50 GPa profile can arise from stacking disorder, small crystallite size, strain or preferred orientation as well as from a separate HD phase. None is modelled or excluded.

**Standard practice.** P-3, P-4, P-10, P-19: uncertainties, a known mixture or a second model, and a stacking-disorder refinement.

**Strongest reading.** The 50 GPa product has a much broader diffraction profile, with more intensity on both sides of the 2.07 Å line, than the 25 GPa product, consistent with more hexagonal stacking. The percentages are outputs of one unvalidated model.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b, Table 1; C-016; C-017
- **Would settle it:** Stacking-disorder (DIFFaX-type) refinement of all five patterns, with data, fit parameters and uncertainties.
- **Summary:** A rise in hexagonal character is indicated; the percentages are model dependent and at odds with the areas of the paper's own peak fit.

### C-03: monotonic increase with pressure

**Claim (verbatim).** "the relative HD mass fraction in the recovered products increases monotonically with pressure" (Abstract; Conclusions)

**Internal evidence.** The five Table 1 values rise in order. Steps among 25–42 GPa are 2.8, 1.4 and 6.0 points. Each pressure appears to be one run and one 5 µm spot; no uncertainty or repeat is given.

**Literature.** The same fraction is strongly temperature dependent in prior work (Yoshiasa et al. [C-005]), so run-to-run temperature differences matter.

**Alternatives.** Temperature differences between runs, position in the hot spot and refinement correlations could each shift a value by more than the small steps. Model dependence of about 17–19 points is seen in C-02.

**Standard practice.** P-17, P-18: repeats or several spots per pressure.

**Strongest reading.** The product at 50 GPa is more hexagonal than at 25 GPa; the profiles in Fig. 4a broaden broadly in pressure order.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table 1, Sec. 2
- **Would settle it:** Replicate runs and multiple spots at each pressure with the spread reported.
- **Summary:** The overall rise is indicated; strict ordering of the four lower points is not resolvable without uncertainties.

### C-04: profile R factors

**Check.** The values are reported for the two fits in Fig. 3b and d. Low R values with a large smooth background do not by themselves validate the phase model (Toby [C-023]); that concern is charged to C-02.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b, d; C-023
- **Summary:** Reported as refinement outputs.

### C-05: growth of HD peaks

**Claim (verbatim).** "with increasing synthesis pressure, the intensity of the XRD peaks assigned to HD gradually increases." (Sec. 3.2, p. 9; Fig. 4a)

**Internal evidence.** In Fig. 4a the small HD-only features (near 2.19, 1.93 and 1.50 Å) are distinct mainly at 25 GPa. At higher pressure the change is a widening of the main line into shoulders and a broad base; no HD-only reflection grows as a resolved peak.

**Literature.** Broad, merged features are what stacking disorder produces (Salzmann et al. [C-016]).

**Alternatives.** Size and strain broadening would widen the CD (111) line too; the (220) and (311) lines also widen with pressure.

**Standard practice.** P-16: patterns on an expanded scale with background shown.

**Strongest reading.** Intensity on the shoulders of the 2.07 Å line grows relative to its sharp core as pressure rises.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a; C-016
- **Would settle it:** Expanded patterns around the HD-only reflections for all five pressures.
- **Summary:** What grows is breadth and shoulders, not identifiable HD peaks.

### C-06: peak-fit dominance at 25 and 50 GPa

**Claim (verbatim).** "CD reflections contribute more strongly to the fitted profile at 25 GPa, whereas HD reflections provide the dominant contribution at 50 GPa." (Sec. 3.2, p. 9; Fig. 4b)

**Internal evidence.** As drawn in Fig. 4b, CD holds about 61 % of the fitted area at 25 GPa and HD about 85 % at 50 GPa. The centres of the components labelled HD (100), (101) and CD (111) at 50 GPa do not sit at the positions Table 1 requires (C-02). At 50 GPa the (100):(002):(101) areas are about 1.1:1:0.4 where ordered HD gives about 1.8:1:1.

**Literature.** No reference is cited for the decomposition.

**Alternatives.** Four free broad profiles under one smooth envelope can be divided in many ways.

**Standard practice.** P-7, P-15: constrained positions and intensity ratios, with the fit parameters.

**Strongest reading.** The statement describes the drawn curves correctly; it does not show how much of each phase is present.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4b, Table 1
- **Would settle it:** A decomposition constrained to the refined lattice parameters, or its removal in favour of a full-pattern stacking-disorder fit.
- **Summary:** The drawn decomposition is inconsistent with the refined cells, so it does not support the phase assignment.

### C-07: steeper rise above 42 GPa

**Claim (verbatim).** "the increase in HD content is relatively gradual over 25–42 GPa, whereas it becomes much steeper over 42–50 GPa" (Sec. 3.2, p. 10; Fig. 4d)

**Internal evidence.** The step 42–50 GPa is 39.3 points against 10.2 over 25–42 GPa (Table 1). It rests on one sample at 50 GPa, and the refinement there is of the broadest pattern.

**Literature.** No independent data at these conditions were opened.

**Alternatives.** A hotter or colder run, a different spot, or a change in how the refinement shares intensity for very broad peaks could produce the step.

**Standard practice.** P-18: a point between 42 and 50 GPa and repeats at 50.

**Strongest reading.** The refined value at 50 GPa is much higher than at the other four pressures.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table 1
- **Would settle it:** Runs at 45–48 GPa and repeated 50 GPa runs.
- **Summary:** The jump is in the table; its reality rests on a single sample and model.

### C-08: cubic Raman line weakens

**Check.** In Fig. 4c a sharp line near 1330 cm⁻¹ at 25 GPa weakens at 32 and 36 GPa and is not resolved at 42 and 50 GPa.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4c
- **Summary:** Visible in the spectra.

### C-09: Raman assignment to HD modes

**Claim (verbatim).** "This is consistent with contributions from the Raman-active modes of HD, E2g, A1g and E1g" (Sec. 3.2, p. 9; Fig. 4c)

**Internal evidence.** Fig. 4c shows a broad continuum from about 1150 to 1500 cm⁻¹ with no resolved band at any of the three HD dashed lines. The lines are drawn near 1255 (E2g), 1320 (E1g) and 1375 cm⁻¹ (A1g).

**Literature.** The arXiv version of ref. [29] [C-004] quotes ideal-HD calculations near 1207–1221 (E2g), 1280–1310 (A1g) and 1329–1338 cm⁻¹ (E1g): the order of A1g and E1g is opposite to the figure and A1g differs by 65 cm⁻¹ or more. Raman weight near 1250 cm⁻¹ is also produced by stacking-disordered diamond (Murri et al. [C-017]). Experimental assignments elsewhere vary (Bai et al. [C-021] report 1243, 1326 and 1535 cm⁻¹).

**Alternatives.** Nanocrystalline or disordered sp³ carbon, stacking disorder without a discrete HD phase, and luminescence background can all give such a continuum.

**Standard practice.** P-12, P-21: fitted bands with stated reference frequencies.

**Reply from the paper and severity.** Sec. 3.2 offers the Raman spectra as further support for the XRD trend; the Abstract and Conclusions rest on the XRD refinement alone, and the loss of the sharp cubic line (C-08) stands. Removing the HD mode assignment changes no conclusion, so the finding is Minor.

**Strongest reading.** The spectra lose the sharp cubic line and become very broad as pressure rises, which indicates increasing disorder.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c; C-004; C-017
- **Would settle it:** UV-Raman or resolved, fitted bands at frequencies matching HD calculations.
- **Summary:** A featureless broad band cannot identify three HD modes, and the marked positions differ from the cited work's preprint.

### C-10: broadening like Chen

**Check.** Only the abstract of Chen et al. [C-001] could be opened, and it gives no linewidths. The paper shows no side-by-side comparison.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-001
- **Would settle it:** The Chen Raman spectra with fitted widths.
- **Summary:** The source spectra were not accessible.

### C-11: lattice parameters agree with literature

**Claim (verbatim).** "The refined lattice parameters, a = 2.516(5) Å and c = 4.155(2) Å, agree well with those reported in the literature." (Sec. 3.2, p. 10; Table 2)

**Internal evidence.** a agrees with all Table 2 entries within 0.004 Å. c = 4.155 Å lies between Bundy (4.12) and Yagi (4.171), a difference of 0.016 Å from the latter, about 2.7 combined standard uncertainties. The text writes 4.155(2) and the tables 4.155(3). At 25–42 GPa the same table series gives c = 4.114–4.119 Å.

**Literature.** Bundy and Kasper give 2.52 and 4.12 Å [C-006]. The preprint of ref. [29] quotes c = 4.178 Å (Yang) and 4.183 Å (Lai, and the 2003 refinement) for bulk samples [C-004], about 0.6 % above this work. Yagi et al. state that their room-temperature HD is not quenchable [C-018], so the Table 2 row attributed to them needs a check of which sample it describes.

**Alternatives.** Correlation between HD and CD parameters in overlapped broad peaks could bias c.

**Standard practice.** P-6, P-14.

**Strongest reading.** a agrees; c agrees to within about 1 % with the older values.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table 2; C-004; C-018
- **Would settle it:** Comparison with the recent bulk-HD values and the source table for the Yagi entry.
- **Summary:** Agreement is at the 1 % level; recent bulk values give a longer c and are not all compared.

### C-12: table of fractions and cells

**Claim (verbatim).** "The refined phase fractions and unit-cell parameters at all investigated pressures are summarized in Table 1." (Sec. 3.2, p. 9; Table 1)

**Internal evidence.** The table gives all five pressures. The CD parameter at 50 GPa is a = 3.593(7) Å at ambient pressure against 3.568(5) Å for the 25 GPa product, 0.7 % larger (about 2 % in volume) and 2.9 combined standard uncertainties apart. Fraction uncertainties are absent.

**Literature.** Diamond's ambient parameter is close to the 25 GPa value here; no source was opened to fix it more precisely.

**Alternatives.** An expanded cell may be real for defective nanodiamond, or may show that CD peak position is poorly constrained inside the broad profile.

**Standard practice.** P-3, P-14: comment on the expansion and add fraction uncertainties.

**Strongest reading.** The table reports the refinement outputs.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table 1
- **Would settle it:** Internal-standard measurement of the 50 GPa product and fraction uncertainties.
- **Summary:** The summary is there, but the 50 GPa cubic cell is anomalous and unexplained.

## Group C summary

- Verdicts: 3 Supported, 7 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-02, C-03
- Registry changes made in this phase: none
