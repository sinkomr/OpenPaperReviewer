# Group C: Superconducting properties

### C-01: Metallic transport

**Check.** Fig. 4a: ρ increases monotonically with T from ≈116 µΩ cm above Tc to ≈272 µΩ cm at 300 K (ratio 2.3).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** ρ rises monotonically from about 116 to 272 µΩ cm.

### C-02: Superconducting transition

**Claim (verbatim).** "Electrical transport, heat capacity, and magnetization measurements show that LaN0.94 is metallic with a superconducting transition at Tc = 5.95 K" (Abstract; Figs. 4, 5)

**Internal evidence.** Zero resistance, diamagnetic onset (≈5.9 K) and a heat-capacity anomaly coincide. But Tc is 5.95 K (abstract, inset), 5.9 K (Fig. 4 caption), 5.71 K (Fig. 5 fit), and Fig. 5a at 0 T reaches zero resistance only at ≈5.47 ± 0.05 K with onset ≈5.75 K, against ≈5.9 K and ≈6.15 K in the Fig. 4a inset, with normal-state ρ 109 against 116 µΩ cm. The difference, about 0.4 K, far exceeds reading error and is not explained. The criterion stated for the field data (onset of zero resistance) is not stated to apply to 5.95 K.

**Literature.** FCC La is reported at 5.95–6 K [C-001][C-002][C-020]; see D-03.

**Alternatives.** Different pieces, thermometry, current heating or degradation between runs; the paper does not say which. Its "for this sample" (Sec. III) and remark that Tc is likely distributed suggest a different piece, but the Abstract and Sec. V state 5.95 K without that caveat.

**Standard practice.** Tc criterion, uncertainty and sample identity are needed (P-3, P-15).

**Strongest reading.** Superconductivity appears between about 5.5 and 6 K in pieces of the synthesized material.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a; Fig. 5a; Sec. III
- **Would settle it:** State sample and criterion for each panel; repeat zero-field ρ(T) on the Fig. 5 piece.
- **Summary:** A transition near 6 K is shown; 5.95 K has no criterion or uncertainty and the paper's own zero-field data give 5.47–5.9 K.

### C-03: Heat-capacity fit

**Claim (verbatim).** "yielding a Sommerfeld coefficient γe = 3.86 ± 0.05 mJ mole−1 K−2 and a phonon term β = 0.29 ± 0.01 mJ mole−1 K−4" (Sec. III, Fig. 4b)

**Internal evidence.** The line C/T = 3.86 + 0.29 T² matches the data for T² ≈ 37–100 K². Below Tc the data stay above it down to the lowest point: at T² = 7, 9.9 against 5.9; at 20, 13.1 against 9.7; at 31, 16.0 against 12.9 (mJ mol⁻¹ K⁻²). A second-order superconducting transition requires ∫(Cs − Cn)/T dT from 0 to Tc = 0, so Cs/T must fall below Cn/T at low T. From 2.8 to 6 K the excess already integrates to about +10.6 mJ mol⁻¹ K⁻¹, a quarter of the fitted normal entropy at 5.95 K (43 mJ mol⁻¹ K⁻¹). Balancing it would need C/T to average below about 1 mJ mol⁻¹ K⁻² under 2.8 K, from 10 at 2.8 K.

**Literature.** Nothing beyond the paper bears on this.

**Alternatives.** An upturn or second contribution below Tc (degradation products, impurity, Schottky term, addenda error) would do this; then the fit above Tc does not give the normal state below it. No in-field measurement separates these.

**Standard practice.** A measurement above Hc2 (about 1–1.5 T is enough) is the usual normal-state reference.

**Strongest reading.** The fit describes C/T between 6 and 10 K; it does not establish the normal-state γ. Θ_D from β would be about 235 K (1.94 atoms per formula unit).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4b; Sec. III
- **Would settle it:** C(T) to below 1 K at 0 T and at ≥2 T on an air-protected piece.
- **Summary:** The data lie above the fitted normal-state line at every temperature below Tc, violating entropy balance.

### C-04: Anomaly at Tc

**Claim (verbatim).** "Heat capacity measurements about the SC region are shown in Figure 4b, where Cp(T)/T versus T² shows the onset of bulk SC at Tc" (Sec. III, Fig. 4b)

**Internal evidence.** A step with onset near T² ≈ 36 K² and peak 16.1 at T² ≈ 31 K². Above the fitted line the peak is about 3.2 mJ mol⁻¹ K⁻², so ΔC/(γTc') ≈ 0.84 with the paper's γ, against 1.43 for weak coupling [C-021]; γ itself is unreliable (C-03).

**Literature.** Nothing beyond the paper bears on this.

**Alternatives.** A thermodynamic anomaly is hard to produce by a surface or filament, so a non-trivial part of the sample transitions. A secondary phase with a large electronic heat capacity could also supply it.

**Standard practice.** No fraction estimate and no field dependence (P-24).

**Strongest reading.** An anomaly coincides with the transition and indicates an appreciable, unquantified superconducting fraction.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b; C-021
- **Would settle it:** Entropy-conserving analysis with an in-field background, giving a volume fraction.
- **Summary:** A clear anomaly sets in near 6 K, but its size (≈3 mJ mol⁻¹ K⁻²) is not converted into a fraction.

### C-05: Full volume fraction

**Claim (verbatim).** "The volumetric susceptibility reveals a full superconducting volume fraction in the ZFC data" (Sec. III, Fig. 4c)

**Internal evidence.** ZFC 4πχ ≈ −1.16 at 2 K and 10 Oe. A value below −1 shows demagnetization is uncorrected; shape and factor are not given. The FC signal is positive, so there is no measured Meissner fraction.

**Literature.** Corrections depend on sample shape [C-011].

**Alternatives.** A superconducting skin or connected network shields the whole volume in ZFC even if the interior is not superconducting.

**Standard practice.** Volume fraction is normally argued from specific heat or Meissner signal (P-23).

**Strongest reading.** Essentially complete magnetic shielding at 10 Oe.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4c; C-011
- **Would settle it:** Demagnetization-corrected shielding on a regular shape plus a specific-heat fraction; or powdered-sample magnetization.
- **Summary:** ZFC measures shielding; −1.16 is uncorrected for demagnetization and FC shows no diamagnetism.

### C-06: Paramagnetic FC signal

**Check.** Fig. 4c shows FC 4πχ ≈ +0.055 below Tc. Such signals occur in conventional superconductors such as Nb [C-010]; that study checked stray-field artefacts, which this paper does not mention.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** FC signal turns positive below Tc; instrumental field effects are not discussed.

### C-07: Tc distribution

**Check.** The ZFC shoulder near 4.5 K, and the Tc differences noted under C-02, are consistent with a distribution. The wording is appropriately hedged.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A ZFC shoulder near 4.5 K is consistent with inhomogeneity; stated as likely.

### C-08: Cause of the FC signal

**Check.** No data for differently exposed samples are shown, and none is supplied as supplementary material.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III
- **Would settle it:** Show FC curves against exposure time.
- **Summary:** The exposure comparison that would support it is not shown.

### C-09: Hc2 from stated model

**Claim (verbatim).** "from which Tc was estimated to be Tc ≈ 5.71 K for this sample with an upper critical field of Hc2 = 1.15 T" (Sec. III, Fig. 5b)

**Internal evidence.** Refitting the nine points of Fig. 5b (read ±0.02 K) with the printed formula H0(1 − t²)/(1 + t²) gives H0 = 1.51 ± 0.03 T and Tc = 5.94 ± 0.04 K. A parabola H0(1 − t²) gives 1.154 T and 5.717 K, reproducing the quoted numbers and the plotted curve (e.g. ≈1.11 T at 1 K; the printed formula with 1.15 T and 5.71 K would give 1.08 T, and 0.65 T at 3 K against the curve's 0.83 T). So the quoted values do not come from the stated model.

**Literature.** Nothing beyond the paper bears on this.

**Alternatives.** A typographical error in the formula is possible; then the text's Ginzburg–Landau description is wrong rather than the numbers.

**Standard practice.** No uncertainty; extrapolation from T ≥ 0.55 Tc, so Hc2(0) depends on the model.

**Why Minor.** The plotted curve (Fig. 5b) reproduces the quoted numbers, and the one use made of them, an order-of-magnitude excess over bulk FCC La (Sec. III, IV), holds at 1.15 or 1.51 T. Correcting the formula or the numbers leaves every conclusion standing.

**Strongest reading.** Hc2(0) lies roughly between 1.1 and 1.6 T depending on the model; still far above 0.11 T.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5b; Sec. III
- **Would settle it:** State the fitted function and redo Fig. 5b with data below 2 K.
- **Summary:** The plotted curve is H0(1 − t²); the formula in the text gives 1.51 T and 5.94 K on the same points.

### C-10: Points of Fig. 5b

**Claim (verbatim).** "The transition temperatures Tc defined as the onset of zero resistance plotted as a function of applied magnetic field" (Fig. 5 caption)

**Internal evidence.** Fig. 5a, by its colour bar, has curves at 0, 0.1, 0.2 … 0.8 T (nine) and none at 0.15 T. Fig. 5b has points at 0.1, 0.15, 0.2 …. Their Tc values (5.45, 5.36 K) match the zero-resistance temperatures of the 0 T and 0.1 T curves (≈5.47, 5.35 K). No zero-field point is plotted. Refitting with fields reassigned raises the printed-formula Hc2 to about 1.6 T.

**Literature.** Nothing beyond the paper bears on this.

**Alternatives.** Curve colours or a separate 0.15 T run not shown.

**Standard practice.** Tabulated (H, Tc) pairs would settle it.

**Strongest reading.** Points from 0.2 to 0.8 T agree with the curves.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a; Fig. 5b
- **Would settle it:** Tabulate field and Tc for each curve.
- **Summary:** The two lowest field points do not correspond to the fields of the curves in Fig. 5a.

### C-11: Consistent diamagnetic onset

**Check.** Diamagnetic onset ≈5.9 K, resistive transition 5.9–6.15 K and heat-capacity onset ≈6.0 K agree within reading error.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** All three signals set in between about 5.8 and 6.1 K in Fig. 4.

### C-12: Type-II ground state

**Claim (verbatim).** "the resulting LaN0.94 was shown to host a type-II superconducting ground state below Tc = 5.95 K" (Sec. V)

**Internal evidence.** Zero resistance persists to 0.8 T. Rutgers' relation with the ≈3.2 mJ mol⁻¹ K⁻² anomaly and molar volume 22.4 cm³ gives dBc/dT ≈ 0.013 T/K and Bc(0) of order 0.04 T (review estimate; assumes the anomaly is the bulk value), so Bc2/Bc ≫ 1. No M(H) is shown.

**Literature.** Nothing beyond the paper bears on this.

**Alternatives.** Filaments could give a high resistive critical field; the bulk heat anomaly makes a type-I interpretation unlikely.

**Standard practice.** M(H) loops would be the direct test (optional).

**Strongest reading.** Type-II behaviour.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a; Fig. 4b
- **Summary:** Zero resistance survives to fields far above the thermodynamic field implied by the heat-capacity anomaly.

### C-13: Reproducible jumps

**Check.** No data, count or identifiers for the other samples are given.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. IV
- **Would settle it:** Overlay C/T for all samples.
- **Summary:** Neither the number of samples nor their data are shown.

### C-14: Weak anomaly interpretation

**Claim (verbatim).** "The weak heat capacity anomaly measured in LaN is either an artifact due to sample degradation upon loading or suggestive of a SC state that isn’t fully gapped" (Sec. IV; Sec. III)

**Internal evidence.** The data reach only about 2.6 K and the normal-state fit is unreliable (C-03), so residual C/T cannot be read as gapless states.

**Literature.** Nothing beyond the paper bears on this.

**Alternatives.** A partial superconducting volume, a transition-temperature distribution (C-07) or a degraded surface layer explain a small jump without unconventional pairing.

**Standard practice.** Low-temperature C(T) or penetration depth would be needed; the paper itself says a fully air-free protocol is required.

**Strongest reading.** The anomaly is weaker than expected; its cause is open.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. IV; Fig. 4b
- **Would settle it:** Sub-kelvin C(T) on an air-protected sample.
- **Summary:** The obvious alternative, a partial superconducting fraction, is omitted and no gap-structure data exist.

## Group C summary

- Verdicts: 5 Supported, 4 Partially Supported, 2 Unsupported, 1 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: C-01, C-02, C-03, C-04, C-05, C-06, C-09
- Registry changes made in this phase: none
