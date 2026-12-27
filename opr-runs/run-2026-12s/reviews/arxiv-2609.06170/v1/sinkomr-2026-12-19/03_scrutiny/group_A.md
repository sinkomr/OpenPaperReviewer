# Group A: Samples and measurements

### A-01: Sample set and thickness range

**Claim (verbatim).** "We synthesize Cu, Ru, W, Mo, Co, and Ir thin films with thicknesses ranging from 5 to 100 nm by physical vapor deposition (PVD)." (SI p. 5)

**Internal evidence.** The range holds for Ir, Mo, Co (four-point-probe points at 5 and 10 nm in Fig. S5; SSTR only at 25, 50, 100 nm) and, from the full text of [15] [C-005], for Ru (5-100 nm) and W (3-101 nm). It does not hold for Cu: the Cu films were 27 nm to 5 µm [C-001]. The main text (p. 2) gives 25-100 nm, Figs 2b and 3 show 20-118 nm, and nothing states how many independent samples were made per thickness. Film characterization (composition, phase, grain size, roughness, thickness calibration) is absent for the new films.

**Literature.** [C-001], [C-005] agree with the sample descriptions for Cu, Ru, W.

**Alternatives.** Not applicable.

**Standard practice.** Characterization of films whose conductivity ranking is the result (P-16, P-20) is expected; not given for Ir, Mo, Co.

**Strongest reading.** Films of Ir, Mo, Co (5-100 nm) and Ru, W were made by PVD; Cu films span 27 nm to 5 µm; the thermal data reported span 20-118 nm.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SI p. 5, p. 2, Fig. S5; C-001; C-005
- **Would settle it:** a table of samples (metal, thickness, substrate, anneal, number of films) with the characterization of the new films.
- **Summary:** The 5-100 nm range holds for Ir, Mo, Co, Ru, W but not Cu (27 nm-5 µm), and text and SI disagree on the range.

### A-02: SSTR sensitivity to the in-plane conductivity

**Claim (verbatim).** "These results demonstrate that the chosen SSTR configuration provides sufficient sensitivity to accurately determine the in-plane thermal conductivity of Ir, Mo, and Co thin films." (SI p. 9)

**Internal evidence.** Fig. S3 gives the sensitivity S(κ∥) ≈ 0.015 at 25 nm, ≈0.04-0.05 at 50 nm and ≈0.065-0.07 at 100 nm, against S(κ_SiO2) ≈ 0.10-0.11, ≈0.09 and ≈0.06 at the same thicknesses, computed with κ∥ = 145, 124, 99 W/m·K, 1.5-3 times the measured values at 100 nm (49, 51, 67; Fig. S5: ratios 2.96, 2.43, 1.48), so the true sensitivity is lower. Calculation: at 25 nm a 3% error in κ_SiO2 (the budget in Table S1) maps onto a κ∥ error of about 0.03 × 0.10/0.015 ≈ 20%. The error bars in Fig. S5, read from the plot, are ±45-50% at 25 nm, ±22% at 50 nm and ±15-18% at 100 nm. The paper says (p. 10) the uncertainty is larger below 50 nm. The lateral sheet conductance of the Al/Ti transducer (≈115 × 20 nm + 17.5 × 60 nm ≈ 3.4e-6 W/K, calculation from Table S1) exceeds that of a 25 nm film at 60 W/m·K (1.5e-6 W/K). Panel (c) of Fig. S3 is labelled "Ir".

**Literature.** [C-004] describes the method; [C-005] states that SSTR on Ru loses sensitivity at ≤30 nm and on W near 22 nm with the same transducer.

**Alternatives.** Not applicable.

**Standard practice.** Sensitivity should be computed at measured values (P-24) and the uncertainty carried forward (P-3).

**Strongest reading.** κ∥ is determined to about ±15-20% at 100 nm and ±22% at 50 nm, and only to about ±45-50% at 25 nm.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SI Figs S3, S5, Table S1; C-005
- **Would settle it:** Fig. S3 recomputed at the measured κ∥ with the transducer and TBR parameters included.
- **Summary:** "Accurately" holds at 50-100 nm; at 25 nm the sensitivity is small and the uncertainty about ±45-50%.

### A-03: Uncertainty budget of the thermal conductivity

**Claim (verbatim).** "The total uncertainty reported in the thermal conductivity is calculated using Eq. S15, combining the fitting residual, spot-to-spot measurement variability, and propagated uncertainties in the thermophysical properties and thermal boundary resistances listed in Table S1." (SI p. 10)

**Internal evidence.** Eq. S15 is a quadrature sum. Table S1 lists the inputs and their perturbations (3-5% on SiO2, Al, Ti, Si; 50% on TBR and on the assumed cross-plane κ; 3% on thickness), but contains no SSTR uncertainties although SI p. 8 says they "are reported in Table S1"; they appear only as error bars in Fig. S5. There is no uncertainty at all on σ (probe spacing, thickness, geometric factor are not described), none on Figs 2b and 3 (captions: "nominal" values), and none on κσ. The residual threshold is 2.0% in Fig. S4 and the text, 1.5% in the TDTR text and caption of Fig. S2, while Fig. S2b draws two lines at ≈2.0% and ≈2.4%. The number of independent films and the number of spots per film are not stated. The SI (p. 10) says that the larger uncertainties below about 50 nm arise from the reduced SSTR sensitivity, but the main text ranks the metals at 25-30 nm without error bars or that remark, so the conclusions go on to ignore the stated limitation and the cap for limitations the paper states does not apply (Phase 7 defence pass).

**Literature.** The method follows [C-004].

**Alternatives.** Not applicable.

**Standard practice.** Uncertainty on each headline quantity and its propagation into derived products (P-3, P-4); GUM-style budget.

**Strongest reading.** An uncertainty budget exists for the SSTR κ∥ values and is plotted in Fig. S5; no uncertainty is stated for σ, κσ or the normalized quantity on which the main-text comparisons rest.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: SI p. 8, p. 10, Table S1, Fig. S5; Figs 2b, 3 captions
- **Would settle it:** error bars on every point of Figs 2b and 3 from propagation of the κ and σ uncertainties (plus a table of values).
- **Summary:** The κ uncertainty is derived and plotted only in Fig. S5; σ, κσ and every main-text comparison carry none, although it is ±45-50% at 25 nm.

### A-04: Measured κ exceeds the Wiedemann-Franz value

**Claim (verbatim).** "For all three metals, the SSTR-measured thermal conductivity consistently exceeds the electronic contribution estimated from the Wiedemann–Franz relation." (SI p. 10)

**Internal evidence.** Fig. S5 values (read, ±3 W/m·K; SSTR with its bar / WF): Ir 60 (32-86)/27, 61 (46-75)/31, 49 (40-58)/35; Mo 57 (30-83)/38, 62 (48-77)/42, 51 (46-59)/43; Co 57 (28-86)/55, 72 (56-88)/58, 67 (56-78)/63 at 25, 50, 100 nm. All nine central values are above κ_e. The WF values carry no uncertainty (σ and thickness uncertainties are not given). For Co (all thicknesses) and Mo at 25 nm the κ_e lies inside the SSTR bar; Ir (all) and Mo (50, 100 nm) lie above the bar edge.

**Literature.** [C-006] computes κ_ph of Co at 12 W/m·K (15% of total); [C-012] gives 37 W/m·K for Mo; [C-005] reports Ru and W phonon parts at 25.5 and 47.1 W/m·K. These sizes are compatible with excesses of 4-33 W/m·K here.

**Alternatives.** A systematic SSTR offset (transducer, SiO2, TBR inputs) or a Lorenz number above L0 in grain-boundary-rich films would give the same excess; the paper does not test these.

**Standard practice.** Compare with uncertainties on both sides (P-26).

**Strongest reading.** SSTR κ is above the WF estimate for Ir at all thicknesses and for Mo at 50 and 100 nm; for Co and for Mo at 25 nm the two agree within the SSTR uncertainty.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI Fig. S5; C-006; C-012; C-005
- **Would settle it:** κ_e with propagated σ and thickness uncertainty plotted in Fig. S5.
- **Summary:** All central values lie above κ_e, but only Ir (all) and Mo (50, 100 nm) clear the plotted bars; Co does not.

### A-05: TDTR fits

**Claim (verbatim).** "Representative fits for the 100 nm Ir, Mo, and Co films are presented in Fig. S2a, demonstrating excellent agreement between the measured response and the model." (SI p. 8)

**Internal evidence.** Fig. S2a shows close fits; minimum residuals ≈1.1-1.2% (Fig. S2b). The text says multiple (κ∥, TBR) combinations fit comparably, so the TDTR κ∥ is poorly determined: Table S1 gives 16.35 ± 12.4, 28.18 ± 15.6, 31.77 ± 15.8 W/m·K (50-76%). These are 1.8-3 times below the SSTR values of the same 100 nm films (ratios 3.0, 1.8, 2.1) (49, 51, 67; bars 40-58, 46-59, 56-78) with non-overlapping ranges, and below the WF electronic values from four-point probe (35, 43, 63), which a total κ should not be. The paper does not mention the disagreement. The TDTR-fitted TBRs (1.33, 1.33, 3.11 m²K/GW) are inputs to the SSTR model (50% uncertainty propagated). Fig. S3 does not show the SSTR sensitivity to the TBR.

**Literature.** [C-004] does not address this.

**Alternatives.** TDTR on these films is insensitive to κ∥ (paper, p. 8: "insufficient" below 50 nm; the text claims adequacy only at 100 nm).

**Standard practice.** Two techniques measuring the same film should agree or the difference be explained (P-25).

**Strongest reading.** The fits describe the TDTR curves well; the κ∥ and TBR they return are weakly constrained and do not agree with SSTR.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI Table S1, Figs S2, S5
- **Would settle it:** the SSTR sensitivity and fit result when the Ti/metal TBR is varied across its uncertainty.
- **Summary:** Fits are good, but TDTR κ∥ is 1.8-3 times below SSTR and 1.5-2.1 below WF values and the TBR derived from it feeds the SSTR model.

### A-06: Cu, Ru and W data are reused from earlier studies

**Check.** The full texts of [4] [C-001] and [15] [C-005] confirm the Cu data (27-118 nm PVD films on 3 nm Ta, SSTR and four-point probe) and the Ru and W data (Ru 5-100 nm on SiO2; W 3-101 nm on 3 nm Ta). [C-005] states that SSTR sensitivity is lost for Ru at ≤30 nm and for W below ≈22 nm, so the Ru point at ≈30 nm and the W point at ≈20 nm of Fig. 2b sit at or beyond that stated limit.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The earlier studies contain the Cu, Ru, W data used; two thin points sit at their stated sensitivity limits.

### A-07: W labelled barrierless

**Claim (verbatim).** "(c) Effective κeffσeff values for barrierless Ru, W, Co, Mo, and Ir thin films, demonstrating their transport performance in the absence of adhesion and diffusion-barrier layers." (Fig. 3 caption, p. 4)

**Internal evidence.** SI p. 5: "Cu and W films are deposited on 3 nm Ta/100 nm SiO2/Si substrates", Ru, Mo, Co, Ir directly on SiO2. W is therefore measured with a Ta layer underneath, yet plotted in the barrierless panel; [C-005] confirms W on 3 nm Ta. The text says the Ta contribution is excluded "unless otherwise noted" but not how for the measured W (or Cu) data, nor whether Ta alters W's phase or grain structure.

**Literature.** [C-005].

**Alternatives.** Not applicable.

**Standard practice.** Label sample sets by what was measured (P-16).

**Strongest reading.** Fig. 3c shows Ru, Co, Mo, Ir measured without a liner and W measured on a 3 nm Ta layer with the Ta conductance removed.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SI p. 5, Fig. 3 caption; C-005
- **Would settle it:** a W film on SiO2 without Ta, or the stated treatment of the Ta layer.
- **Summary:** W was deposited on 3 nm Ta, so "barrierless W" in Fig. 3c contradicts the SI.

## Group A summary

- Verdicts: 1 Supported, 5 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02, A-03, A-04, A-06
- Registry changes made in this phase: none
