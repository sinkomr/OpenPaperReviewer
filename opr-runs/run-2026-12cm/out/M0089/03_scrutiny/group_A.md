# Phase 3: group A, Harmonic resonances

### A-01: Second-harmonic resonance

**Claim (verbatim).** "This observation demonstrates second-harmonic driving of the pentacene spin at half the Larmor frequency, in addition to the expected first-harmonic ESR." (p. 3; abstract; Fig. 2a,b)

**Internal evidence.** Fig. 2a shows a second peak at about twice the 1f field at all five frequencies (4.68-9.11 GHz), and Fig. 2b gives two straight lines. Refitting the values read from Fig. 2b gives slopes of 28.2 and 14.5 GHz/T, as quoted. The abstract's statement that high-harmonic resonances appear at integer fractions of the Larmor frequency holds for n = 2.

**Literature.** Harmonic ESR at nf = gμB B/h is known in electrically driven quantum dots [C-002, C-005]; theory for this junction type is in [C-004].

**Alternatives.** (i) A harmonic of the drive made by the generator or rf line would excite ordinary 1f ESR at the same field. The main text reports no spectral-purity measurement or filtering (P-10). Two features count against it as the whole explanation: the 72.6 GHz resonance of Fig. 2c lies above the stated 40 GHz bandwidth, and the bias dependence of 2f differs in shape from 1f (at -250 mV ΔIs is -1.45 pA for 1f and +0.7 pA for 2f), which a leaked 2f tone driving linear ESR at the same bias would not obviously give. Neither is a direct test. (ii) A separate g ≈ 4 feature is excluded by the slope.

**Standard practice.** A direct bound on drive harmonics at the junction is normal for a frequency-multiplication claim; it bears on the mechanism (C-03, C-04) more than on the existence of the resonance. (P-4, P-8, P-10)

**Strongest reading.** A resonance that appears when the generator is set to half the Larmor frequency is established.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a,b; paper: Fig. 4b,c
- **Summary:** Resonances at half the Larmor frequency are shown at five frequencies and track the field linearly.

### A-02: Third-harmonic resonance

**Claim (verbatim).** "All three harmonics are well resolved in our ESR spectra, as exemplarily shown in Fig. 4(a)." (p. 4; abstract; Fig. 4a)

**Internal evidence.** Fig. 4a shows a 3f lineshape of about 0.5 pA peak-to-peak at 6.00 GHz, about 5 % of 1f, with a noise amplitude near a third of the signal. The 3f points in Fig. 4b,c cover many bias values within |Vdc| ≤ 300 mV and vary systematically, with strong scatter. No second 3f frequency and no 3f power dependence are shown, so the defining test (resonance field scaling as 3f) is absent from the main text. The field agrees with 3 × 6.00 = 18.0 GHz.

**Literature.** The model of this paper does not produce a 3f peak (p. 5).

**Alternatives.** A third harmonic of the 6 GHz drive (18 GHz, well inside the bandwidth) at the level of a few percent in voltage is a generic property of rf sources and amplifiers and would give a signal of this order; this estimate is judgement, not a measurement of this setup. The 3f ΔIs does not follow the 1f bias dependence (Fig. 4c, scattered points), which argues against this being the whole signal. No direct control is reported.

**Standard practice.** Harmonic identification normally rests on the field-frequency relation at several frequencies (as done for 2f) and on a bound on source harmonics (P-10). (P-3, P-4, P-10)

**Strongest reading.** At one drive frequency and low negative bias, a weak resonance appears at the field expected for the third harmonic.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a-c
- **Would settle it:** 3f spectra at several frequencies and drive powers with a low-pass filter below 3f at the generator output.
- **Summary:** A weak 3f feature is seen across several biases at one drive frequency; its frequency scaling is not tested.

### A-03: Slopes of the two resonance lines

**Check.** Refit of the points read from Fig. 2b gives 28.2 ± 0.4 and 14.5 ± 0.2 GHz/T. Twice r2f (29.0 ± 0.4) differs from r1f (28.3 ± 0.3) by 1.4 combined standard errors, so the two are compatible.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2b
- **Summary:** Refit of plotted points reproduces both slopes.

### A-04: Cause of the different tip fields

**Claim (verbatim).** "The difference in Btip between the two harmonics is ascribed to field-induced changes in the magnetization of the tip" (p. 3)

**Internal evidence.** The quoted offsets are -2 ± 2 and -16 ± 6 mT. Fixing the 2f slope at half the 1f-compatible value (14.15 GHz/T) and using the points read from Fig. 2b (±4 mT each) gives Btip = -3 ± 2 mT (scatter only; the 1f slope uncertainty adds about ±5 mT) for 2f, compatible with 1f. The point-by-point offsets then drift from about -7 to +4 mT with rising field.

**Literature.** [C-008] concerns the setup; no source for the tip behaviour was read.

**Alternatives.** Slope-intercept correlation in a five-point fit; read-off or fit noise; a field-dependent tip moment (the authors' account, compatible with the drift).

**Standard practice.** An independent tip-field measurement over the same field range would test it. (P-5, P-8)

**Strongest reading.** The data allow a small field-dependent tip field; they do not require a 14 mT difference.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b and p. 3
- **Would settle it:** Joint fit of both harmonics with a common g and a field-dependent tip term, with the raw resonance fields.
- **Summary:** The difference largely follows from fitting a free 2f slope.

### A-05: Second harmonic beyond the setup bandwidth

**Claim (verbatim).** "Second-harmonic ESR enables spin resonance at B = 2.59 T, where first-harmonic resonance is beyond the bandwidth of the experimental setup." (Fig. 2c caption; p. 3)

**Internal evidence.** 2 × 36.3 GHz / 28.02 GHz/T = 2.591 T, matching the dip. (The fitted r2f and Btip would instead give 2.52 T; a fixed 14.15 GHz/T with -3 mT gives 2.57 T.) The feature is about 0.2 pA with modest signal to noise, at a single frequency.

**Literature.** [C-008] characterizes rf transmission of this kind of setup between 1 and 40 GHz.

**Alternatives.** A 72.6 GHz generator harmonic would lie outside the stated 40 GHz bandwidth; the attenuation there is not reported. A 1f resonance for 36.3 GHz would sit near 1.3 T, not 2.59 T.

**Standard practice.** A second frequency near 2.6 T would confirm the assignment; optional. (P-4, P-9)

**Strongest reading.** The claim as written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c; C-008
- **Summary:** The dip sits where g ≈ 2.00 predicts 2f resonance for 36.3 GHz drive.

## Group A summary

- Verdicts: 3 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02
- Registry changes made in this phase: none
