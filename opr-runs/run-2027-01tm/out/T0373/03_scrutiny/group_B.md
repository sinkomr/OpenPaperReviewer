# Group B: Quantum oscillations

### B-01: Prior oscillations in pure MnBi2Te4

**Check.** Lei et al. [C-005] report SdH oscillations in undoped MnBi2Te4 up to 16 T and attribute them to a ferromagnetic Weyl phase. Refs. [16-21] were checked for record only.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-005
- **Summary:** Ref. [22] does attribute its oscillations to a Weyl phase.

### B-02: Why very high fields are needed

**Claim (verbatim).** "This absence of SdHO in pure MnBi2Te4 is most probably due to a low mobility caused by the strong disorder in the bulk, attributed mainly to Mn/Bi antisites [23–28], thus requiring very high magnetic fields to observe SdHO." (p. 1)

**Internal evidence.** No mobility comparison between samples is shown.

**Literature.** Lei et al. [C-005] saw oscillations in undoped flakes below 16 T (carrier density of order 1e19 cm^-3), so very high fields are not a general requirement.

**Alternatives.** Carrier density, thickness and contact geometry also set visibility.

**Standard practice.** Optional here.

**Strongest reading.** In samples like these, doped near 6e19 cm^-3, oscillations become visible only near 40 T.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-005
- **Would settle it:** A Dingle analysis across devices of different mobility.
- **Summary:** Low mobility is plausible, but very high fields are not generally required.

### B-03: Oscillations above 40 T

**Claim (verbatim).** "Above 40 T, oscillations appear in the longitudinal magnetoresistance." (p. 3, Fig. 3a)

**Internal evidence.** A maximum near 43 T and a minimum near 49 T, about 1-1.7 ohm on 710 ohm, against noise of about 0.2-0.3 ohm. It shrinks smoothly with temperature in Fig. 3a and persists over tilts in Fig. 4a; the bend is already visible in the unsubtracted Fig. 2a.

**Literature.** SdH oscillations in pure MnBi2Te4 have been reported before [C-005].

**Alternatives.** A cubic-background artefact would not damp with temperature in this way. Magnetic transitions lie below 10 T.

**Standard practice.** More periods and raw traces at all temperatures would help (P-4); not required for the observation itself. The measured resistance is two-terminal (R2t) although the text says longitudinal.

**Strongest reading.** As written: an oscillatory feature sets in above about 40 T.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a, Fig. 4a
- **Summary:** A temperature-damped, field-fixed feature above 40 T is seen in many traces.

### B-04: Periodicity in inverse field

**Claim (verbatim).** "those appear periodic in inverse magnetic field, as can be seen on Fig.3a" (p. 3)

**Internal evidence.** Fig. 3b has one clear minimum (0.020 1/T) and one maximum (0.023 1/T). The third dashed line at 0.026 1/T has no extremum. Two extrema define one spacing, not a period. The paper does say only about one and a half oscillations are visible.

**Literature.** Ref. [22] fits a Landau index against 1/B over several extrema [C-005].

**Alternatives.** A broad non-oscillatory structure left by the background.

**Standard practice.** Index plot (P-8).

**Strongest reading.** The feature is compatible with a 1/B oscillation.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3b; C-005
- **Would settle it:** Higher fields or second-derivative data giving at least three extrema and an index plot.
- **Summary:** One maximum and one minimum cannot show periodicity.

### B-05: Magnetic frequency

**Claim (verbatim).** "The periodicity in inverse magnetic field of 0.003 T^−1 corresponds to a magnetic frequency fB = 167 T" (p. 3)

**Internal evidence.** 0.003 1/T is the spacing between a maximum and a minimum, so it is half a period: f = 1/(2 × 0.003 1/T) = 167 T (calling it the periodicity is a wording slip). The figures do not agree on that spacing. Fig. 3a lines, 43.5 and 49.5 T: f = 1/[2(1/43.5 - 1/49.5)] = 179 T. Fig. 4a lines, 43.5 and 48.5 T: 211 T. Fig. 4a 5° trace (43.2, 48.7 T): 192 T; 0° trace (broad maximum 40.8, minimum 48.4 T): 130 T. No uncertainty is given.

**Literature.** None needed.

**Alternatives.** The cubic background shifts extrema when only one period is present.

**Standard practice.** Quote an uncertainty and the background dependence (P-2, P-4).

**Strongest reading.** A frequency of order 200 T, uncertain by tens of per cent. It carries into n2D (3.1e12 to 5.1e12 cm^-2), EF (about 230 to 290 meV) and the band bending (about 190 to 130 meV; judged under E-03).

**Defence pass.** Fig. 3b's extrema at 0.020 and 0.023 1/T support a value near 170 T, and p. 3 states that only one and a half oscillations are visible. The low end (130 T) rests on a flat-topped maximum at 0°. The surface reading, the rough agreement of EF with ARPES and the upward bending remain across the range, so this is a missing uncertainty.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3a,b; Fig. 4a
- **Would settle it:** An index plot or fit of the oscillation over a wider field range, with uncertainty.
- **Summary:** The plotted extrema give roughly 130 to 210 T, not a sharp 167 T.

### B-06: Damping with temperature

**Check.** Fig. 3a shows this directly for the 1.5 to 60 K traces; above that the amplitude is too small to locate extrema.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a
- **Summary:** The traces shrink with temperature without visible shift.

### B-07: Quantum mobility

**Claim (verbatim).** "The appearance of SdHO at such high field reflects the moderate quantum mobility of the carriers, about 250 cm^2/V.s." (p. 3)

**Internal evidence.** µ = 1/(40 T) = 0.025 m²/Vs = 250 cm²/Vs. The onset criterion (µB ~ 1) has no sharp threshold and depends on noise.

**Literature.** None needed.

**Alternatives.** Onset can be set by signal-to-noise.

**Standard practice.** Dingle fit (P-2), not possible with this range.

**Strongest reading.** Mobility of order a few hundred cm²/Vs.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 4, µ = 1/(40 T)
- **Would settle it:** A Dingle analysis.
- **Summary:** An onset-field estimate, good to a factor of order two.

### B-08: Effective mass

**Claim (verbatim).** "The obtained value is m∗ = 0.16 ± 0.01me" (p. 3, Fig. 3c)

**Internal evidence.** I refitted points read from Fig. 3c (±0.1 in amplitude) with chi = 14.69 (m*/me) T/B: 49 T gives 0.17 (about 0.15-0.19); 43 T, after removing an offset, gives 0.14 (about 0.12-0.15). The 43 T points start at 1.5 and end at 0.5: they are shifted by 0.5, which neither caption nor axis states. The axis is a ratio but is labelled in ohm, and is normalised to the 1.5 K point, not 4 K.

**Literature.** Standard Lifshitz-Kosevich form.

**Alternatives.** Background choice changes amplitudes.

**Standard practice.** Propagated uncertainty (P-2).

**Strongest reading.** m* = 0.15 ± 0.03 me.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c
- **Would settle it:** The fit data, background choice and a stated error budget; label the offset.
- **Summary:** Mass near 0.15 holds; ±0.01 is too tight.

### B-09: Mass does not discriminate

**Check.** Xu et al. [C-003] give 0.09 and 0.15 me for the exchange-split pair of light conduction bands (antiferromagnetic state), so the mass alone allows a bulk origin.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-003
- **Summary:** The source gives a 0.15 me conduction band.

## Group B summary

- Verdicts: 4 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Registry changes made in this phase: none
