# Group C: Landau fans

### C-01: Linear hole-side minima

**Check.** Fig. 2a shows straight Rxx minima converging at ν = −2 on the hole side.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Visible in Fig. 2a.

### C-02: Hole-side sequence with six-fold degeneracy

**Claim (verbatim).** "The extracted 𝑔LL 𝑣LL values follow the sequence -3, -6, -9, -15, -21, -27 and -33. Excluding -6, the sequence exhibits a regular degeneracy of 𝑔LL = 6." (p. 3)

**Internal evidence.** With n_M = 4.35 × 10¹² cm⁻² (computed here from 3.65°, monolayer a = 0.328 nm), the expected slope of gν = −3 puts that line at ν = −2.23 at 14 T; Fig. 2d reads −2.24. The drawn lines agree better with one another than with that value: together they imply n_M ≈ 4.1 × 10¹² cm⁻² (θ ≈ 3.55°), about 6 % low. The ratios, and so the half-integer offset, are unaffected. Spacing 6 from −9 to −33 is clear. No hole-side Hall quantization is shown, and no slope uncertainties are given (P-2, P-8).

**Literature.** Not needed for the observation.

**Alternatives.** The dashed guides could bias the eye, but the minima are visible without them in Fig. 2a up to at least −27.

**Standard practice.** Fitted slopes with uncertainties, or Rxy.

**Strongest reading.** As claimed, to the precision of the fan map.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a, d
- **Summary:** Slope ratios match odd multiples of 3; absolute slopes imply a density about 6 % below the nominal one.

### C-03: −6 from interaction-enhanced splitting

**Check.** Reasonable, as −6 splits the level between −3 and −9. No tilt or temperature test is made, and the cited work concerns other samples and valleys (Ref. 44 is Γ-valley few-layer WSe₂ [C-005]). The text says "likely".

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3; C-005
- **Would settle it:** Tilted-field or temperature dependence of the −6 state.
- **Summary:** Plausible, untested.

### C-04: Electron-side plateaus spaced by two

**Check.** Fig. 2c shows plateaus near h/3e², h/5e², h/7e² (0.34, 0.198, 0.141 h/e²) and weaker steps or inflections for 9–13. Their spacing in 1/B, about 0.027 T⁻¹, corresponds to degeneracy 2 at the gate density (calculation in C-05). "Rxx < 0.01 h/e²" (p. 3) does not hold at every plateau; the trace reaches about 0.02 at the 1/3 plateau. The lowest level, 1, rests on the fan map, not on a plateau in Fig. 2c.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2c
- **Would settle it:** Rxy/Rxx traces to higher field showing the 1/1 plateau.
- **Summary:** Steps of two are shown; the higher plateaus are weak and the level 1 is not in the trace.

### C-05: Half-integer intercepts at zero carrier density

**Claim (verbatim).** "After normalization by the degeneracy (𝑔LL = 6 for the hole side and 𝑔LL = 2 for the electron side), 𝑣LL become half-integers with half-integer intercepts at zero carrier density." (p. 4)

**Internal evidence.** Fig. 2e, f plot gν against a counting number N, not against density, so the intercept follows from how N is assigned. The physical content is in the values of gν. On the hole side they come from slopes against density (C-02), so the half-integer offset is measured.

On the electron side they come from the values of Rxy, and these do not match the density counted from ν = −2. At ν = −1.57, total filling n h/eB at the plateau positions of Fig. 2c, for two calibrations of n_M (3.65° nominal; the value implied by the slopes of the hole-side lines in Fig. 2d, see C-02):

| Rxy = h/Ne² | B (T) | n h/eB, 3.65° | n h/eB, fan slopes |
|---|---|---|---|
| 3 | 13.55 | 5.7 | 5.4 |
| 5 | 10.1 | 7.7 | 7.3 |
| 7 | 7.95 | 9.7 | 9.2 |
| 9 | 6.55 | 11.8 | 11.2 |
| 11 | 5.6 | 13.8 | 13.1 |
| 13 | 4.75 | 16.3 | 15.4 |

The excess over N is about 2 to 3 (2.1–3.3), its size depending on the calibration. A gapped state obeying the Středa relation and extrapolating to ν = −2 at B = 0 would have n h/eB = N. Line "3" of Fig. 2d shows the same: it reaches ν ≈ −1.57 at 14 T, where that relation needs about 24 T. The text says the arch shape complicates "direct application of the Středa analysis", and p. 6 mentions "additional carriers", without accounting for the offset.

**Authors' best reply.** The plateau values are odd integers spaced by 2, which no density calibration changes, and extra carriers in another, poorly conducting pocket could hold the excess density without adding to σxy. This is possible, but the pocket is not identified or modelled, and the stated intercept "at zero carrier density" depends on it.

**Alternatives.** Another pocket holding carriers that do not contribute to Rxy; a compensated two-band state [C-003]; parallel channels. None is modelled.

**Standard practice.** Index plot of 1/B against N with its intercept, and a density check (P-8).

**Strongest reading.** Half-integer offset with gLL = 6 on the hole side; on the electron side, odd-integer Rxy values spaced by 2.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c, d, f, Středa equation p. 3
- **Would settle it:** A two-carrier or multiband Landau-level model reproducing Rxy values and plateau positions together, with the density of every pocket.
- **Summary:** Electron-side plateau values are not tied to the density counted from ν = −2.

### C-06: The sequence is that of Dirac fermions with a π Berry phase

**Claim (verbatim).** "Magnetotransport measurements reveal a half-integer Landau fan sequence, characteristic of Dirac fermions with a π Berry phase" (p. 2; Conclusion)

**Internal evidence.** The hole-side offset is the evidence. No independent Berry-phase or cyclotron-mass analysis is given. p. 4 words it more cautiously, as "consistent with Dirac band crossings", which the hole-side data do support; p. 2 and the Conclusion assert the π Berry phase.

**Literature.** Odd sequences also arise in massive WSe₂ carriers when spin splitting is comparable to or larger than the cyclotron energy [C-005].

**Alternatives.** Estimate made here. Take a three-pocket, massive band in each of two valleys, split by E_Z: levels (n + ½)ħω_c ± E_Z/2, each three-fold. If E_Z = ħω_c (g*m*/2m₀ = 1), the lowest level is alone and all higher ones pair up, giving filling 3, 9, 15, 21: the observed hole sequence with no Dirac point. Both E_Z and ħω_c scale with B, so the pattern is field-independent. It needs a particular g*m*, which the paper neither measures nor excludes (P-10); a tilted-field test would show it. It also needs the band edge at ν = −2 with no gap larger than the broadening, since the state there conducts; no calculation shows such bands. A band-overlap semimetal at these angles is predicted [C-003].

**Standard practice.** Tilted field, mass versus density, or Berry phase from low-field oscillations (P-3, P-5).

**Strongest reading.** The hole-side data are consistent with six Dirac cones (p. 4, p. 6 wording); they do not single that out or measure a Berry phase.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2; C-005; C-003
- **Would settle it:** Cyclotron mass versus density near ν = −2 (√n for Dirac, finite for massive) and a tilted-field dependence of the sequence.
- **Summary:** Consistency with Dirac cones holds on the hole side; the asserted π Berry phase is not singled out, since Zeeman-split massive bands can give the same numbers.

### C-07: Same features at other fillings and in a 3.56° device

**Check.** ED Fig. 2 shows the same steps at three fillings. ED Fig. 3 shows steps at 5–13 in the 3.56° device, but Rxx there is about 0.025 h/e² (0.65 kΩ) at zero field and rises to about 0.08 h/e², so the caption's "vanishing Rxx" does not hold; level 3 is not reached.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: ED Fig. 3
- **Would settle it:** State the residual Rxx and its origin.
- **Summary:** Steps reproduce; Rxx in the second device does not vanish.

### C-08: Persists for |E| < 0.3 V/nm

**Check.** ED Fig. 4 shows the fan at −0.05, −0.1, −0.2 and a changed one at −0.4 V/nm. No positive field and no value at 0.3 is shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: ED Fig. 4
- **Would settle it:** Fans at positive E and at ±0.3 V/nm.
- **Summary:** Shown for negative fields to 0.2 V/nm.

## Group C summary

- Verdicts: 2 Supported, 6 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02, C-05, C-06
- Registry changes made in this phase: none
