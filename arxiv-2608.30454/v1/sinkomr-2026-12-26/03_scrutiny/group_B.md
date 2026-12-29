# Group B: Single-stripe measurements

### B-01: Avoided crossing with one stripe

**Check.** All five deposited maps show it, and a single-magnon-mode input-output model fits them with an rms residual of 0.14 to 0.3 dB [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Deposited maps show the dispersive shift and are fitted well by a coupled-mode model.

### B-02: Coupling strength at zero angle

**Claim (verbatim).** "the gap at the avoided crossing is approx. 280 MHz yielding a coupling strength of geff /2π ≈ 140." (Sec. I, p. 2)

**Internal evidence.** No extraction procedure is described. My fit to the deposited map (Topic 2 of 05_methods.md) determines g^2/S, about 168 MHz mT, where S = df/dB of the magnon branch is poorly fixed by these maps. S = 75 to 105 MHz/mT (Topic 2) gives g/2pi = 112 to 133 MHz; the unconstrained fit returns 146 MHz (S = 127) over 14-46 mT and 119 MHz over 8-48 mT. g = 140 would need S near 117. The text's unit is missing after 140.

**Literature.** A comparable 30 nm x 900 um Py stripe gave 152 MHz [C-002].

**Alternatives.** Reading a gap from the faint branches depends on where guide lines are drawn; the drawn arrows elsewhere in Fig. 3 disagree with the quoted values (B-11).

**Standard practice.** A fit with uncertainties is normal (P-6, P-15).

**Strongest reading.** The coupling at zero angle is of order 110 to 145 MHz.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. I, p. 2; C-001
- **Would settle it:** A stated input-output fit with uncertainties, with the magnon dispersion fixed by an independent FMR measurement.
- **Summary:** Refits give about 110 to 135 MHz for physical magnon slopes; no method or uncertainty stated.

### B-03: Magnon linewidth

**Claim (verbatim).** "With a magnon damping of γ/2π ≈ 150 MHz (FWHM as determined from a control sample)" (Sec. I, p. 2)

**Internal evidence.** The control measurement is not shown and I found no data for it in the deposit. The maps themselves constrain the linewidth that enters the coupled system: gamma/S (S = df/dB) is 3.0 to 3.6 mT in the one-stripe fits, 2.8 to 3.2 at 25/-25 and 2.0 to 4.0 per stripe in the other two-stripe fits. S = 75 to 105 MHz/mT gives gamma/2pi of about 235 to 330 MHz FWHM. The maps alone do not exclude 150: holding gamma there drives S to 54 and raises the rms only from 0.139 to 0.167 dB, with g = 98. It is excluded by the slope: a Kittel mode at 5.5 GHz with the paper's simulation Ms (800 kA/m) has S of at least 70 (gamma at least about 220 MHz). Synthetic maps built from the same model recover 150 as 150 and 280 as 265. Independently of S, phi = 0 gives g^2/gamma of 47 to 54 MHz, against 131 for the paper's pair.

**Literature.** For a 30 nm x 900 um Py stripe at 1.4 K, [C-002] reports a half-width damping rate of 178 MHz, converted from its field width with about 30 MHz/mT rather than df/dB; [C-003] quotes 122 MHz for a Py/Pt bilayer. Cryogenic Py linewidths of several hundred MHz are therefore ordinary. A half width near 150 MHz would agree with the fits here.

**Alternatives.** The control sample may really have 150 MHz FWHM and the device stripe be broader (fabrication, stray fields, inhomogeneity). That would still make the device value, which is what C needs, larger than quoted. A single-mode model could absorb additional magnon modes into gamma; no second mode is resolved in the one-stripe maps.

**Standard practice.** Linewidth should be measured or fitted under the experiment's conditions with its convention stated (P-13).

**Strongest reading.** The magnon full width in the coupled device is about 0.23 to 0.33 GHz.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. I, p. 2 and Fig. 3(b); C-001; C-002
- **Would settle it:** FMR linewidth of the same film and stripe geometry at 1.6 K and 5.5 GHz, shown with its fit, plus a fit of Fig. 3 with both widths free.
- **Summary:** With a physical magnon slope, the device's own maps require about 235 to 330 MHz FWHM, 1.6 to 2.2 times the quoted value.

### B-04: Cooperativity

**Claim (verbatim).** "The corresponding cooperativity can be calculated to28,29 C= 4g2eff ≈ 97" (Sec. I, p. 2, Eq. (1))

**Internal evidence.** 4 x 140^2 / (5.36 x 150) = 97.5. The inputs carry no uncertainties. The maps give g^2/gamma of about 54 MHz at phi = 0, so with kappa = 5.36 MHz, C = 4 x 54 / 5.36 = 40. With the kappa fitted on the phi = 0 map (4.0 to 4.4 MHz), C is 47 to 54. The +/-25 maps fit a smaller kappa (2.2 to 3.4) and give 58 to 85. C well above 1 is secure.

**Literature.** [C-002] reports C = 68 for a similar stripe and resonator, in its own convention.

**Alternatives.** A smaller kappa in field than in the zero-field fit would offset the larger gamma; the paper does not use one.

**Standard practice.** Propagate uncertainties (P-3).

**Strongest reading.** The cooperativity is much larger than 1, of order several tens.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. (1); C-001
- **Would settle it:** C from one joint fit of g, kappa and gamma with uncertainties.
- **Summary:** Arithmetic is right; refits give C about 40 with the paper's kappa. C much larger than 1, its only use, survives.

### B-05: Individual strong coupling

**Claim (verbatim).** "Both individual ferromagnets exhibit strong coupling with the microwave resonator." (Abstract; title)

**Internal evidence.** The paper's case is g = 140 MHz against gamma = 150 MHz FWHM (half width 75). With the fitted widths (B-03) the magnon half width is about 125 to 175 MHz. Single stripe: g/(gamma/2) = sqrt(168 S)/(1.57 S), giving 0.99, 0.96, 0.81, 0.73 for S = 70, 75, 105, 127 MHz/mT. In the two-stripe fits g/(gamma/2) is 0.96 to 1.22 for the stripe near the field, 0.73 to 0.90 for a stripe at 45 degrees and 0.63 to 0.70 at 60 to 65 degrees. Line cuts at resonance show no resolved pair of peaks above the background, which is expected for broad hybrid modes and does not decide the point.

**Literature.** The usual criterion is g larger than both damping rates, written with half widths [C-008]. [C-002] calls a similar device strongly coupled with g = 152 and a half width of 178 MHz, so usage in the field is looser for metallic ferromagnets.

**Alternatives.** Coherent coupling with high cooperativity but g near the magnon loss rate (between strong coupling and the Purcell regime) explains the maps equally well.

**Standard practice.** State the criterion and compare like widths (P-14).

**Strongest reading.** Each stripe couples to the resonator with C much larger than 1 and a visible dispersive shift. Strong coupling in the g > kappa, gamma sense is not established for each stripe. The collective coupling of the two-stripe device at 25/-25, about 170 to 195 MHz, does exceed the half width (about 1.1 to 1.35 times).

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Abstract; Sec. I, p. 2; Fig. 4; C-001; C-002; C-008
- **Would settle it:** Independently measured cryogenic linewidths and fitted g for each stripe, compared as half widths, ideally with resolved split peaks in a line cut.
- **Summary:** Both couple with C well above 1, but g is about equal to or below the magnon half width.

### B-06: Minimum resonance field

**Check.** Fits give 21.0 mT at 0, 22.2 and 23.6 mT at -25 and +25, 28.2 and 32.2 mT at -60 and +60 [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fitted resonance fields are lowest at 0 degrees.

### B-07: Coupling largest at zero angle

**Claim (verbatim).** "Without calculating exact numbers the graphs show that as expected the coupling strength is largest for φ = 0◦ ." (Sec. I, p. 2)

**Internal evidence.** The text later quotes g = 145 MHz at +25 degrees, above the 140 MHz at 0. Refits at a common S = 90 MHz/mT give 123 (0), 122 (+25), 115 (-25), 79 (+60), 92 (-60) MHz.

**Literature.** A cosine dependence of g on angle was measured for a similar stripe [C-002].

**Alternatives.** Differences of a few percent are within the model and S uncertainty.

**Standard practice.** Compare with the cosine of the magnetization angle (P-17).

**Strongest reading.** g falls substantially by 60 degrees and is largest within the range 0 to 25 degrees.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. I, pp. 2-3; C-001
- **Would settle it:** Fitted g with uncertainties at all five angles.
- **Summary:** Coupling is larger near 0 than at 60 degrees, but 0 and +25 are not distinguished, and the quoted numbers say the opposite.

### B-08: Crossing moves with angle

**Check.** See B-06 for the values.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Seen in the figure and in the fitted resonance fields.

### B-09: No signal at 90 degrees

**Check.** The geometry predicts it and [C-002] reports it for a similar stripe, but the measurement for this device is not available. Would settle it: the 90 degree map.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. I, p. 2
- **Summary:** Data not shown; no 90 degree set found in the deposit.

### B-10: Resonance fields at plus and minus 25

**Claim (verbatim).** "we observe the respective avoided crossings as slightly different magnetic fields (φ = 25◦ at 24.25mT and for φ = −25◦ at 21.5mT)" (p. 3)

**Internal evidence.** Fits over two field windows give +25: 23.6 to 23.7 mT and -25: 22.2 mT. The quoted 24.25 and 21.5 mT differ by 2.75 mT, the fits by about 1.4 mT. The method of reading is not stated.

**Literature.** Not a literature matter.

**Alternatives.** A field defined from guide lines instead of a fit could give the quoted values.

**Standard practice.** Uncertainties and method (P-2, P-6).

**Strongest reading.** The crossing sits 1 to 3 mT higher at +25 than at -25.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3; C-001
- **Would settle it:** The definition and uncertainty of the quoted crossing fields.
- **Summary:** A difference exists, but refits give 23.6 and 22.2 mT, about half of it.

### B-11: Coupling differs between plus and minus 25

**Claim (verbatim).** "While for φ = +25◦ we have geff /2π ≈ 145 MHz we see geff /2π ≈ 127.25 MHz for φ = −25◦" (p. 3)

**Internal evidence.** The arrows labelled 2g on the two panels span about 208 and 192 MHz (+/- 10), so g is about 104 and 96 MHz, not 145 and 127 (figures/arrows_vs_text.png). Refits of the maps give 125 and 124 MHz over one window and 110 and 107 over another; at a common S the ratio is 1.05, against 1.14 quoted.

**Literature.** Not a literature matter.

**Alternatives.** The arrows may be schematic (the Fig. 4 caption calls the lines guides to the eye), but they are labelled 2g. The refits do not fix absolute values, which scale with sqrt(S); the contradiction rests on the figure, and the refits bear only on the ratio.

**Standard practice.** Text, figure and fit should agree (P-9, P-10).

**Strongest reading.** The two couplings are equal within a few percent to about 10 percent.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(b); C-001
- **Would settle it:** Fits with uncertainties at both angles.
- **Summary:** The figure's own arrows give about 104 and 96 MHz; refits give nearly equal couplings.

### B-12: Cause of the asymmetry

**Claim (verbatim).** "Both differences are most likely due to the fact that, although ±25◦ is symmetric with respect to the Py stripe, it is not with respect to the total resonator." (p. 3)

**Internal evidence.** The fitted resonance fields also differ at +60 and -60 (32.2 and 28.2 mT). A fit of B0 = Biso - Ha cos 2(phi + delta) to the five angles gives Ha = 6.5 mT, delta = 8 degrees, with residuals up to 0.7 mT; without delta the residuals reach 2 mT. Ha agrees with the demagnetizing estimate of 5.9 mT for a 12 um stripe. The other resonator segments are not where the stripe sits, so they can change the resonator frequency and Q but not the stripe's own anisotropy field.

**Literature.** Not addressed by cited work.

**Alternatives.** Field-axis misalignment of the vector magnet or the chip; magnetic history.

**Standard practice.** Test alternatives (P-5).

**Strongest reading.** The resonator layout may affect the resonator frequency; it is not shown to cause the resonance-field difference.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3; C-001
- **Would settle it:** An angle calibration, or a fine angular scan locating the easy axis.
- **Summary:** A field-angle offset of several degrees is an untested, simpler cause of the field asymmetry.

### B-13: Resonator frequency depends on angle

**Check.** Fitted resonator frequencies are 5.516 GHz at +25 and 5.501 GHz at -25 [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fits give 5.516 and 5.501 GHz.

## Group B summary

- Verdicts: 4 Supported, 5 Partially Supported, 1 Unsupported, 2 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-02, B-03
- Registry changes made in this phase: none
