# Phase 3: Group A, Device and acoustic transmission

### A-01: Delay-line geometry

**Claim (verbatim).** "The delay line length was 4.2 mm, with the Co film positioned at its center and separated from the nearest IDTs by approximately 1 mm" (p. 3; Fig. 1(a), p. 4)

**Internal evidence.** The film is 4 × 4 mm2 (p. 3). Film plus two gaps of 1 mm is 4 + 2 × 1 = 6 mm. A 4.2 mm line leaves (4.2 − 4)/2 = 0.1 mm on each side. Fig. 1(a) shows the film filling the space between the IDTs, which agrees with 0.1 mm and not with 1 mm.

**Literature.** None needed.

**Alternatives.** If "delay line length" meant centre to centre of long IDTs, 4.2 mm would leave even less room for the gaps.

**Standard practice.** One consistent set of dimensions (P-15), with a scale bar.

**Strongest reading.** A film several millimetres long lies between two IDTs.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 3, film 4 × 4 mm2; paper: Fig. 1(a), p. 4
- **Would settle it:** A dimensioned layout of the device, or a micrograph with a scale bar.
- **Summary:** A 4 mm film with two 1 mm gaps needs 6 mm, not 4.2 mm; the micrograph shows the film filling almost the whole gap.

### A-02: Acoustic wavelength

**Claim (verbatim).** "resulting in an effective surface acoustic wavelength of λSAW = 16 μm, determined by λ SAW = 2(w+g)" (p. 3)

**Internal evidence.** 2 × (4 + 4) μm = 16 μm is correct arithmetic. The spectrum in Fig. 1(b) has its 11th harmonic at 3.52 GHz (the frequency in Fig. 2(a)), so the fundamental is 3.52/11 = 0.320 GHz. Velocity = 0.320 GHz × 16 μm = 5120 m/s.

**Literature.** The Rayleigh velocity on this cut is 3996 m/s (free) and 3884 m/s (metallized) [C-003]. A 16 μm device should then have its fundamental at 0.250 GHz and its 11th harmonic at 2.75 GHz, not 3.52 GHz. The measured frequencies fit 3996/0.320 GHz = 12.5 μm. The 12 μm device of the paper's reference [12] has its fundamental at 0.325 GHz and its 11th harmonic at 3.56 GHz [C-001].

**Alternatives.** A faster leaky or bulk mode could give 5.1 km/s, but the paper says the wave is a Rayleigh wave (pp. 3, 4). Film loading cannot raise the velocity by 28%, and Fig. 1(b) is set by the IDTs.

**Standard practice.** Checking f × λ against the known velocity (P-24) is the basic identification of the mode; it is not reported.

**Strongest reading.** The IDTs launch a wave with odd harmonics of 0.32 GHz; its wavelength or its mode is not the one stated.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 3; paper: Fig. 1(b), p. 4; C-003; C-001
- **Would settle it:** A measured finger period of the device whose spectrum is Fig. 1(b).
- **Summary:** With the measured 0.32 GHz fundamental, 16 μm needs 5.1 km/s; the Rayleigh velocity of this cut is 4.0 km/s, which fits about 12.5 μm.

### A-03: Time gate isolates the acoustic signal

**Claim (verbatim).** "A temporal gate centered at 145 ns with a width of 45 ns was employed to suppress unwanted electromagnetic crosstalk and isolate the acoustic signal propagating through the delay line." (p. 3)

**Internal evidence.** Transit time = 4.2 mm / 3996 m/s = 1.05 μs. Taking the 5120 m/s implied by the stated 16 μm gives 0.82 μs. The gate passes 122.5 to 167.5 ns. A signal crossing 4.2 mm in that window would travel at 25 to 34 km/s, several times faster than any wave in the A-02 estimate. At 3996 m/s the gate corresponds to paths of 0.49 to 0.67 mm.

**Literature.** Velocity from [C-003]. Reference [12] reports a gate with the same centre and span, 145 ns and 45 ns, for a delay line of 438 μm [C-001], where the transit between IDT edges is 112 ns and the window is sensible.

**Alternatives.** The gate numbers, or the 4.2 mm, may be misprinted. If either is wrong the gate may have been right; as printed, what is inside the gate is not the wave the paper describes.

**Standard practice.** A time-domain trace showing the crosstalk, the SAW arrival and the gate (P-23). None is shown.

**Strongest reading.** Some gate was applied. That it held the SAW signal is not shown and does not follow from the stated numbers.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 3, delay line 4.2 mm; C-003; C-001
- **Would settle it:** The ungated time-domain S21 of both devices with the gate drawn on it.
- **Summary:** A Rayleigh wave needs about 1050 ns to cross 4.2 mm, so a gate at 122.5 to 167.5 ns excludes it.

### A-04: Odd harmonics

**Check.** Read from Fig. 1(b), the peaks at 0.31, 0.95, 1.60, 2.23, 2.87 and 3.53 GHz divided by 1, 3, 5, 7, 9 and 11 give 0.31 to 0.32 GHz each. The plotted S21 of up to +16 dB cannot be an absolute transmission of a passive device, so the scale must be relative to an unstated reference; that does not affect the harmonic assignment.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1(b), p. 4
- **Summary:** Six peaks fall at odd multiples of 0.32 GHz.

### A-05: Choice of substrate

**Check.** The cut is often used for SAW devices and has a coupling coefficient of 5.6%, against 4.6% for Y-cut, Z-propagating LiNbO3 [C-003]. The attenuation was not checked separately.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-003
- **Summary:** The cut is a standard SAW substrate with a coupling coefficient of 5.6%.

### A-06: Field geometry maximizes the coupling

**Claim (verbatim).** "This geometry maximizes the dynamic magnetoelastic interaction responsible for exciting ferromagnetic resonance" (p. 3)

**Internal evidence.** The geometry is "forming an angle θ" with k (p. 3). No value of θ is given in the text, any caption or any figure.

**Literature.** For a Rayleigh wave and an in-plane field the coupling depends on angle and vanishes at some of them. On this substrate Ni films show it strongest near 45° and weakest at 0° and 90°, and Co films strongest near 30°, falling rapidly above that angle [C-004]; for Ni it vanishes at 90° [C-001].

**Alternatives.** Not applicable.

**Standard practice.** State θ, and show the angular dependence (P-25). The value is needed; the full dependence is needed for D-01.

**Strongest reading.** The field was in plane at some angle to k.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 3 and Fig. 1(a), θ undefined; C-004
- **Would settle it:** The value of θ and a sweep of θ from 0° to 90°.
- **Summary:** The angle θ is never given, so whether the coupling was maximized cannot be told.

## Group A summary

- Verdicts: 2 Supported, 0 Partially Supported, 1 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-03
- Registry changes made in this phase: none
