# Phase 3: Group B, Normal state and transport

### B-01: Transition at 0.84 K

**Check.** Fig. 2(b): onset 0.84 K, zero 0.77 K. Fig. 3(a) gives a diamagnetic onset at 0.84 K. Fig. 4 uses the 50% point, 0.805 K, consistently. Minor note: the normal-state resistivity differs between data sets (≈55, 51, 45 µOhm cm in Figs. 2(b), 4(a), 4(c)); crystals or contacts are not identified.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2(b); paper: Fig. 3(a)
- **Summary:** Sharp resistive drop and a diamagnetic onset at the same temperature.

### B-02: Origin of the power law

**Check.** The paper's own fit gives α = 2.55. A Fermi-liquid T² term arises from electron-electron scattering; acoustic-phonon scattering gives a Bloch-Grüneisen law approaching T^5 at low T (textbook knowledge, not checked against a source here). Exponents between 2 and 5 below 50 K are commonly a crossover between the two, which is the ordinary alternative and is not tested. The fit curve itself reproduces the data (ρ(50 K) ≈ 0.17 mOhm cm). No later conclusion uses the mechanism.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(a)
- **Would settle it:** A fit of ρ(T) to separate T² and Bloch-Grüneisen terms.
- **Summary:** α = 2.55 is not close enough to 2 to show a Fermi-liquid law, and the electron-phonon reading is not tested.

### B-03: RRR comparison

**Check.** The value is shown. In0.5TaS2's sample S1 has RRR 11.5 [C-006]. The paper's own refs. [23] and [24] report RRR 251 for PbTaS2 [C-002] and 380 for SnTaS2 [C-005] (preprint versions read). The narrower statement that holds is that 31.7 is higher than in the two compounds named. The TaSnS2 value from [16] was not verified.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2(a); C-002; C-005; C-006
- **Would settle it:** State the range across the family.
- **Summary:** RRR 31.7 is measured, but other family members cited by the paper reach 251 and 380.

### B-04: Hole-dominated

**Check.** ρxy is positive and linear from 2 to 300 K.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2(c)
- **Summary:** Positive, linear Hall resistivity at all temperatures.

### B-05: Single band

**Check.** With μ ≈ 300-600 cm²/Vs and B ≤ 5 T, μB ≤ 0.3, so multiband conduction also gives a nearly linear ρxy. The apparent carrier density changes from 3.5e20 to 6.4e20 cm^-3 with temperature (Fig. 2(d)) and Fig. 7(b) shows several bands near EF; both point away from a single band. The values of n remain usable as effective one-band numbers.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2(c), 2(d), 7(b)
- **Would settle it:** Magnetoresistance and high-field Hall data with a multiband fit.
- **Summary:** Linear ρxy in the low-field limit does not exclude several bands.

### B-06: Hall coefficient

**Check.** Fig. 2(c): ρxy ≈ 8.8 µOhm cm = 8.8e-8 Ohm m at 5 T, so RH = 1.76e-8 m³/C. From n = 3.54e26 m^-3, 1/(ne) = 1.76e-8 m³/C. The text value would imply n ≈ 3.5e22 cm^-3. The carrier density quoted is the consistent one.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2(c); paper: p. 7
- **Would settle it:** Correct the exponent.
- **Summary:** Fig. 2(c) and the quoted n both give 1.8e-8 m³/C, 100 times larger.

### B-07: Carrier density and mobility

**Check.** μ = 1/(n e ρ). At 2 K: 1/(3.54e26 × 1.602e-19 × 5.45e-7) = 0.032 m²/Vs = 324 cm²/Vs. At 300 K with n ≈ 6.4e26 and ρ ≈ 1.73e-5 Ohm m: 5.6 cm²/Vs. Both quoted mobilities are about 1.8 times larger, in the text and in Fig. 2(d). Both are off by the same factor, so a Hall specimen with ρ about 0.55 of that in Fig. 2(a) could explain it, but none is shown or stated. The density 3.54e20 cm^-3 agrees with Fig. 2(c).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(a), 2(b), 2(c), 2(d)
- **Would settle it:** State the ρ used for μ, or recompute.
- **Summary:** n agrees with the data, but RH/ρ gives about 320 and 6 cm²/Vs, not 588 and 10.

### B-08: Low carrier density and the role of Bi

**Check.** The paper states no carrier density for the three compounds. No value or Hall data was found in the preprint copies of [20] [C-007] and [23] [C-002]. [14], on In0.58TaSe2 (not In0.58TaS2), plots RH(T) in its Fig. 2(e) [C-008]: ≈1.7e-8 m³/C at 1.5 K, that is n ≈ 3.6e20 cm^-3, the same as Bi2Ta3S6's 3.54e20 at 2 K; above its charge-density-wave transitions RH ≈ 1.3e-9 m³/C (n ≈ 5e21 cm^-3), far above Bi2Ta3S6's 6.4e20 at 300 K. So this one comparison holds at high temperature and not at the temperature p. 7 quotes. A total density also does not isolate Bi's contribution: filling and compensation differ, and no Bi-resolved Fermi-surface analysis is shown. The Conclusion repeats the inference, hedged with 'seems'.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 7; paper: Conclusion; C-002; C-007; C-008
- **Would settle it:** A table of carrier densities with temperatures and sources, and a DFT orbital decomposition at EF.
- **Summary:** The one cited density found matches Bi2Ta3S6 at low temperature, and a total density does not isolate Bi's role.

### B-09: Temperature dependence of n

**Check.** Falling mobility is typical. A carrier density that nearly doubles is not expected for one metallic band; multiband transport or a temperature-dependent reconstruction are the ordinary explanations, and neither is examined.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(d)
- **Would settle it:** Two-band analysis of the Hall and magnetoresistance data.
- **Summary:** A temperature-dependent carrier density is not typical of a one-band metal.

## Group B summary

- Verdicts: 2 Supported, 1 Partially Supported, 4 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01
- Registry changes made in this phase: none
