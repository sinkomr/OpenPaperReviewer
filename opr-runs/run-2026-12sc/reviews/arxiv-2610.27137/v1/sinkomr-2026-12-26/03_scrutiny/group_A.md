# Scrutiny, group A: Switch characterization

### A-01: TIB placed in the readout chain

**Check.** Fig. 1a and App. A show the packaged TIB between the package output and the first circulator. All qubit data come from one transmon and one switch, which the paper states.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1a; App. A
- **Summary:** The wiring diagram and measurements show the packaged switch in the output line.

### A-02: Operating principle

**Check.** Chapman et al. [C-004] and Rosenthal et al. [C-001] describe the tunable inductor bridge in these terms.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-004; C-001
- **Summary:** The cited device papers describe this principle.

### A-03: Published performance of the TIB

**Check.** Rosenthal et al. [C-001] report a single-TIB on/off ratio tunable above about 50 dB from 4 to 7.3 GHz and a 1 dB compression point near -98 dBm, measured near reflect mode. The sentence is, if anything, weaker than the source. The source figure is for a flux bias tuned at each frequency, not for one fixed bias.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-001
- **Summary:** The cited paper reports contrast above 50 dB from 4 to 7.3 GHz and a 1 dB point near -98 dBm.

### A-04: Single-pulse toggling

**Check.** Both stars in Fig. 1b sit at the same Φu, and Fig. 1d shows transmission switching under a Φg pulse alone.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1b, 1d
- **Summary:** Fig. 1b shows both points at one Φu and Fig. 1d shows the pulsed transition.

### A-05: On/off ratio over 5 to 8 GHz

**Check.** Read from Fig. 1c at 400 dpi: about 20 dB at 5 GHz, 42 dB at 6.17 GHz, 22 to 30 dB from 7 to 8 GHz. The drive at the device is not stated (see Topic 3 of the methods review); a 0 dBm source behind roughly 70 dB of input attenuation may lie above the cited -98 dBm compression point, so the ratio could be level dependent. That is a caveat, not evidence that the values are wrong.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c
- **Summary:** Fig. 1c reads about 20 to 42 dB over the stated range.

### A-06: On/off ratio near the resonator

**Check.** The inset of Fig. 1c reads about 24.5 to 29 dB (±1 dB) over 7.07 to 7.27 GHz, with about 24.5 to 25 dB at 7.14 to 7.17 GHz, where the noise and resonator sit.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1c
- **Summary:** The inset reads about 24.5 to 29 dB in the shaded window.

### A-07: Switching speed

**Claim (verbatim).** "The pulsed switch reaches full transmissions within 5 ns and remains flat" (p. 2)

**Internal evidence.** Fig. 1d is the only evidence. Read from a 1000 dpi crop, the green trace takes about 35 to 40 ns (±5 ns) from its steep edge near 433 ns to the flat level near 470 ns. The static probe pulse (blue) has a similarly slow edge, so the trace is limited by the probe envelope or the receiver and cannot show a 5 ns response. The flat level is 1.2 dB below static transmission, so 'full' is not what is plotted.

**Literature.** Chapman et al. [C-004] measured 15 ns, limited by a filter, and expected about 1 ns in principle, so a fast response is plausible.

**Alternatives.** The switch may well be faster than the trace shows; the paper does not deconvolve the probe edge.

**Standard practice.** P-17: a switching-time measurement needs an edge faster than the quantity claimed.

**Strongest reading.** The switched path turns on within a few tens of ns, which is short against the 10 µs readout used.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d
- **Would settle it:** A step measurement with a continuous probe and a receiver bandwidth above 200 MHz, with 10-90% times quoted.
- **Summary:** The trace shows a turn-on taking a few tens of ns; 5 ns is not resolved, and the level stays 1.2 dB low.

### A-08: Cause of the 1.2 dB deficit

**Claim (verbatim).** "1.2 dB below the statically transmitting level, which we attribute to residual miscalibration of the pulse amplitude." (p. 2)

**Internal evidence.** The deficit is visible in Fig. 1d. No sweep of pulse amplitude is shown.

**Literature.** None cited.

**Alternatives.** Flux-line filtering or a flux offset drift (Fig. 1b notes possible instability) would also lower the pulsed level.

**Standard practice.** A pulse-amplitude sweep is the normal check.

**Strongest reading.** The pulsed level is 1.2 dB below static; its cause is not determined.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 2
- **Would settle it:** Transmission against Φg pulse amplitude.
- **Summary:** No amplitude sweep or other test of the attribution is shown.

### A-09: Contrast across several GHz

**Check.** From about 5.4 to 7.9 GHz the trace lies mostly between 24 and 42 dB (±1 dB), about 2.5 GHz. Some points near 7.5 and 7.9 GHz are 22 to 24 dB, within the sense of a rounded range.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c
- **Summary:** Fig. 1c is mostly at or above about 25 dB from about 5.4 to 7.9 GHz.

## Group A summary

- Verdicts: 7 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-06
- Registry changes made in this phase: none
