# Group D: Optical illumination and multiplexing

### D-01: Shift and broadening under light

**Check.** From the vector paths the three minima move down by about 33, 26 and 20 kHz, widths grow by 3-9% and depths fall by 1-4 dB (Fig. 7). One pair of sweeps is shown, without repeats.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 7
- **Summary:** All three dips move down by 19-33 kHz, widen slightly and become shallower.

### D-02: Attribution to photon absorption

**Check.** A shift down with added loss is the expected quasiparticle response, and the fast return in Fig. 8b argues against slow heating of the stage. Whether photons are absorbed in the film or in the substrate is not separated, and either creates quasiparticles. No laser-off-with-fibre or blocked-pixel control is reported (a note).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 7, 8
- **Summary:** The response follows the laser and has the expected signs.

### D-03: Single-tone pulsed step

**Check.** From the vector path the mean on-off differences are 2.5 dB and 5.9°; the amplitude rises within each pulse from about 2 to 3 dB. No uncertainty or laser power is given. A static shift like that in Fig. 7b would give a larger phase step, so the pulsed laser setting was presumably different; it is not stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 8a
- **Summary:** Mean steps read from the figure are 2.5 dB and 5.9°.

### D-04: Step sizes of the three pixels

**Claim (verbatim).** "The three pixels respond to every light pulse with phase steps of 5 to 7 degrees, clearly above the noise level of about 2 degrees" (Sec. IV-C; Sec. V)

**Internal evidence.** All three traces respond to each of the three pulses, and the off-state standard deviation is 1.9-2.2°. Mean steps are 5.8°, 7.7° and 6.5°.

**Literature.** None needed.

**Alternatives.** None.

**Standard practice.** Only three pulses in one 50 ms record are shown (P-9).

**Strongest reading.** Every pulse shown produces a step of about 6 to 8° in each pixel, above about 2° noise.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 8b
- **Would settle it:** Quote the step of each pixel with its uncertainty.
- **Summary:** The 5084.9 MHz pixel steps by about 8°, outside the quoted range.

### D-05: Real-time, simultaneous three-pixel readout

**Claim (verbatim).** "demonstrating real-time detection of the resonator response and simultaneous multiplexed readout of three pixels" (Abstract; Sec. IV-C)

**Internal evidence.** Fig. 8b shows three phase streams from one acquisition with common steps of 2 ms every 20 ms. 'Real time' applies to the on-board demodulation and acquisition; the 1.5 kHz notch filtering and phase rotation were applied afterwards (the paper says so). The laser was not synchronized, so the shading must have been placed from the data; the 2 ms length and 20 ms period still match the stated drive.

**Literature.** None needed.

**Alternatives.** Electrical pickup from the laser modulation could produce synchronous steps; the Lorentzian-resonance response in Fig. 7 and the two-sided amplitude and phase response in Fig. 8a make this unlikely, but no off-resonance tone is shown.

**Standard practice.** An off-resonance reference tone and a recorded laser trigger would be normal (P-3).

**Strongest reading.** As written, with filtering done offline.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 8
- **Summary:** Three tones recorded together respond to the pulses.

### D-06: Multiplexing does not degrade the response

**Claim (verbatim).** "with phase steps of 5 to 7 degrees consistent with the single-pixel measurements, confirming that multiplexing does not degrade the per-pixel response" (Sec. V (also Sec. IV-C))

**Internal evidence.** Only pixel 5 was measured alone (Fig. 8a): 5.9° against 5.8° when multiplexed. Pixels 6 and 7 have no single-tone measurement, so 'single-pixel measurements' in the plural is not shown. The two records use different pulse lengths (10 ms against 2 ms). Noise is not compared in the text; read from the figures it is 3.1° single-tone and 1.9° multiplexed, which suggests the conditions differ. DAC scaling per tone in the two cases is not stated.

**Literature.** Readout noise against number of tones is the usual measure of this [C-007].

**Alternatives.** A step set by the resonator and the light would be unchanged even if noise or crosstalk worsened.

**Standard practice.** Compare noise spectra and responsivity of each pixel with 1, 3 and 16 tones at fixed tone power (P-10, P-12).

**Strongest reading.** For pixel 5, the phase step is the same within the plot's precision with one tone and with three.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 8; paper: Sec. IV-C
- **Would settle it:** Record each of the three pixels alone and together with identical drive settings and compare noise spectra and crosstalk.
- **Summary:** A single-tone comparison exists only for pixel 5 and only for step size.

## Group D summary

- Verdicts: 4 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-05, D-06
- Registry changes made in this phase: none
