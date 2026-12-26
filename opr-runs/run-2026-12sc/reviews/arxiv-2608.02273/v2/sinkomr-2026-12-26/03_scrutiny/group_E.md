# Group E: Noise and performance

### E-01: median and variance of noise decreased

**Claim (verbatim).** "After trimming, both the array’s median detector noise and the variance of the noise across the array decreased." (Sec. 3)

**Internal evidence.** Fig. 6 top: the post-trim median is lower from 0.2 to 280 Hz (ratio 0.64 to 0.86) and the ±1σ band is narrower. The quantity is S_xx, fractional-frequency noise, not noise-equivalent power. It covers 643 pixels, not the 914 matched, with no selection rule given (P-9). The two data sets are dated 2026-03-06 and 2026-04-02; readout power, temperature and loading are not stated (P-15).

**Literature.** None cited.

**Alternatives.** Selection of pixels measurable both times favours resonators that were not collided before trimming.

**Standard practice.** State the selection and the measurement conditions.

**Strongest reading.** For the 643 pixels compared, median S_xx and its spread were lower in the later measurement.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6
- **Summary:** Fig. 6 shows it for the 643 pixels compared; the selection rule is not given.

### E-02: no adverse effect of tine removal

**Claim (verbatim).** "no adverse effects to detector performance from the destructive tine removal" (Sec. 1)

**Internal evidence.** The evidence is real. Trimmed (554) and untrimmed (89) pixels show the same median change in S_xx (Fig. 6 bottom), a control within one pair of cooldowns; reading that figure, a trim-induced difference above about 3e-17 /Hz (roughly 15% of the median) would have shown. Trimmed pixels also remain in the comparison at least as often (554 of 773 = 72%; untrimmed 89 of 141 = 63%), and the resonator count does not fall (Fig. 5). The authors can also point to Fig. 5 top, where post-trim dips are as deep as or deeper than before, and to trimming cutting only Nb capacitor tines, not the Al inductor: no loss of Q or responsivity is visible or obviously expected. But untrimmed dips deepen too, so the sweeps differ in more than trimming, and no Q_i, responsivity or noise-equivalent power is reported (P-12). Frequency noise alone does not give sensitivity.

**Literature.** A trimming study reports quality factors and noise, both unaffected [C-001].

**Alternatives.** Debris from ablation could lower Q_i or change responsivity while leaving S_xx similar; lower responsivity would not appear in Fig. 6.

**Standard practice.** Q_i and responsivity or NEP, trimmed against untrimmed.

**Strongest reading.** Trimming causes no detectable extra frequency noise and no evident loss of pixels.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 6, Fig. 5; C-001
- **Would settle it:** Q_i and NEP (or responsivity) for trimmed and untrimmed pixels, before and after.
- **Summary:** Frequency noise shows no trim penalty, but Q and sensitivity are not reported.

### E-03: noise improvement attributed to crosstalk and overlaps

**Claim (verbatim).** "The noise improvement is likely due to the reduction in crosstalk and the separation overlapping resonances." (Sec. 3)

**Internal evidence.** No test is made (P-5). Untrimmed and trimmed pixels change alike, which fits an array-wide cause of any kind. Post/pre is 0.86 at 3 Hz, 0.70 at 100 Hz and 0.64 at 280 Hz (Fig. 6): the spectral shape changed, not only the level. In Fig. 5 top, dips of untrimmed resonators are also deeper after (median minimum/baseline about 0.095 before, 0.04 after; 21 resonators, pixel reading), so losses or sweep settings changed too.

**Order of magnitude (derivation).** Leakage amplitude c ≈ 1/(1 + 4 Q_r² δx²). Take Q_r = 1.6e4 (estimate from Fig. 2) and the pre-trim median spacing δx ≈ 5e-4: 2 Q_r δx = 16, c ≈ 0.004. Added noise is c² S ≈ 1.5e-5 S if the neighbours' noise is independent, and at most about 2c S ≈ 0.8% if fully correlated. The observed median drop is 14% to 36%. Even at Q_r = 5e3, c ≈ 0.04: 0.15% independent, 8% fully correlated. Strongly overlapping pairs are a minority (about 135 resonators within 1e-4), too few to move the median of a set that must have been measurable before trimming.

**Literature.** A lithographic trimming study found noise unchanged [C-001].

**Alternatives.** A change between the two dates in readout power, optical loading or stray light, temperature, calibration of the frequency response, or film state would act on all pixels and could move the roll-off. None is excluded.

**Standard practice.** Stated conditions or a no-trim repeat (P-15).

**Strongest reading.** Separating overlapped resonances may remove some noisy outliers; the cause of the median shift is not identified.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 6, Fig. 5 top and bottom, Fig. 2
- **Would settle it:** median S_xx change binned by pre-trim δx, plus stated readout power, loading and temperature for both runs or a no-trim repeat.
- **Summary:** An estimate puts crosstalk far too small for the median drop, and other causes are not excluded.

### E-04: array-wide crosstalk benefit

**Claim (verbatim).** "both populations benefit from the array-wide reduction in crosstalk" (Fig. 6 caption)

**Internal evidence.** Same data as E-03; here the cause is stated without "likely". Equal change in the two populations does not identify crosstalk.

**Literature.** None.

**Alternatives.** As E-03.

**Standard practice.** As E-03.

**Strongest reading.** Both populations had lower S_xx in the later run.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-03
- **Basis:** paper: Fig. 6
- **Would settle it:** as E-03.
- **Summary:** The benefit is seen as a date-to-date change whose cause is not shown.

### E-05: trimmed and untrimmed alike

**Check.** The two median curves in Fig. 6 bottom overlap across the band; 89 against 554 pairs, no statistical test. As a visual statement it holds, to about ±2e-17 /Hz.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The median curves coincide within reading precision.

## Group E summary

- Verdicts: 2 Supported, 1 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-03
- Registry changes made in this phase: none
