# Group A: Device, geometry and data processing

### A-01: Co film deposition

**Check.** A routine sputtering description (60 nm, 600 K substrate, 3 × 10⁻⁷ Torr base pressure). It is a statement of procedure; no characterisation (thickness, structure) is shown, and none is needed for the claim as a statement of what was done. The film thickness enters nothing quantitative that the headline rests on.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Ordinary deposition conditions, stated; nothing in the paper contradicts them.

### A-02: Delay-line and film geometry

**Claim (verbatim).** "The delay line length was 4.2 mm, with the Co film positioned at its center and separated from the nearest IDTs by approximately 1 mm" (p. 3)

**Internal evidence.** Two statements on p. 3 cannot both hold: the Co film is "4 × 4 mm2" (A-01) and the delay line is 4.2 mm with the film at its centre and about 1 mm from the nearest IDT. A 4 mm film plus two 1 mm gaps needs 6 mm, against 4.2 mm; with a 4 mm film in 4.2 mm the gaps would be about 0.1 mm. Fig. 1a prints "4.2 mm" under the film, and its micrograph shows the film nearly filling the gap between the two IDTs, which fits the 0.1 mm reading and not the 1 mm one (read from a low-resolution bitmap, qualitative). Which dimension is wrong is not stated.

**Literature.** None needed (arithmetic of the paper's own numbers).

**Alternatives.** "4.2 mm" may be the film's transverse dimension, or the delay line length may be measured between IDT centres; neither is stated.

**Standard practice.** A dimensioned drawing (P-16). The mismatch matters for the acoustic path to the film and for the gate (A-05), but no conclusion depends on the 1 mm figure itself.

**Strongest reading.** The device is a roughly 4 mm film in a delay line of about 4.2 mm; the "1 mm" separation is inconsistent with it.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3 (4 × 4 mm²; 4.2 mm, 1 mm), Fig. 1a
- **Would settle it:** a dimensioned drawing of the device with the IDT apertures, centre-to-centre distance and film edges.
- **Summary:** Film size, 4.2 mm line length and 1 mm gaps cannot all be true (6 mm needed).

### A-03: Effective wavelength 16 μm

**Claim (verbatim).** "resulting in an effective surface acoustic wavelength of λSAW = 16 μm, determined by λ SAW = 2(w+g)" (p. 3)

**Internal evidence.** The arithmetic is right: 2(4 + 4) μm = 16 μm. The device's own harmonic spectrum does not agree with it. From Fig. 1b (axis ticks every 1 GHz, peak positions read to ±0.02 GHz) the odd harmonics sit at 0.32, 0.96, 1.61, 2.25, 2.88 and 3.52 GHz, i.e. at n × (0.3205 ± 0.002) GHz. For λ = 16 μm that gives v = f1 λ = 0.3205 × 10⁹ s⁻¹ × 16 × 10⁻⁶ m = 5.13 ± 0.05 km/s. Conversely a Rayleigh wave at about 3.9 km/s would give f1 = 3912 / 16 μm = 0.245 GHz and an 11th harmonic at 2.69 GHz, not 3.52 GHz. No odd-harmonic relabelling rescues it: 3.52 GHz / 0.245 GHz = 14.4, not an odd integer.

**Literature.** C-001 reports a Rayleigh velocity of 3912 m/s from a 325 MHz fundamental and a 12 μm wavelength on 127.86° Y-X LiNbO3, and calls that value typical of a Rayleigh SAW; the paper's device (128° Y-cut, X-propagating) is nominally the same cut. The velocity implied by Fig. 1b is 31% higher. A wavelength of about 12.2 μm (3912 m/s / 0.3205 GHz) would fit the spectrum.

**Alternatives.** The finger dimensions given are nominal ("nominal finger width w and spacing g of 4 μm"); the drawn mask may differ; or the 3.52 GHz peak may not be the Rayleigh mode. The paper does not discuss either.

**Standard practice.** Quote the measured velocity or the fundamental frequency, and check it against the cut's known Rayleigh velocity (P-27). Neither is done.

**Strongest reading.** The device launches odd harmonics at multiples of 0.3205 GHz, up to 3.52 GHz; the nominal 16 μm wavelength is not the one that produced them if the mode is a Rayleigh wave.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b, p. 3; C-001
- **Would settle it:** the measured fundamental frequency and phase velocity (e.g. from the delay time over a known distance), and the IDT mask dimensions.
- **Summary:** Harmonics at n × 0.3205 GHz imply 5.1 km/s at λ = 16 μm, against about 3.9 km/s for Rayleigh waves on this cut.
- **Phase 7 note (severity lowered from Major).** The authors' reply is that 16 μm is the nominal mask value and that the harmonic frequencies, which are what every later step uses, were measured (Fig. 1b; p. 3: the 11th harmonic was chosen because its frequency coincides with the FMR condition). No result or conclusion uses λ, and the gate problem of A-05 stands whatever the velocity (0.43-1.07 μs for any velocity from 3.9 to 5.1 km/s). The finding is a correction to a stated parameter after which every conclusion stands as written: Minor on the rubric's test. The verdict stays Contradicted, because the paper's own Fig. 1b and C-001 are inconsistent with the stated wavelength for a Rayleigh wave.

### A-04: Choice of 128° Y-X LiNbO3

**Check.** Standard substrate choice. C-001 uses the same cut (127.86° Y-X LiNbO3) for a SAW delay line and reports a Rayleigh-type velocity; the rationale given is conventional. "Low acoustic attenuation" is general knowledge not tested here.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A conventional Rayleigh-wave substrate, used the same way in the opened prior work C-001.

### A-05: Time gate isolates the acoustic signal

**Claim (verbatim).** "A temporal gate centered at 145 ns with a width of 45 ns was employed to suppress unwanted electromagnetic crosstalk and isolate the acoustic signal propagating through the delay line." (p. 3)

**Internal evidence.** The gate passes arrival times from 145 − 22.5 = 122.5 ns to 167.5 ns (if "width" is the full width; with "width" as a half-width the window is 100-190 ns). The acoustic arrival time is the path divided by the velocity.
- Using the paper's own implied velocity, 5.13 km/s (A-03): 4.2 mm / 5.13 km/s = 819 ns; even the 2.2 mm left between the 1 mm gaps (the paper's own numbers, A-02) takes 2.2 mm / 5.13 km/s = 429 ns.
- Using a Rayleigh velocity of 3.9 km/s (C-001): 4.2 mm / 3.912 km/s = 1.07 μs.
- The window's upper edge, 167.5 ns, corresponds to a path of 167.5 ns × 5.13 km/s = 0.86 mm (0.97 mm for the 190 ns edge of the half-width reading), shorter than the stated 1 mm from the IDT to the film, so on the stated geometry the wave does not even reach the Co film within the gate.
No time-domain trace is shown and no time-origin or electrical-delay offset is stated. C-001 reports the same gate values ("centered at 145 ns and spanning over 45 ns") for a delay line of 438 μm (438 μm / 3.912 km/s = 112 ns), where they fit; for a 4.2 mm line they do not.

**Literature.** C-002 notes that electromagnetic crosstalk is separated from the magnetoelastic signal by time-domain techniques, which is the logic of the gate; the logic needs the gate to sit on the acoustic arrival.

**Alternatives.** The time axis may have a reference-plane offset, or "145 ns" may be a typographical error; neither is stated. If the gate is as stated, the gated signal is not the acoustic wave.

**Standard practice.** Show the time-domain response with the acoustic arrival and the electromagnetic crosstalk labelled and the gate drawn on it, and state the gate shape (P-26, P-9, P-11).

**Strongest reading.** A time gate was used; its stated position does not match the stated acoustic delay.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 3 (gate, delay line), Fig. 1b; C-001
- **Would settle it:** the ungated time-domain response with the gate overlaid, and the velocity or arrival time of the acoustic pulse.
- **Summary:** A gate at 145 ± 22 ns cannot contain an acoustic pulse that needs 0.43-1.07 μs for the stated geometry.

### A-06: Differential transmission by linear subtraction

**Claim (verbatim).** "the differential transmission map shown in Fig. 3(c) was obtained by subtracting the linear transmission coefficients measured for the reference substrate from those measured for the Co/LiNbO₃ bilayer." (p. 7)

**Internal evidence.** The text (p. 6-7) says dB values were converted to linear, subtracted, and the result "represented in logarithmic units exclusively for visualization". A difference of linear values can be zero or negative, and its logarithm is then undefined or very negative; yet Figs. 3c and 4 have a baseline at 0 dB with symmetric scatter (about ±0.05 dB on the 7th and 9th traces, which dip to −0.07 dB; re-measured in Phase 7), as a ratio expressed in dB would give and a logarithm of a difference would not. No reference level, normalisation or definition of ΔS21 in dB is given. Check on the numbers: Figs. 3a-b give a top of about 12.2 dB over a plateau of about 10.4 dB (±0.5 dB each, read from the oblique 3D view), a difference of 1.8 ± 0.7 dB, whereas Fig. 4 shows a peak ΔS21 of 3.8 ± 0.2 dB; Fig. 3c's peak is about 3 ± 0.7 dB. The 2 dB gap between Figs. 3a-b and Fig. 4 is about 2.7 times the combined reading uncertainty, and the quantities cannot be compared further without the definition. Fig. 1b also gives 7.7 ± 0.3 dB at the 11th harmonic, against a 10.4 dB plateau in Fig. 3b (same device unspecified).

**Literature.** None needed.

**Alternatives.** Different devices or settings between Fig. 1b and Fig. 3; normalisation of ΔS21 to something not stated.

**Standard practice.** Define ΔS21 explicitly, show raw S21 of both devices on a 2D plot with an uncertainty, and state whether the reference is the same device before deposition (P-9, P-10, P-19, P-4).

**Strongest reading.** A subtraction of linear-unit S21 between the Co device and a reference was made and plotted in dB; the exact definition and the baseline are not given.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6-7, Figs. 1b, 3a-c, 4
- **Would settle it:** the equation for ΔS21 in dB, with the reference level, and the raw linear S21 of both devices.
- **Summary:** Subtraction in linear units is described, but ΔS21 in dB is undefined and its peak differs between figures (1.8 vs 3.8 dB).

## Group A summary

- Verdicts: 2 Supported, 1 Partially Supported, 0 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-03, A-05, A-06
- Registry changes made in this phase: none
