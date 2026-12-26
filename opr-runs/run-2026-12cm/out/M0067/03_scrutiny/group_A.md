# Phase 3: Group A, Architecture, electronics and cryogenics

### A-01: Integration of four functions

**Check.** Fig. 2 shows capacitance maps, Fig. 3 topography, Figs. 6-7 I-V and noise from the instrument. Simultaneous I, V and detector traces appear in Fig. 5(b).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Each of the four functions is shown with data.

### A-02: Converter bandwidth and gain

**Check.** Internal evidence: 10-90 % time of the output step is 18-19 +/- 3 us, so f = 0.35/t_r = 19 kHz. Output step 1.7 V for a 19 mV step through 1 MOhm (19 nA) gives 0.09 V/nA.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The step response in Fig. 4(b) gives about 19 kHz and the gain about 0.09 V/nA.

### A-03: Schematic values against bandwidth

**Claim (verbatim).** "The finite rise and fall times reflect the bandwidth limitation (about 20 kHz) of the first stage." (Caption of Fig. 4)

**Internal evidence.** Fig. 4(a) draws the first stage with 1 MOhm in parallel with 18 pF: f = 1/(2 pi x 1e6 Ohm x 18e-12 F) = 8.8 kHz, a 10-90 % time of 40 us. The measured output step takes 18-19 us (about 19 kHz), which corresponds to an effective capacitance near 8 pF.

**Literature.** No outside source is needed.

**Alternatives.** Either the capacitor value in the drawing differs from the built circuit, or the pole is not set by this capacitor. Nothing in the paper says which.

**Standard practice.** A schematic should carry the built values (P-9).

**Strongest reading.** The measured bandwidth of about 20 kHz holds; the attribution to the drawn first stage does not follow from the drawn values.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4(a,b)
- **Would settle it:** The actual feedback capacitance, or a measured transfer function of the first stage alone.
- **Summary:** The drawn 1 MOhm and 18 pF give 8.8 kHz, not 20 kHz.

### A-04: Tank parameters

**Check.** Three 100 kOhm resistors in parallel give 33.3 kOhm (Fig. 5a, Sec. VI); spectra in Fig. 5(c) peak near 9.87-9.88 MHz; with L = 3.0 uH this needs C = 87 pF, consistent with the 90 pF drawn.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Three 100 kOhm resistors give 33 kOhm; spectra peak at 9.87-9.88 MHz.

### A-05: Cryogenic first stage

**Check.** The stated gain of about 1 dB is presumably a voltage gain; transforming from tens of kOhm to 50 Ohm then still gives large power gain, so later-stage noise is suppressed. No noise budget is shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A cryogenic impedance-transforming stage gives large power gain even at unit voltage gain.

### A-06: Temperature of sample and amplifier stage

**Claim (verbatim).** "a temperature of 4.2 K has been achieved at both the sample and the cryogenic gain stage" (Sec. II)

**Internal evidence.** Thermometers T1 and T2 are drawn in Fig. 1(a) but no reading is given. The noise fits fix T = 4.2 K rather than determine it, and the Au points near zero bias (Fig. 6c) do not test it: they scatter below the fitted floor.

**Literature.** Not a literature question.

**Alternatives.** A HEMT drawing 2-3 mA can run warmer than the bath; the sample may too. Nothing shown excludes a small offset.

**Standard practice.** The thermometer readings, or a zero-bias noise check (P-12).

**Strongest reading.** The design is intended to hold both near 4.2 K; no measurement is shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II, Fig. 1(a)
- **Would settle it:** The T1 and T2 readings under operating conditions.
- **Summary:** No thermometer reading is reported.

### A-07: Hold time

**Check.** No temperature-time record or boil-off measurement is shown. A log of T1 and T2 over the run would settle it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II
- **Would settle it:** the measurement or record named in the check above
- **Summary:** A hold time is stated with no temperature log.

## Group A summary

- Verdicts: 4 Supported, 1 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02
- Registry changes made in this phase: none
