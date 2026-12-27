# Phase 3: Group B (structure, phase assemblage, composition, Raman), B-01 to B-11

Worker GB. Verdicts follow `references/rubric.json`. "Fig." numbers and page numbers are those of the arXiv v1 PDF. The Supplementary Information (Tables ZT1-ZT3, Figs. Z1-Z14) was not supplied. Ids C-010, C-011, C-012, C-014, C-004, C-005 are the Phase 4 files in `04_references/`; C-120 to C-122 were opened in this run.

## Measurements shared by the blocks

Values are read from the figure images (pixel measurement of marker and error-bar positions, axis calibrated on tick labels). "Bar" is the plotted error bar; the caption says only "error bars" (Fig. 2) and the paper does not say whether they are formal Rietveld esd, a repeat scatter or an inflated value. Significance n = difference / (bars of the two points added in quadrature), taking the bars as 1 sigma (an assumption).

**Fig. 2c-e and 9a (lattice).** Fig. 9a repeats the Fig. 2c values without bars. Error bars are present on all three panels. On c and V they are drawn inside the symbols and the earlier extraction "no visible error bars" should be corrected.

| | S1 174 | S2 348 | S3 522 | S4 696 | S5 870 | S6 1044 | S7 1131 | bar |
|---|---|---|---|---|---|---|---|---|
| a (A), +/-0.0002 | 3.9764 | 3.9764 | 3.9752 | 3.9760 | 3.9747 | 3.9743 | 3.9770 | +/-0.0004 |
| c (A), +/-0.0005 | 8.597 | 8.599 | 8.590 | 8.600 | 8.593 | 8.595 | 8.602 | +/-0.0011 |
| V (A^3), +/-0.01 | 135.93 | 135.96 | 135.74 | 135.96 | 135.76 | 135.76 | 136.06 | +/-0.026 |
| xact, +/-0.003 | 0.128 | 0.113 | 0.119 | 0.154 | 0.178 | 0.193 | 0.200 | +/-0.004 to 0.008 |

- a: S1 to S6 -0.0021 A (n = 3.7; da/a = -0.053 %); S1 to S5 -0.0018 A (n = 3.2); S5 to S6 -0.0004 A (n = 0.7, same within bars); S3 to S4 +0.0008 A (n = 1.4, not significant); S6 to S7 +0.0027 A (n = 4.8; +0.068 %). Lowest plotted point is S6 (1044 MPa); the dash-dot guide has its minimum near 950 MPa (read from Fig. 9a, +/-30 MPa). Total range 0.0027 A (0.07 %). Scatter about the mean: chi2/dof = 6.6; about a straight line through S1-S6: 1.4 (bars adequate for a).
- c: S1 to S6 -0.002 A (n = 1.3, not significant); S3 to S4 +0.010 A (n = 6.4); S2 to S3 -0.009 A (n = 5.8). Scatter about the mean: chi2/dof = 14.6; about a line through S1-S6: 13.8. The point-to-point jumps are about 7 times the bar, so either the c bars are too small or c differs between samples by more than they allow.
- V: S1 to S5 -0.18 A^3 (n = 4.8; dV/V = -0.13 %); S1 to S6 -0.17 (n = 4.6); S5 to S6 +0.01 (n = 0.2); S3 to S4 +0.215 (n = 5.8); S6 to S7 +0.29 (n = 8; +0.22 %). The lowest V is S3 (522 MPa), not S5 or S6; S3, S5, S6 agree within 0.02 A^3. Total range 0.32 A^3 (0.23 %). Of S1 to S6, 2ac*Da = -0.14 A^3 comes from a, so V repeats a, and the S3 to S4 jump in V comes from c (a^2*Dc = +0.16 A^3).
- Fig. 2f xact: S1 to S2 -0.015 (n = 2.7, a dip); S3 to S7 +0.081 (n > 8). S6 to S7 +0.007 (n = 0.6).

**Fig. 4b (Raman, cm^-1).** Bars read +/-0.05 for the smallest ones (marker-size limit, so n for those is a lower bound on the noise and an upper bound on significance).

| | S1 | S2 | S3 | S4 | S5 | S6 | S7 |
|---|---|---|---|---|---|---|---|
| Fe B1g | 209.30+/-0.60 | 209.73 | 210.15+/-0.15 | 209.70+/-0.27 | 210.55+/-0.15 | 210.47 | 209.63+/-0.30 |
| As A1g | 202.93+/-0.90 | 204.32 | 204.33+/-0.70 | 204.74+/-0.18 | 204.26+/-0.30 | 204.37+/-0.33 | 204.37+/-0.63 |
| Pr A1g | 164.62+/-0.22 | 164.93 | 163.90+/-0.17 | 164.72+/-0.07 | 163.78+/-0.36 | 164.43 | 164.83+/-0.20 |

Readings +/-0.05 cm^-1 (marker). Ranges: Fe 1.25 cm^-1 (0.6 %), As 1.81 (0.9 %, S1 only), Pr 1.15 (0.7 %). Fe: S2 to S5 +0.82 (n = 5), S5 to S7 -0.92 (n = 2.7), S1 to S5 +1.25 (n = 2.0); chi2/dof about the weighted mean 21. As: S1 to S2 +1.39 +/- 0.9 (n = 1.5); S2 to S7 range 0.48 cm^-1 (inside the bars); chi2/dof 1.3, so the "increase" is the single S1 point. Pr: S2 to S3 -1.03 (n = 5.8), S3 to S4 +0.82 (n = 4.5), zigzag; chi2/dof 11. Correlation (n = 7): Fe with a -0.91, with V -0.83, with xact +0.39; As with a -0.24, xact +0.32; Pr with V +0.87, with xact -0.04.

**Resolution, assumption.** The paper gives a LabRAM ARAMIS, 632.8 nm, 2400 grooves/mm, but no resolution or calibration standard. I assume an instrumental bandwidth of about 1 cm^-1 (not verified; no source opened). Line widths read from Fig. 4a (+/-2 cm^-1): Fe about 4-6, Pr about 12-15 cm^-1. Centre precision from a Lorentzian fit can be well below the bandwidth when the spectrum is stable (bars of 0.05-0.9 are of that order), but a shift is meaningful between samples only if the wavenumber scale is fixed to a few tenths of a cm^-1 between sessions; nothing says it was. Benchmark against [6] (C-010, ref_6.md, Fig. 2b read +/-0.5): nominal x = 0.30 gives Pr 162.3, As 204, Fe 211.3 cm^-1; the paper's S1-S7 span 163.8-164.9, 202.9-204.7, 209.3-210.6. The differences between the two nominally identical compositions (Pr +1.5 to +2.6, Fe -0.7 to -2.0 cm^-1) are as large as or larger than the whole within-series range (1.15-1.25 cm^-1).

**Fig. 2a (peak heights, pixel measure).** Patterns are normalised to the same main-peak height (61-62 px). PrOF peak near 27.1 deg: height 4-5 px (S1-S3), 6-7 px (S4-S6), 9 px (S7), +/-1 px, i.e. relative to the main peak about 0.07, 0.10, 0.15 (+/-0.02). FeAs peak near 34.6 deg: 2-3 px (S1-S6), 4 px (S7), at the limit of the reading. Peak height is not phase fraction.

**EDX arithmetic.** With O = 1-x in PrFeAsO(1-x)Fx, F is 0.75 wt% (x = 0.113), 0.84 (0.128), 1.17 (0.178), 1.32 (0.200), 1.98 (0.30 nominal), i.e. 2.8-5.0 at% of atoms. A bar of +/-0.005 in x is +/-0.03 wt%. Relative density against xact: r = 0.96 for S1-S5, r = 0.86 for S1-S7; from S5 to S7 density falls 5.8 points (54.3 to 48.5 %) while xact rises 0.022. xact against pressure: r = 0.98 for S3-S7.

**Size of the F effect on the lattice** (slopes from ref_7.md, computed from [8] Table 1, two points, nominal x, 5 K; da/dx = -0.035 A, dc/dx = -0.42 A, dV/dx = -9.1 A^3 per unit x). For Dxact = +0.065 (S1 to S6): predicted Da = -0.0023 A (observed -0.0021 +/- 0.0006), Dc = -0.027 A (observed -0.002 +/- 0.0016, 16 times too small), DV = -0.59 A^3 (observed -0.17 +/- 0.037). With the larger slope variants (-0.048, -0.054 A per x) the a prediction is -0.0031 to -0.0035 A (1.5-2 sigma from observed).

## Claim blocks

### B-01: P4/nmm main phase

**Check.** Fig. 2a shows the reflections of the Pr1111 pattern (101, 102, 110, 111, 112, 004, 200, 104, 211, 114, 212 labelled) with weak PrOF and FeAs lines, and Fig. 2b shows a Rietveld fit of S5 with a flat difference curve apart from the strongest peak. The same structure is reported for doped Pr1111 by [8] (neutron, nominal x = 0.15, P4/nmm) [C-012] and [7] (phase diagram, tetragonal for x above about 0.08) [C-011]. The refined cell (a about 3.975 A, c about 8.595 A) matches the undoped values in [8] to about 0.002 A. Nothing in the main text contradicts it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a-b; C-011; C-012
- **Summary:** Indexed pattern and S5 refinement fit tetragonal P4/nmm, as in earlier Pr1111 work.

### B-02: PrOF fraction

**Check.** The statement rests on Supplementary Fig. Z1 and Table ZT2, which were not supplied. The main-text Fig. 2a gives a rough check (see Measurements): the PrOF peak near 27 deg is clearly largest in S7 (relative height about 0.15 against 0.07-0.10), which agrees with the "slight increase" for S7; for S1-S6 the peak is 4-5 px in S1-S3 and 6-7 px in S4-S6, a rise of about 1.5 times at the limit of the reading, so "nearly unchanged" is neither confirmed nor excluded from the figure. Peak heights are not weight fractions.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Sec. III(a) p. 9; Fig. 2a
- **Would settle it:** Table ZT2 and Fig. Z1 with the Rietveld PrOF weight fractions and their esds for S1 to S7.
- **Summary:** The phase fractions are in the unsupplied SI; Fig. 2a shows only a larger PrOF peak at S7.

### B-03: FeAs fraction

**Check.** Same dependence on Fig. Z1 and Table ZT2. In Fig. 2a the FeAs peak near 34.6 deg is 2-3 px high for S1-S6 and 4 px for S7, at the pixel limit, so a steady rise with pressure across S1-S6 cannot be seen and only S7 looks larger. The text on p. 9 also says "FeAs fraction increased slightly" from 174 to 1044 MPa, which a pattern of peaks this small cannot show by eye.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Sec. III(a) p. 9; Fig. 2a
- **Would settle it:** Table ZT2 and Fig. Z1 with Rietveld FeAs weight fractions and esds per sample.
- **Summary:** The FeAs trend is in the unsupplied SI; the main-text patterns do not resolve it.

### B-04: a and V versus pressure

**Claim (verbatim).** "the lattice parameter a and unit-cell volume V decrease with increasing pelletization pressure up to an intermediate-pressure range (~900 MPa) before increasing at higher pressures" (Abstract; Sec. III(a), pp. 9-10; Fig. 2c-e; Fig. 9a; Conclusion)

**Internal evidence.** Numbers in Measurements. a falls from S1 to S6 by 0.0021 A (0.053 %, 3.7 sigma of the plotted bars) and is higher at S7 by 0.0027 A (4.8 sigma). V falls S1 to S5 by 0.18 A^3 (0.13 %, 4.8 sigma) and rises at S7 by 0.29 A^3 (8 sigma). But the minimum of a is S6 (1044 MPa), with S5 equal within bars, and the V minimum is S3 (522 MPa); V jumps back up at S4 by 5.8 sigma, from c. c shows no resolved trend. "Up to ~900 MPa" is not where either quantity is lowest; the turn is between 1044 and 1131 MPa and rests on one sample. The paper's text (p. 9) says a is minimal at S5-S6 and V "remains nearly unchanged between S5 and S6", and that the changes "may be comparable to the uncertainties".

**Literature.** [6] shows a falling with nominal x [C-010]; no pressure study exists to compare.

**Alternatives.** Composition (B-08); sample displacement or zero error between scans (no internal standard stated); sample-to-sample scatter with one sample per pressure (P-20); formal esd bars on c, V understated (chi2/dof 14-24).

**Standard practice.** Replicate samples, an internal standard, stated esd basis (P-3, P-26).

**Strongest reading.** a is lower by about 0.05 % at 870-1044 MPa than at 174-348 MPa and about 0.07 % higher at 1131 MPa; V follows a apart from scatter in c.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c-e; Fig. 9a; Sec. III(a) pp. 9-10
- **Would settle it:** Table ZT2 esds with an internal-standard check, or a repeat series.
- **Summary:** a decreases to a plateau at 870-1044 MPa (not ~900) and rises at 1131 MPa; V is non-monotonic and the turn rests on one sample.

### B-05: F contracts the lattice

**Check.** Standard. The numbers in [8] Table 1 give a contraction on F doping at 5 K, nominal x = 0.15: a -0.13 %, c -0.74 %, V -1.0 % (ref_7.md arithmetic) [C-012]; [6] shows a decreasing with nominal x from 3.981 A (x = 0.15) to 3.9625 A (x = 0.5) [C-010]. [7] reports no lattice parameters [C-011], so citing it for this statement is a citation-form error; the claim itself is established. The oxygen-deficient sample in [8] contracts equally, so the contraction is not specific to F.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2c-e; C-012; C-010
- **Summary:** Contraction on F doping is shown by [8] and [6]; [7] gives no lattice data.

### B-06: EDX F content increases with pressure

**Claim (verbatim).** "The actual fluorine-content derived from energy-dispersive X-ray spectroscopy (EDX) also increase with pelletization pressure" (Abstract; Sec. III(a), p. 10; Fig. 2f)

**Internal evidence.** Fig. 2f: S3 to S7 rises by 0.081 (more than 8 sigma of the bars), S1 is above S2 and S3 (dip, 2.7 sigma). The derived F is 0.75-1.3 wt%, and a bar of 0.005 is 0.03 wt%, far smaller than usual EDS accuracy for a light element, so the bars can only be counting or spot scatter. No standards, spectrum, region count or overlap treatment are given. The paper itself says xact is "a comparative compositional indicator", affected by porosity, surface, matrix and phase mix (p. 10, p. 26), but labels the axis "Actual" and writes "the actual fluorine content xact experimentally determined by EDX" (p. 15). The Conclusion keeps "EDX-derived" and "may have contributed", so the caveat is not dropped there.

**Literature.** [30] is the sole support and is read only at abstract level; it points to XPS for fluorine [C-014]. Newbury and Ritchie (abstract level) state very large systematic errors for rough or porous surfaces and large errors for standardless analysis [C-004]. The F Ka/Fe La overlap is recalled, unverified.

**Alternatives.** Surface roughness and porosity (xact and density co-vary, r = 0.96 for S1-S5, though not S5-S7); an Fe L overlap that grows with the FeAs fraction, which the paper reports rising with pressure; real F retention.

**Standard practice.** Standards or WDS, spectrum shown, several regions (P-5, P-25).

**Strongest reading.** The uncalibrated EDX F signal rises from S3 to S7; that F content rises is not established, and its absolute values (0.11-0.20 against 0.30 nominal) are unverified.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2f; Sec. III(a) p. 10; p. 26; C-014; C-004
- **Would settle it:** WDS or standards-based EDS F values with spectra for S1, S5, S7.
- **Summary:** The EDX F signal rises with pressure, but without standards it is not an established F content, as the paper itself says.

### B-07: F moves into PrOF above about 1000 MPa

**Claim (verbatim).** "These observations suggest that, at higher pelletization pressures (> ~1000 MPa), an increasing fraction of the fluorine may reside in the PrOF secondary phase rather than being incorporated into the superconducting Pr1111 lattice." (Sec. III(a), p. 11)

**Internal evidence.** Support is S7 only: a +0.0027 A and V +0.29 A^3 (Measurements), a larger PrOF peak in Fig. 2a (0.15 against 0.10), and xact flat (+0.007, 0.6 sigma). S6 (1044 MPa) has the lowest a and a PrOF peak like S5. Mass balance: undoing the S6 to S7 contraction takes Dx = 0.0027/0.035 = 0.08 (0.05 with -0.054 A per x), i.e. 0.5 wt% F (0.3), which PrOF (10.8 wt% F) holds at 4.7 wt% (3.1 wt%) extra PrOF; the PrOF weights are in the SI.

**Literature.** [16] (Azam et al., Sm1111 under high gas pressure; C-202, opened by Group F as an arXiv full text, where V and the SmOF content have an intermediate-pressure minimum with pressure held during heating) is cited for a similar result; not opened by this group.

**Alternatives.** Oxygen or F loss in the lattice with no PrOF change; strain; sample scatter (one sample at 1131 MPa); EDX not phase-resolved.

**Standard practice.** Phase-specific F analysis or refined F occupancy (P-8, P-25).

**Strongest reading.** S7 shows a larger lattice, a larger PrOF peak and an unchanged EDX F, compatible with F redistribution; this is a hypothesis the paper says it cannot establish.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Sec. III(a) p. 11; Fig. 2a, 2c-f
- **Would settle it:** Rietveld PrOF weight fractions (ZT2) and phase-resolved F analysis for S5-S7.
- **Summary:** S7 is compatible with F moving into PrOF but only one sample shows it and the phase weights are unseen.

### B-08: pressure influences F incorporation and phase formation

**Claim (verbatim).** "Overall, the correlations among xact, lattice parameters, and phase composition suggest that pelletization pressure influences fluorine incorporation in the superconducting Pr1111 lattice and phase formation of Pr1111 during subsequent heat treatment." (Sec. III(a), p. 11)

**Internal evidence.** Size check (Measurements): from S1 to S6 the a change (-0.0021 +/- 0.0006 A) matches what Dxact = +0.065 gives with the slope of [8] (-0.0023 A) [C-012, C-011]. c and V do not follow: Dc predicted -0.027 A, observed -0.002 +/- 0.0016; DV -0.59 against -0.17 A^3. In [8] F doping acts mainly along c (c shrinks 5.7 times as much as a in relative terms); the paper notes c varies little but not that this departs from F doping. The slope is a two-point estimate at nominal x; xact and a each move with density; a regression of a on xact gives -0.022 +/- 0.009 A per unit x for S1-S6 and -0.007 +/- 0.012 with S7 (ref_7.md).

**Literature.** [6] and [7] cited; [7] has no lattice data [C-011]; [6] uses nominal x [C-010].

**Alternatives.** Density/connectivity, oxygen content, strain, EDX artefacts (B-06); none excluded (P-8).

**Standard practice.** An independent F measurement per sample.

**Strongest reading.** a, xact, density and Tc co-vary, with a's size consistent with a change in F of 0.06; c and V do not support it, and the claim is a suggestion the paper itself qualifies.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c-f; Sec. III(a) p. 11; C-011; C-012
- **Would settle it:** Figs. Z3-Z4 plotted against [6] with c included, and a measured F content.
- **Summary:** a matches the size expected from the EDX change, but c and V do not, and no measurement separates F from other causes.

### B-09: modest Raman variations

**Check.** Fig. 4b: Fe B1g range 1.25 cm^-1 (0.6 %), As A1g 1.8 (0.9 %, all from the S1 point with bar +/-0.9; flat within bars from S2), Pr A1g 1.15 (0.7 %). Variations are small against the frequencies and against the 12-15 cm^-1 width of Pr A1g, and smaller than the 0.7-2.6 cm^-1 offsets from [6] at the same nominal composition [C-010]. "Modest" is correct. The calibration and bar origin are not stated, which does not alter a statement that the changes are small.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4b; C-010
- **Summary:** Shifts are 0.6-0.9 % of frequency; the paper describes them as modest.

### B-10: mode assignment

**Check.** The cited works give: SmOFeAs 170 (A1g, Sm), 201 (A1g, As), 208 (B1g, Fe) cm^-1 and LaOFeAs 162 (A1g, La), 208 (A1g, As), 201 (B1g, Fe) [C-120, arXiv v1, polarised single microcrystals]; SmFeAsO 170, 201, 208, with calculated 177, 203, 224 [C-121]; SmFeAsO 170-171, 201-202, 210 at 300 K [C-122]. The paper's 164 / 204 / 209-210 lie between these in order A1g, A1g, B1g, as in Sm; the out-of-plane character is as in [C-120]. Limits: the cited works are on undoped Sm and La, not Pr or F-doped; in La the As and Fe lines swap order relative to Sm and for Pr (between them) the two lines could lie close, so the doublet assignment rests on analogy and not on polarisation in unpolarised polycrystalline spectra.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a; C-120; C-121; C-122
- **Summary:** Energies and symmetries match the Sm/La literature, by analogy for Pr.

### B-11: concurrent evolution as evidence of local environment

**Claim (verbatim).** "the concurrent evolution of the lattice parameters, the EDX-derived average fluorine content xact, and Raman-active phonon frequencies provides complementary qualitative evidence of pelletization-pressure-dependent changes in the local structural and chemical environment of Pr1111." (Sec. III(c), p. 14)

**Internal evidence.** Correlations over S1-S7 (Measurements): Fe B1g with a -0.91, with V -0.83, with xact +0.39; As with xact +0.32; Pr A1g with xact -0.04, with V +0.87. No mode tracks xact. The Fe shift follows the lattice: from S2 to S5, dV/V = -0.15 % predicts +0.3 to +0.6 cm^-1 for a Grueneisen parameter of 1-2 (assumed, no source), observed +0.82 (5 sigma). At S7 Fe falls back 0.9 cm^-1 as a rises. As changes only at S1 (n = 1.5). Pr zigzags by 5 sigma between points, which no trend shows. So the Raman data show a small, mainly structural response; chemical environment is not distinguished.

**Literature.** [6] reports Pr softening and Fe hardening with F [C-010]; the signs fit, the sizes are untested.

**Alternatives.** Volume effect alone; local laser heating at 140 uW in porous samples (Fe B1g moves 5 cm^-1 between 300 and 90 K in SmFeAsO [C-122], so 1 cm^-1 is about 40 K; my estimate P/(4 k r) for 140 uW, k = 1-5 W/m/K, r = 1-1.5 um gives 5-35 K, all assumed); uncalibrated scale.

**Standard practice.** Calibration and bar basis (P-5).

**Strongest reading.** The Fe B1g mode varies by about 1 cm^-1 together with a and V: structural evidence, as the paper's "qualitative" wording implies.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b; Figs. 2c-f; Sec. III(c) p. 14; C-010; C-122
- **Would settle it:** Raman with a stated calibration on at least two pellets per pressure, set against an independent F measurement.
- **Summary:** Fe and Pr modes co-vary with a and V; no mode tracks xact, so chemical change is not shown.

## Group B summary

- Verdicts: 4 Supported (B-01, B-05, B-09, B-10), 5 Partially Supported (B-04, B-06, B-07, B-08, B-11), 0 Unsupported, 0 Contradicted, 2 Cannot Evaluate (B-02, B-03)
- Claims that other groups depend on: B-04 (the lattice evidence for headline claim 8: only S7 shows larger a, S6 has the lowest a), B-06 and B-08 (E-05, the F-incorporation reading of the Tc gain)
- Registry changes made in this phase: none. Recommended: correct the Phase 0 note on Fig. 2d-e (error bars exist, inside the symbols); keep B-06 non-headline.

## Citations used in this file

```json
[
  {
    "id": "C-010",
    "reference": "P. Singh, K. Kwatek, T. Zajarniuk, T. Palasyuk, C. Jastrzebski, A. Szewczyk, S. J. Singh, Electronic phase diagram and enhanced superconductivity in fluorine-doped PrFeAsO1-xFx (arXiv v1 title: Complete electronic phase diagram and enhanced superconductivity in fluorine-doped PrFeAsO1-xFx), J. Alloys Compd. 1072, 188942 (2026)",
    "identifier": "doi:10.1016/j.jallcom.2026.188942",
    "url": "https://arxiv.org/pdf/2602.07481 (arXiv:2602.07481 v1; record at https://api.crossref.org/works/10.1016/j.jallcom.2026.188942)",
    "used_for": [
      "B-04",
      "B-05",
      "B-09",
      "B-11",
      "B-08"
    ],
    "access": "full_text",
    "status": "confirmed",
    "error": null,
    "quote": "The corresponding slopes of the irreversibility field (dHirr/dT) are –1.3 T/K and –1.0 T/K for x = 0.3 and x = 0.35, respectively.",
    "note": "Opened the arXiv v1 full text with its Supplementary Information; the published version was not opened. The source supports F-07 and the Hirr slope as written and F-02 and F-05 only in part (see ref_6.md, citation verdict: Supports in part). Crossref record matches; the arXiv title differs from the published title."
  },
  {
    "id": "C-011",
    "reference": "C. R. Rotundu, D. T. Keane, B. Freelon, S. D. Wilson, A. Kim, P. N. Valdivia, E. Bourret-Courchesne, R. J. Birgeneau, Phase diagram of the PrFeAsO1-xFx superconductor, Phys. Rev. B 80, 144517 (2009)",
    "identifier": "doi:10.1103/PhysRevB.80.144517",
    "url": "https://arxiv.org/pdf/0907.1308v1",
    "used_for": [
      "B-01",
      "B-05",
      "B-08"
    ],
    "access": "full_text",
    "status": "confirmed",
    "error": null,
    "quote": "The optimal doping is x≈0.15 when TC =47 K, while the maximum solubility of fluorine in PrFeAsO1−x Fx is reached around x=0.22.",
    "note": "arXiv v1 full text read (published PRB version not opened). Supports P4/nmm, Tc about 47 K, plateau 45-47 K for x 0.15-0.225, WDS-measured x. Reports NO lattice parameters a, c, V versus x, so it does not support the lattice-contraction statement (B-05, B-08). Citation verdict: supports in part."
  },
  {
    "id": "C-012",
    "reference": "J. Zhao, Q. Huang, C. de la Cruz, S. Li, J. W. Lynn, M. D. Lumsden, Z. A. Ren, J. Yang, X. Shen, X. Dong, Z. Zhao, P. Dai, Lattice and magnetic structures of PrFeAsO, PrFeAsO0.85F0.15, and PrFeAsO0.85, Phys. Rev. B 78, 132504 (2008)",
    "identifier": "doi:10.1103/PhysRevB.78.132504",
    "url": "https://arxiv.org/pdf/0807.4872v1",
    "used_for": [
      "B-01",
      "B-05",
      "B-08"
    ],
    "access": "full_text",
    "status": "confirmed",
    "error": null,
    "quote": "The tetragonal P4/nmm structure can describe the diffraction pattern very well, as is the case for all the other highly doped FeAs-based superconductors.",
    "note": "arXiv v1 full text read. Neutron diffraction on high-pressure-synthesized samples; Table 1 gives a, c for parent (175 K) and x=0.15 (5 K). Supports P4/nmm and, by its numbers, contraction on F doping. Contains nothing on density, grain connectivity or microstructure, so it does not support the use in E-07. Citation verdict: supports in part."
  },
  {
    "id": "C-014",
    "reference": "S. Kaciulis, A. Mezzi, C. Ferdeghini, A. Martinelli, M. Tropeano, Chemical composition of superconducting SmFeAsO doped with fluorine, Surf. Interface Anal. 42, 692-695 (2010)",
    "identifier": "doi:10.1002/sia.3217",
    "url": "https://api.crossref.org/works/10.1002/sia.3217; https://api.openalex.org/works/doi:10.1002/sia.3217",
    "used_for": [
      "B-06"
    ],
    "access": "abstract",
    "status": "corrected",
    "error": "Paper cites 'Mezzi et al.'; the DOI record lists Kaciulis first and Mezzi second (the other authors are Ferdeghini, Martinelli, Tropeano). Mezzi is an author, so the work is the intended one; only the first-author attribution is wrong.",
    "quote": "The samples were also characterized by resistivity measurements and SEM-Energy Dispersive Spectroscopy (EDS) analysis.",
    "note": "Abstract also states that surface composition and chemical states were measured by XPS before and after Ar sputtering and that the in-depth distribution of fluorine was revealed; some samples were pressed and sintered at 1300 C. No fluorine content value or accuracy statement is in the abstract. Full text not reachable."
  },
  {
    "id": "C-004",
    "reference": "D. E. Newbury, N. W. M. Ritchie, Is scanning electron microscopy/energy dispersive X-ray spectrometry (SEM/EDS) quantitative?, Scanning 35, 141-168 (2013)",
    "identifier": "doi:10.1002/sca.21041",
    "url": "https://api.openalex.org/works/doi:10.1002/sca.21041 (abstract); record at https://api.crossref.org/works/10.1002/sca.21041",
    "used_for": [
      "B-06"
    ],
    "access": "abstract",
    "status": "confirmed",
    "error": null,
    "quote": "EDS spectrometers have such a large volume of acceptance that apparently credible spectra can be obtained from specimens with complex topography",
    "note": "Abstract only. Topography: the abstract says such specimens give 'very large systematic errors, often a factor of ten or more'. Standardless analysis: 'subject to much broader systematic errors' and 'do not have sufficient accuracy to solve critical problems, e.g. determining the formula of a compound'. Peak overlap: with the k-ratio protocol SEM/EDS can match WDS 'even when severe X-ray peak overlaps occur, provided sufficient counts are recorded'. Light elements: the abstract only says all elements except H, He and Li can be quantified; it gives no light-element (fluorine) accuracy figure. The F K-alpha and Fe L-alpha energies are not stated in any source opened in this run."
  },
  {
    "id": "C-120",
    "reference": "V. G. Hadjiev, M. N. Iliev, K. Sasmal, Y.-Y. Sun, C. W. Chu, Raman spectroscopy of RFeAsO (R=Sm, La), Phys. Rev. B 77, 220505(R) (2008) (arXiv v1 title: Raman phonons in ReOFeAs (Re= Sm, La))",
    "identifier": "arXiv:0804.2285",
    "url": "https://arxiv.org/pdf/0804.2285 (record: https://api.crossref.org/works/10.1103/PhysRevB.77.220505)",
    "used_for": [
      "B-10"
    ],
    "access": "full_text",
    "status": "confirmed",
    "error": null,
    "quote": "162 cm−1 (A1g , La), 208 cm−1 (A1g , As), 201 cm−1 (B1g , Fe), 316 cm−1 (B1g , O) for LaOFeAs.",
    "note": "Read arXiv v1 (3 pages); the published PRB version was not opened. Identity with PRB 77 220505(R) inferred from the author list, identical mode energies and the arXiv number given for it in Marini et al.; the published title differs from the v1 title. SmOFeAs: 170 (A1g, Sm), 201 (A1g, As), 208 (B1g, Fe) cm-1. Undoped Sm and La only; polarised spectra of microcrystals."
  },
  {
    "id": "C-121",
    "reference": "C. Marini, C. Mirri, G. Profeta, S. Lupi, D. Di Castro, R. Sopracase, P. Postorino, P. Calvani, A. Perucchi, S. Massidda, G. M. Tropeano, M. Putti, A. Martinelli, A. Palenzona, P. Dore, The optical phonon spectrum of SmFeAsO, EPL 84, 67013 (2008)",
    "identifier": "doi:10.1209/0295-5075/84/67013",
    "url": "https://arxiv.org/pdf/0810.2176v1 (record: https://api.crossref.org/works/10.1209/0295-5075/84/67013)",
    "used_for": [
      "B-10"
    ],
    "access": "full_text",
    "status": "confirmed",
    "error": null,
    "quote": "Three lines are evident, at frequencies (170, 201 and 208 cm−1 ) which coincide with those reported in a previous room temperature Raman study",
    "note": "arXiv v1 read. Table I: SmFeAsO A1g (RE+As) 170 and 201, B1g (Fe) 208 cm-1; calculated 177, 203, 224 (Sm) and 184, 205, 224 (La). The paper's reference list prints the page as 6701 (article 67013): citation form only."
  },
  {
    "id": "C-122",
    "reference": "L. Zhang, P. F. Guan, D. L. Feng, X. H. Chen, S. S. Xie, M. W. Chen, Spin-dependent electron-phonon interaction in SmFeAsO by low-temperature Raman spectroscopy, J. Am. Chem. Soc. 132, 15223-15227 (2010)",
    "identifier": "doi:10.1021/ja104847q",
    "url": "https://arxiv.org/pdf/1009.5050v2 (record: https://api.crossref.org/works/10.1021/ja104847q)",
    "used_for": [
      "B-10",
      "B-11"
    ],
    "access": "full_text",
    "status": "confirmed",
    "error": null,
    "quote": "phonons that arise from axial motion of Sm (A1g, 171cm-1), As (A1g, 201cm-1), Fe (B1g, 210 cm-1) and O (B1g, 347 cm-1)",
    "note": "arXiv v2 read. Table 1: SmFeAsO 300 K 170 (A1g), 202 (A1g), 210 (B1g); 90 K 175, 203, 215 cm-1, so Fe B1g hardens about 5 cm-1 on cooling 300 to 90 K (used for the heating estimate in B-11; the change spans the magnetic transition)."
  }
]
```
