# Group C: Power-dependent redox response

### C-01: Power-dependent redox signature

**Claim (verbatim).** "the microcavity exhibits pronounced excitation-power-dependent changes in the redox-sensitive Raman signatures of Cytc, consistent with photoinduced reduction of its heme iron" (arXiv abstract, sentence 5)

**Internal evidence.** Fig. S1a shows the plotted value rising from about 1 at 0.6 mW to 14–15 at 18–24 mW, with one point of 25.9 at 14 mW. No spectra, time series or power-decrease run are shown. The SI calls the dataset it analyses one "exhibiting greater scatter" (p. 6), so the missing main text may hold better data.

**Literature.** The 750 cm⁻¹ band is a marker of reduced c-type cytochromes and a peak near 1638 cm⁻¹ appears in the oxidised cytochrome c spectrum [C-007], so a rising ratio is the expected direction for reduction.

**Alternatives.** Heating (modest heating reduces cytochrome c efficiently), direct heme photoreduction without any semiconductor [C-006], irreversible photodamage, and power-dependent baseline or background are not excluded by anything in the file.

**Standard practice.** Spectra, up-and-down power cycling and exposure-time dependence (P-14, P-15).

**Strongest reading.** In one microcavity dataset the I750/I1635-type ratio rises strongly with power, in the direction expected for reduction.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S1a; C-007
- **Would settle it:** Spectra at each power plus a return to low power on the same spot.
- **Summary:** One scattered ratio-versus-power series supports the trend; spectra and alternatives are absent.

### C-02: Ratio from 0.5 to 7.1

**Claim (verbatim).** "Raman intensity ratio increases from approximately 0.5 in aqueous solution to 7.1 in the microcavity under moderate excitation" (arXiv abstract, sentence 6)

**Internal evidence.** No solution measurement is in the file, "moderate excitation" is not defined, and no point of Fig. S1a reads 7.1. The ratio name is garbled in the listing; it is taken to be I750/I1635 from the SI.

**Literature.** No outside source bears on this claim.

**Alternatives.** The cavity response differs at 554 and 583 nm (model: mean |E|² ratio about 0.64 at the design resonance, about 0.2 to 1.7 for resonance shifts of +4.5 to −4.5 nm), so solution and cavity ratios are not on the same spectral footing.

**Standard practice.** Same power, optics and processing for both samples, with a spectral-response correction (P-16).

**Strongest reading.** Nothing can be established from this file.

- **Headline:** yes
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: abstract; paper: Fig. S1a
- **Would settle it:** Solution and cavity spectra at stated equal power, corrected for the cavity spectral response.
- **Summary:** Evidence is in the missing main text.

### C-03: Ratio 15.4 at higher power

**Claim (verbatim).** "reaching 15.4 at higher laser power" (arXiv abstract, sentence 6)

**Internal evidence.** The 24 mW point of Fig. S1a, the highest power, reads 15.4 (15.44 on re-digitising), as the abstract states. The same series has 25.9 at 14 mW, so 15.4 is not its maximum, no uncertainty is given, and the SI does not say this series is the abstract's.

**Literature.** No outside source bears on this claim.

**Alternatives.** Spot-to-spot variation or a different dataset could give another value.

**Standard practice.** Uncertainty and replicates (P-11, P-13); their absence is a caveat.

**Strongest reading.** One series gives 15.4 at 24 mW, as claimed; its precision is unknown.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S1a
- **Summary:** Fig. S1a reads 15.4 at the highest power; the point has no uncertainty or replicate.

### C-04: Nonlinear saturating response

**Claim (verbatim).** "This nonlinear, saturating response" (arXiv abstract, sentence 7)

**Internal evidence.** Refits of the digitised points: a saturating curve has residual sum of squares 154, a straight line 221, when all nine points are used; without the 14 mW point, 13 against 31. Saturation is suggested mainly by the 18, 20 and 24 mW points. The fitted half-saturation power is about 6.7 mW with a linearised standard error of about 12 mW.

**Literature.** No outside source bears on this claim.

**Alternatives.** A sublinear trend could also arise from photodamage or heating at high power.

**Standard practice.** More powers, replicates, error bars and power reversal.

**Strongest reading.** The series is sublinear and suggests saturation; the saturation power and limit are poorly constrained.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S1a
- **Would settle it:** Replicated power series with uncertainties extending well above the half-saturation power.
- **Summary:** Nine unreplicated, scattered points weakly favour a saturating curve.

### C-05: Controls

**Claim (verbatim).** "is absent in solution and strongly attenuated in noncavity porous silicon" (arXiv abstract, sentence 7)

**Internal evidence.** No solution or noncavity data are in the file.

**Literature.** Ferricytochrome c photoreduces in solution under 403 and 266 nm excitation [C-006], so the absence at 532 nm in solution needs to be shown with matched irradiance.

**Alternatives.** Lower local intensity, shorter residence or diffusion of protein out of the beam in solution could suppress an effect there.

**Standard practice.** Controls at matched irradiance and exposure (P-6).

**Strongest reading.** Nothing can be established from this file.

- **Headline:** yes
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: abstract; C-006
- **Would settle it:** Power series on solution and noncavity pSi at matched irradiance and dwell time.
- **Summary:** The control data are in the missing main text.

### C-06: Stationary state at each power

**Claim (verbatim).** "as confirmed experimentally by the establishment of a stable Cytc reduction level at each irradiation power" (SI p. 4)

**Internal evidence.** No time-resolved data are in the file.

**Literature.** No outside source bears on this claim.

**Alternatives.** Slow irreversible reduction or damage would also look stable over short windows.

**Standard practice.** A time trace at each power.

**Strongest reading.** Nothing shown.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 4
- **Would settle it:** Ratio against exposure time at each power.
- **Summary:** No time series is supplied.

## Group C summary

- Verdicts: 1 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 3 Cannot Evaluate
- Claims that other groups depend on: C-01, C-04
- Registry changes made in this phase: none
