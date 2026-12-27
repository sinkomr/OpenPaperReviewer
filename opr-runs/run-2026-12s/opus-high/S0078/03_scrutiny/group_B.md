# Group B: Process-to-yield mapping

Passages re-read: pp. 8–9 (Sec. II B, first half), pp. 19–20 (fabrication, characterization), pp. 23–25 (KDE yields, Table II, Fig. 9), SI pp. 2–3 (Fig. S2). Fig. 5 and Fig. 9 were read from 300-dpi crops (values in `00_extraction.md`).

### B-01: r, P and t are the three most influential variables

**Claim (verbatim).** "…a sensitivity analysis (cf. Section V B), which identifies the three most influential variables governing device variability: radial device position on the wafer rwafer , sputtering power PSiOx and deposition time tSiOx ." (p. 8)

**Internal evidence.** Fig. 9: (ΔY)max ≈ 15 % for r_wafer (± RMS across the seven clusters ≈ 7–23 %), ≈ 6 % for t_SiOx (2–10 %), ≈ 5.5 % for P_SiOx (1–10 %), then t_measure ≈ 2 %, t_deg ≈ 1.8 %, U_sweep ≈ 1.5 %, A_device ≈ 0.8 %, gas ratio ≈ 0. The ranking among the eight recorded parameters is as stated, and r_wafer clearly leads. The sensitivity is a marginal one, computed "while marginalizing over all remaining dimensions" (p. 24). In a data set "sampled highly non-uniformly during approximately three years of empirical process optimization" (p. 23), process parameters are likely correlated with each other and with calendar time, so a marginal effect of P or t can carry the effect of whatever co-varied with it. The Cu interlayer time (1.3–1.9 s, p. 20), layer thicknesses and the calendar date are not among the eight parameters, so "most influential variables governing device variability" is a ranking within the recorded set only.

**Alternatives.** Confounding by co-varying or unrecorded parameters (Cu loading, thickness profile, chamber state): not excluded (P-8).

**Standard practice.** P-20/P-21: the number of wafers behind each parameter level and uncertainty on (ΔY)max; P-25: wafer-grouped validation.

**Strongest reading.** Among the eight recorded parameters, radial position has the largest marginal effect on regime yields; power and deposition time come next, ahead of measurement-protocol parameters.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 9; pp. 20, 23–24
- **Would settle it:** the same analysis with Cu deposition time and wafer date added, and conditional (not marginal) sensitivities
- **Summary:** Fig. 9 ranks r, t and P highest among the eight recorded parameters; influence on variability in general is not shown.

### B-02: Yields depend strongly on position and conditions

**Check.** Fig. 5: at 200 W/50 s the capacitive fraction falls from ≈ 51 % at r ≈ 2 mm to ≈ 7 % at r ≈ 50 mm; at 125 W/50 s leakage falls from ≈ 34 % to ≈ 6 %. Changes of this size are larger than any plausible reading or KDE uncertainty, though no uncertainty is shown (P-3).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 5 shows tens-of-percent changes in regime fractions with radius and between conditions.

### B-03: Variability within and across wafers at identical settings

**Check.** Fig. S2 shows several regimes interleaved on single wafers, and wafers (a) and (c), both 125 W/50 s, look very different (c is mostly leakage in the centre). The observation is shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. S2 shows mixed regimes within wafers and different maps for two wafers at the same nominal settings.

### B-04: Within-wafer variability indicates a stochastic contribution

**Claim (verbatim).** "The pronounced within-wafer variability indicates a substantial stochastic contribution to the switching behavior." (p. 8)

**Internal evidence.** Within-wafer variability is shown (B-03). That it is stochastic, rather than deterministic variation in variables the analysis does not record, is not shown. Three recorded facts point to unrecorded structure: (i) U_sweep "varied between 1–1.8 V depending on device behavior and measurement protocol" (p. 20), so the protocol itself depends on the outcome; (ii) wafers (a) and (c) of Fig. S2, at the same nominal P and t, differ grossly, which indicates wafer-level variables beyond P and t; (iii) the KDE marginalizes over t_deg, t_measure and U_sweep rather than conditioning on them (p. 25). Against this, Fig. S2 (SI p. 3, panels a, b, d, e) shows regimes interleaved from one device to the next, which smooth wafer-scale gradients (thickness, Cu loading, chamber state) cannot produce: neighbouring devices share them. So a large device-scale component of the within-wafer variability is not explained by any smooth or wafer-level variable, recorded or not (Phase 7 defence pass). What remains untested is its origin: intrinsic switching stochasticity, device-level fabrication or probing differences, the outcome-dependent protocol, or label noise between neighbouring classes of a continuous landscape (A-05).

**Literature.** The same group reports that SiOx and Cu thickness gradients on a 4-inch wafer determine switching behaviour in this stack: "The findings highlight the importance of SiOx and Cu thickness in determining switching behavior" [C-003, abstract]. Local thickness and Cu loading are deterministic, position-dependent variables absent from the analysis.

**Alternatives.** Smooth local thickness or Cu-loading variation: excluded for the device-scale interleaving (Fig. S2), not for the radial part. Lithography or probing variation, protocol differences, classification noise at class boundaries: not excluded by a measurement.

**Standard practice.** P-8, P-13: separating intrinsic stochasticity from unrecorded variables needs repeated measurement of the same device and nearest-neighbour correlation analysis on wafer maps, or a measured thickness map.

**Strongest reading.** At fixed recorded process parameters and radius, regime assignment varies from neighbouring device to neighbouring device; neither the eight recorded variables nor any smooth wafer-scale variable determines it. "Stochastic" holds in that sense; whether the variation is intrinsic to switching is not separated from device-level protocol and classification effects.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S2 (SI p. 3); p. 20 (U_sweep chosen by device behaviour); C-003
- **Would settle it:** a spatial autocorrelation analysis of regime labels on each wafer, plus repeated cycling of the same devices, against a measured thickness map
- **Summary:** Device-to-device interleaving (Fig. S2) rules out smooth gradients as its cause; its intrinsic origin versus protocol or label noise is untested.

### B-05: Resistive fractions fall with deposition time everywhere

**Claim (verbatim).** "Resistive device fractions decrease systematically with increasing deposition time across all conditions." (p. 8)

**Internal evidence.** Resistive (pink) fraction from Fig. 5 (±2 points, edge ±3): 125 W, r ≈ 25 mm: 19 → 18 → 16 % (50/75/100 s); edge ≈ 29.5 → 26 → 23 %; centre 9 → 8 → 8 %. 200 W, r ≈ 25 mm: 11 → 10 → 10 %; edge ≈ 19 → 17 → 15 %; centre 10 → 8 → 9 %. The decrease is clear at the 125 W edge and mid-radius; at the centre and at 200 W mid-radius it is within the reading uncertainty. No uncertainty is given on the yields.

**Strongest reading.** Resistive fractions decrease with deposition time toward the wafer edge, by a few points; at the centre they are flat within reading error.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5
- **Would settle it:** yields with confidence bands from wafer-level bootstrap
- **Summary:** The decrease holds near the edge, especially at 125 W; at the centre the resistive fraction is flat within reading error.

### B-06: Power-induced inversion of the deposition-time effect

**Claim (verbatim).** "increasing deposition time shifts device populations toward capacitive regimes at 125 W, but toward memristive regimes at 200 W, revealing a power induced inversion of dominant switching pathways." (pp. 8–9)

**Internal evidence.** At 125 W the capacitive fraction rises with t at every radius (centre 27 → 33 → 44 %, r ≈ 25: 15 → 18 → 24 %, edge ≈ 6 → 13 %): supported. At 200 W, taking "memristive" as the paper defines it ("hysteretic-based, switching-based": hysteretic leakage, gradual, abrupt, hysteretic resistive), the memristive fraction rises at r ≈ 25 mm (41 → 45 → 52 %) and slightly at the centre (25 → 26 → 30 %), while capacitive is flat there (30 → 35 → 31; 51 → 53 → 51). At the 200 W edge, however, capacitive rises 7 → 13 → 21 % and memristive is flat or falls (≈ 62 → 63 → 58 %): the 200 W edge shifts toward capacitive, like 125 W.

**Strongest reading.** For r ≲ 25–30 mm, longer deposition favours capacitive regimes at 125 W and memristive regimes at 200 W; near the edge both powers shift toward capacitive.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5 (200 W panels, r > 35 mm)
- **Would settle it:** yields with uncertainties by radius band, and the number of wafers at each (P, t)
- **Summary:** The inversion holds over the inner wafer; at the 200 W edge, longer deposition also shifts devices toward capacitive.

### B-07: Process conditions set statistical occupation, not individual states

**Claim (verbatim).** "Together, these observations indicate that process conditions do not deterministically define individual switching states, but instead govern the statistical occupation of distinct device state populations" (p. 9)

**Internal evidence.** What is shown: given the eight recorded parameters, regime yields are distributions, not delta functions (Figs. 5, S2), and the distributions shift with recorded parameters (B-02). The device-to-device interleaving of regimes in Fig. S2 (SI p. 3, panels a, b, d, e) shows that no smooth or wafer-level variable (thickness, Cu loading, chamber history) fixes an individual device's regime either, so the first half of the claim holds as written (Phase 7 defence pass). What is not shown is the extent to which the recorded conditions, rather than co-varying wafer-level variables, govern the occupation: two wafers at the same nominal settings differ grossly (Fig. S2a vs S2c). The yields themselves are computed by a method whose freedom from confounding is not shown (B-08), and the stochastic reading of residual variability is not separated from unrecorded variables (B-04).

**Alternatives.** Part of the shift in occupation being carried by unrecorded wafer-level variables (C-003 reports that thickness determines switching in this stack): not excluded.

**Standard practice.** P-8, P-13.

**Strongest reading.** Process conditions do not fix individual regimes; recorded conditions shift the regime probabilities, together with unrecorded wafer-level variables whose share is not separated.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 5, S2 (SI p. 3); C-003
- **Would settle it:** yields with wafer-level bootstrap bands, and measured local thickness and Cu loading added as covariates at fixed P, t
- **Summary:** Individual regimes are not fixed by process conditions (Fig. S2); how far recorded conditions, not wafer-level variables, govern occupation is unseparated.

### B-08: KDE ratio makes yields independent of sampling density

**Claim (verbatim).** "…defines the corresponding device yield Ydevice (x) = P (x)/Ptotal (x), independent of direct sampling density variations. Remaining indirect sampling effects are therefore limited primarily to local resolution accuracy." (p. 23)

**Internal evidence.** Y_c(x) = P_c(x)/P_total(x) is a kernel estimate of the conditional class probability; it removes the marginal sampling density only in the sense that a conditional probability does not depend on how often x was sampled. Three effects remain that are not "local resolution accuracy": (1) Confounding. With x sampled along a three-year optimization path (p. 23), unrecorded variables correlated with x (Cu time, date, target erosion) enter Y_c(x). (2) Support. Where P_total(x) is near zero, the ratio is set by kernel tails; the paper does not say which (P, t) panels of Fig. 5 contain measured wafers. Fig. S2 lists 125/50, 125/100, 170/40, 200/32 and 200/62, none at 200 W/75 or 100 s, and device positions cover only about |x|, |y| ≲ 37 mm (Fig. S2), so r > 40 mm rests on few devices. (3) Outcome-dependent covariates: U_sweep was set "depending on device behavior" (p. 20) and is a KDE axis. No uncertainty on Y is reported.

**Standard practice.** P-20, P-21, P-23, P-25: number of wafers per condition, wafer-level bootstrap bands, grouped CV.

**Strongest reading.** The first sentence holds by construction: the ratio of two kernel estimates with the same kernel removes the direct dependence on sampling density. The KDE ratio is a reasonable smoother for conditional regime probabilities in densely sampled regions; that the remaining effects are limited to local resolution is asserted, not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 23; p. 20 (U_sweep); Fig. S2 (device coverage)
- **Would settle it:** a map of P_total over (P, t, r) with wafer counts, and wafer-level bootstrap confidence bands on Fig. 5
- **Summary:** The ratio removes direct sampling density, as stated, but not confounding, extrapolation or outcome-dependent covariates; no uncertainties are given.

### B-09: Weak sensitivity to the gas ratio

**Check.** Fig. 9 shows (ΔY)max ≈ 0 for F_Ar/F_O2 and Table II gives the largest bandwidth (5.11, normalized). The observation is as stated for 5–25 % O2. Its implication for the stoichiometry mechanism is taken up in E-04. Notation differs between F_O2/F_total (p. 20) and F_Ar/F_O2 (Table II, Fig. 9): cosmetic.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 9 and Table II show negligible yield sensitivity to the gas ratio in the 5–25 % O2 window.

## Group B summary

- Verdicts: 3 Supported, 6 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-04, B-07, B-08 (E-02, C-08)
- Registry changes made in this phase: none
- Phase 7: B-04 and B-07 lowered from Major to Minor, and B-08 changed from Unsupported to Partially Supported, after the defence pass (`07_verification.md`, section 5)
