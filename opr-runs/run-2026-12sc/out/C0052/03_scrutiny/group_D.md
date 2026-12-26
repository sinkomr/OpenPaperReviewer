# Phase 3: Group D: Temperature dependence of the gap

### D-01: Features broaden and weaken on warming

**Check.** Dip depth falls from 0.022 to about 0.002 between 0.33 and 0.60 K. Raw dip and peak positions stay nearly fixed (dips 0.31 to 0.38 mV), and the figure shows no analysis of widths. By 0.6 to 0.64 K the signal is weak and near the noise, though small features remain, below the 0.86 K zero-resistance temperature.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 1, 3a
- **Would settle it:** Peak and dip widths against temperature, and a junction-specific Tc.
- **Summary:** Amplitude falls clearly; broadening is not evident in positions, and the signal is weak by 0.6 K, well below the quoted Tc.

### D-02: Gap suppressed as Tc is approached

**Claim (verbatim).** "Temperature-dependent measurements reveal a gradual suppression of the gap as Tc is approached." (Abstract; Figs. 3a, 3b)

**Internal evidence.** What weakens in Fig. 3a is the amplitude. Read from the figure file, the raw peaks stay near 0.12 to 0.18 mV and the dips at 0.31 to 0.38 mV from 0.33 to 0.60 K, while the fitted Δ falls from 0.145 to 0.012 meV.

Recalculation: with Z = 0.52 and Γ = 0.055 meV, BTK at 0.55 K with Δ = 0.051 meV, or at 0.60 K with Δ = 0.012 meV, gives a single maximum at zero bias. The data and the drawn fit curves there have two maxima near ±0.1 mV. So the plotted Δ(T), with the only stated Z and Γ, does not generate the plotted fits; other Z and Γ are not reported.

**Literature.** Thermal smearing can keep apparent positions roughly fixed, so fixed positions alone do not disprove a closing gap.

**Alternatives.** A critical-current or contact-area effect that scales the whole structure down [C-002].

**Standard practice.** Report Γ(T), Z(T), weight(T) and show Δ is separately constrained (P-14).

**Strongest reading.** The junction's low-bias signal decreases steadily and is essentially gone by about 0.65 K. A gap that closes at Tc is expected physically, but this analysis does not demonstrate its temperature course.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3a, 3b
- **Would settle it:** Fits at each temperature with Z and weight fixed at base values and Γ reported, shown to reproduce the split peaks.
- **Summary:** The conductance signal is suppressed on warming; the raw data do not show the energy scale shrinking as the fitted gap does.

### D-03: Δ(T) follows weak-coupling BCS at low temperature

**Claim (verbatim).** "Within experimental uncertainty, the low-temperature evolution of the extracted ∆(T) is broadly consistent with weak-coupling BCS behavior" (Abstract; Sec. III, Fig. 3b; Sec. IV)

**Internal evidence.** The solid line in Fig. 3b starts at 0.140 meV and reaches zero at 0.60 K. Weak coupling ties these: Δ0 = 1.764 kB Tc = 0.091 meV for Tc = 0.60 K (calculation). The line is therefore a BCS shape with a free Tc, implying 2Δ0/kBTc = 5.4. The caption calls it a guide for "BCS-like" evolution; the text calls it the expected weak-coupling dependence.

With Tc = 0.86 K (the lower value the paper uses) and Δ0 = 0.14 meV, BCS (gap equation solved numerically) gives about 0.136 and 0.130 meV at 0.40 and 0.49 K. The points are 0.109 and 0.074 meV, below by about 2.4 and 7.5 bar widths (at 0.60 K, outside the range the text relies on, 0.116 against 0.012). With 1.07 K the gap is larger still.

Checked in Phase 7 on the eight points from 0.33 to 0.49 K, taking the plotted bars: the best weak-coupling curve with Δ0 tied to Tc (Tc ≈ 0.71 K, Δ0 ≈ 0.11 meV) gives χ² ≈ 21 and misses the 0.33 K point by about 3 bars; with Δ0 and Tc both free, χ² ≈ 2 is reached at Tc ≈ 0.54 K and 2Δ0/kBTc ≈ 6, a Tc below temperatures at which structure is still seen. So weak coupling can be made to come closer only by giving up both the stated Δ0 = 0.14 meV and the quoted Tc values, and even then the fit is poor.

**Literature.** The BCS relation between gap and Tc is the standard one [C-012].

**Alternatives.** A local Tc near 0.6 to 0.65 K would rescue the shape but destroys the weak-coupling ratio (E-01). Heating of the contact or a thermometry offset could lower the apparent Tc; neither is discussed. The authors could reply that the line is only a guide, that a junction Tc near 0.7 K is not excluded, and that the Δ(T) points are uncertain; the last would leave the claim unsupported, not rescued.

**Strongest reading.** The extracted points between 0.33 and 0.57 K fall on a steep, BCS-shaped trend only if Tc is about 0.6 K, roughly, and then the coupling is not weak. No narrower form of the weak-coupling statement survives. The "low-temperature" range starts at 0.33 K, already 0.55 of the junction's apparent Tc.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b, Sec. III
- **Would settle it:** A junction-specific Tc and a fit of Δ(T) with Δ0 and Tc stated, down to below 0.3 of that Tc.
- **Summary:** The plotted line closes at 0.60 K with Δ0 = 0.14 meV, a ratio of 5.4, not weak coupling; with Δ0 = 0.14 meV and the quoted Tc the points lie far below BCS.

### D-04: Extracted gap decreases continuously

**Check.** Points at 0.60, 0.61, 0.63 and 0.64 K read 0.012, 0.027, 0.022 and 0.012 meV with bars near 0.001 to 0.003: not continuous. These values are far below the thermal width of about 0.18 meV (3.5 kBT) at 0.6 K, so they are unlikely to be constrained (calculation and judgement).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3b
- **Would settle it:** Realistic fit uncertainties for the small-gap points.
- **Summary:** The values fall overall but rise again from 0.012 at 0.60 K to 0.027 at 0.61 K, beyond the plotted bars.

### D-05: Same single-gap analysis at every temperature

**Check.** What is established is narrower: a single-gap curve is drawn at every temperature of Fig. 3a. The model cannot be reproduced: only base-temperature Z and Γ are stated, the amplitude factor is missing (C-06), every curve omits the dips, and at 0.55 to 0.64 K the drawn double peaks do not follow from the plotted Δ with the stated Z and Γ (D-02). Error bars are a uniform 10 % of Δ, which looks like an assigned figure rather than a fit result (judgement). The 0.43 K point has no spectrum in Fig. 3a.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a, 3b
- **Would settle it:** A table of all parameters per temperature, with the fitting code or full model.
- **Summary:** Fits are drawn at every temperature, but Z, Γ, scale factor and fit rules above base temperature are not given, and the stated values do not produce the drawn curves at 0.55 to 0.64 K.

### D-06: Gap hard to resolve at higher temperatures

**Check.** Agreed by the data. The paper nevertheless plots values there, up to 0.97 K, with 10 % bars.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a
- **Summary:** The signal at 0.6 K and above is near the noise.

## Group D summary

- Verdicts: 1 Supported, 4 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-03
- Registry changes made in this phase: splits or merges, or none: none
