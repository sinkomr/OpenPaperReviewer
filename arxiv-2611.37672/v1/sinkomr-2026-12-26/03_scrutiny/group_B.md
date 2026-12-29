# Scrutiny: group B, Bright-zone kinetics and spectra

### B-01: Late-time anisotropy

**Claim (verbatim).** "The key result of this work is that the exciton diffusion is highly anisotropic with the crystallographic a-axis as the axis toward which, the exciton transfer is faster and reaching further." (p. 2, Introduction)

**Internal evidence.** Fig. 1d is elongated along a at 2000 ns. Digitized widths at 3-4 us are 2.10 (a) against 0.86 um (c) in the bright zone and 1.67 against 0.39 um in the dark zone, far larger than any digitization error.

**Literature.** Irkhin and Biaggio report long-range diffusion only along the stacking axis [C-002], the axis the paper calls a.

**Alternatives.** Anisotropic detection or excitation PSF: excluded by the round spot in Fig. 1a and the near-equal widths at early times.

**Standard practice.** P-12: images and two zone types agree.

**Strongest reading.** As written, for late times. How large the anisotropy is belongs to C-04.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 1b-d, 2b, 3b; C-002
- **Summary:** Images and widths show late-time spreading much further along a than c in both zone types, as earlier rubrene imaging found.

### B-02: The 3.5 ns decay time

**Claim (verbatim).** "During the first ∼ 10 nanoseconds after excitation, the photoluminescence kinetics are described by a mono-exponential decay with a characteristic lifetime of ∼ 3.5 ns; this holds for both directions with very similar time constants." (p. 3; abstract; Fig. 2a)

**Internal evidence.** The solid curve in Fig. 2a, digitized, has I = 0.687 at 1 ns, 0.314 at 3 ns, 0.144 at 5 ns, 0.045 at 8 ns and 0.021 at 10 ns. tau = 4 ns / ln(0.687/0.144) = 2.56 ns. A second reading in Phase 7 gave 0.696, 0.459, 0.302, 0.130 and 0.038 at 1, 2, 3, 5 and 8 ns, that is 2.4 ns, and the curve still follows 2.4 ns near 24 ns. exp(-t/3.5 ns) would give 0.75, 0.42, 0.24, 0.10 and 0.057. The a-axis points fitted over 0-5 ns give 2.6 ns (c: 2.6 ns); over 0-3 ns 2.3 ns; over 0-8 ns 2.9 ns; subtracting a 0.02 plateau, 2.7 ns. The points are not one exponential: the effective time lengthens with the window (about 2 ns over the first 3 ns, about 3 ns up to 9 ns after plateau subtraction), and a late window without plateau subtraction can reach about 3.7 ns. So the stated value depends on an unstated window and background, and the drawn curve does not show it. Fig. 4a, a different decay, falls by about 20 over 12 ns, consistent with roughly 3.5-4 ns.

**Literature.** Wolf et al. report 4.0 ± 0.2 ns at low excitation [C-005]; the authors earlier report 3.6-3.8 ns [C-001]. Both used a different rate or excitation density.

**Alternatives.** A shorter time in Fig. 2a could reflect annihilation at high density, or the instrument response; neither is discussed. The label could belong to another dataset.

**Standard practice.** P-3: no uncertainty, window or response given. P-14, P-16: the figure does not show the stated value.

**Strongest reading.** The bright zone has a ns-scale, near-exponential early decay, similar along both directions, whose time constant in Fig. 2a lies between about 2 and 3.5 ns depending on the window.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a; C-005; C-001
- **Would settle it:** A fit to the unsmoothed Fig. 2a decays with stated window, offset and instrument response, giving tau with uncertainty.
- **Summary:** A decay of a few ns, alike along a and c, is shown, but the curve drawn and labelled 3.5 ns in Fig. 2a decays with about 2.4-2.6 ns; the points give 2-3.7 ns depending on the window.

### B-03: Spectral sectoring

**Check.** Fig. 2d shows the main band near 643-650 nm with weaker 564 and 700 nm components; Fig. 3d shows 564/600 nm dominance in dark zones. The authors earlier report the same sector contrast [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Spectra in Figs. 2d and 3d show the stated band dominance in the two sector types.

### B-04: Late-time kinetics

**Check.** Fig. 2a shows a and c decays separating after about 100 ns (factor about 3.9 at 3.5 us), and curves of the Eq. (3) type follow the points. Whether the quoted constants reproduce them is B-05.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The two directions diverge after 100 ns and fusion-type curves follow the points.

### B-05: T0 gamma in the bright zone

**Claim (verbatim).** "values for T0 γ of (0.90 ± 0.01) µs−1 are obtained for various samples along the a-axis and of (3.10 ± 0.05) µs−1 along the c-axis." (p. 4, Fig. 2a)

**Internal evidence.** Digitized a-axis points (amplitude free): best T0γ = 1.84 (t > 30 ns), 1.56 (t > 100 ns), 1.42 per us (t > 200 ns). With 0.90 the rms error in ln I is 0.19-0.39 against 0.08-0.12 for the best value. Hand check: the plateau is A = 0.0203 and the last a-axis point, at 3.5 us, is 2.3e-4; 0.90 predicts 0.0203/(1+0.9 × 3.5)^2 = 1.18e-3, five times too high. For c, 3.10 predicts 1.4e-4 against a plotted 5.9e-5 (2.4 times), and a free-amplitude refit in Phase 7 gave 4.4 or more, depending on the window. The same refit gives 1.6-2.0 for a (0.90), 0.37-0.55 (0.37) and 1.5-1.6 (1.80) in Fig. 3a, so the dark-zone constants are roughly reproduced and the bright-zone ones are not. The drawn dashed curves do pass through the points, so they are not Eq. (3) with the legend's constants and a 0.02 amplitude.

**Literature.** Eq. (3) is the form the authors used earlier [C-001].

**Alternatives.** Fits to raw data with heavy weight on early points could give a lower value; the points shown are smoothed and binned. That would still not describe the data out to 4 us.

**Standard practice.** P-3: the ±0.01 has no stated origin and is far below window-to-window variation. P-15.

**Strongest reading.** T0γ is larger along c than along a in the bright zone, with both constants larger than quoted (a about 1.6-2, c about 4 or more).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a, Eq. (3)
- **Would settle it:** Refit the unsmoothed a-axis decay with Eq. (3), stating window, weighting and amplitude.
- **Summary:** With Eq. (3), 0.90 per microsecond does not reproduce the plotted a-axis points; they need about 1.4-2. The c-axis value is also low. The ordering c above a, and dark below bright, survives.

### B-06: Why T0 gamma differs

**Claim (verbatim).** "the different values obtained for T0 γ at longer (t> 0.1µs) are likely due to the directional dependent annihilation processes, in accordance to the different exciton densities observed in Figure 2a." (p. 4)

**Internal evidence.** Both regions share one excitation spot. The difference between them must come from transport in and out of the regions, which Eq. (3) omits; the paper raises this and dismisses it (B-07).

**Literature.** Geminate and non-geminate kinetics in rubrene depend on transport dimensionality [C-004].

**Alternatives.** Outflow along a faster than along c changes the apparent decay in each region.

**Standard practice.** P-7: no model or measurement separates the options.

**Strongest reading.** The regions decay differently after 100 ns.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4; C-004
- **Would settle it:** Model the two-dimensional triplet diffusion-annihilation problem and integrate it over each region of interest.
- **Summary:** The same text says T0 and gamma are identical for both directions, so it gives no worked reason for different products; region geometry and triplet flow are not modelled.

### B-07: Robustness to region choice

**Claim (verbatim).** "The extracted fitting constants appear largely robust; therefore, we did not apply a dedicated adaptation of the differential equations" (p. 4)

**Internal evidence.** No values for the alternative regions are given. Under B-05 one quoted constant already does not match the plotted points.

**Literature.** None needed.

**Alternatives.** The constants may be insensitive; this cannot be judged.

**Standard practice.** P-18.

**Strongest reading.** A check was made.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 4
- **Would settle it:** Show the constants for each region choice in a table.
- **Summary:** The region-of-interest comparison is mentioned but no numbers or curves are shown.

## Group B summary

- Verdicts: 3 Supported, 1 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02, B-03, B-05
- Registry changes made in this phase: none
