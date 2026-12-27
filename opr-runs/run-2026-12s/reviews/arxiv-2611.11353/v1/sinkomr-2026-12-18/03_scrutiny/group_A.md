# Group A: Sample and crystal structure

### A-01: space group and site occupation

**Check.** Fig. 1a,b show Rietveld fits of the merged 2–6 K and the 55 K patterns in P2₁3 with Mn and Si on 4a, with Rwp 4.32 and 5.53 % and no unindexed peaks visible at the plotted scale. The B20 structure of MnSi is the standard one and the coordinates (0.1364 and 0.8455 in the opposite setting) agree with those quoted in [11] (xMn = 0.138, xSi = 0.845), read in this run (C-003). Powder data do not fix the hand of the structure, and the paper does not claim to.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Standard B20 structure; Rietveld fits and literature coordinates agree.

### A-02: refined structural parameters

**Claim (verbatim).** "With both sites fully occupied, the short-wavelength refinement gives xMn = 0.86358(9) and xSi = 0.15454(7), isotropic displacement parameters BMn = 0.103(9) and BSi = 0.094(8) Å2 , and a = 4.55109(7) Å." (Sec. III, p. 3)

**Internal evidence.** Fig. 1a (χ² = 3.928, Rwp = 4.32 %) and Table S4 (33 parameters, 3019 points). The values agree with Fig. 2 (a ≈ 4.5511 Å at 2–6 K, read from the 300 dpi crop, ±0.00002 Å). 1 − 0.86358 = 0.13642 and 1 − 0.15454 = 0.84546, within 0.002 of the 0.138 and 0.845 quoted in [11]. The refinement uses the paper's formal FullProf errors, which, as Table S3 says for the HR fits, "exclude uncertainties in the fixed wavelength and instrumental parameters". The same dataset family gives an absolute a that differs from the HR value (4.552745(25) Å, Table S3) by 0.00165 Å (3.6×10⁻⁴ relative, recomputed), which is 24 times the formal error of the HI value; the paper does not say why. Because the abstract says "formal", this affects the precision claim E-04, not these values as a description of the data.

**Literature.** [11] (C-003) lists xMn = 0.138, xSi = 0.845 and a = 4.558 Å (room temperature) for the same structure.

**Alternatives.** Site occupancy and B correlation: addressed by the matched occupancy refinement (A-04). Impurity phases: none visible in Fig. 1, but the 51.5° feature (F-01) shows that a minority phase exists in some campaigns; its effect on these parameters is not assessed.

**Standard practice.** χ² of 3–4 is not unusual for high-statistics data; the paper does not say whether the nuclear-refinement errors were scaled by √χ² (S3A calls them "formal FullProf uncertainties"), and the magnetic profile decomposition is explicitly not scaled (S4A). P-24 is the item for this. The values themselves do not carry a conclusion that depends on such a factor.

**Strongest reading.** The refinement values are the best fit of the model to the 2–6 K data, with formal errors only.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Values reproduce the literature structure and the figures; errors are formal only.

### A-03: peak widths at the resolution limit

**Check.** The HR refinements need a negative Caglioti U correction (−0.00382(35) and −0.00401(34) deg²); the paper states that these are empirical corrections and not negative strain (Table S3, Eq. S2). The statement is a description of a fit and is consistent with the numbers. It supports "no strain broadening" at the instrument's resolution only (Δd/d ≈ 1×10⁻³), not a limit on the 10⁻⁵ scale; the paper itself says so in S3A (E-03).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Widths are consistent with the NAC resolution; the quantity is a fit correction, as stated.

### A-04: near-stoichiometric sample

**Check.** Mn occupancy 0.965(14) with Si fixed (Table S4: χ² 3.9281 → 3.9247). The improvement is 0.0034 in χ² for one parameter on 3019 points (ΔS ≈ 10, about 3σ formal), the paper itself warns that correlated residuals persist, and the verdict "near-stoichiometric ... do not prove exact 1:1" is exactly what the data allow. The Mn deficit would change the nuclear F² of the {110}–{211} families by 2–3 % (recomputed: −3.4 %, −3.0 %, −3.2 %, −1.8 % for 3.5 % Mn vacancies), which is small against the other uncertainties in the moment (D-03).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The wording matches what the occupancy refinement shows and the paper states its limits.

## Group A summary

- Verdicts: 4 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01, A-02
- Registry changes made in this phase: none
