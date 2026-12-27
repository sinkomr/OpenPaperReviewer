# Group E: AC rectification and absolute diode

### E-01: Half-wave output with phase-reversible polarity.

**Check.** Fig. 4a shows about 8–10 nA in one half-cycle and a flat baseline (offset about −1 nA) in the other, reversing with phase.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p.7; Fig. 4a
- **Summary:** Half-wave output with phase-reversible polarity.

### E-02: Two audio frequencies and two devices; Fig. 8d appears sign-inverted.

**Check.** Data at 61 and 101 Hz and on Device 2 support repeatability at those points, not a bandwidth. In Fig. 8d both outputs have the sign opposite to Vbias, unlike Figs. 4a and 7; an uncorrected amplifier inversion would explain it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Ext. Fig. 7; Ext. Fig. 8c,d
- **Would settle it:** More frequencies, and an explanation of the Fig. 8d sign.
- **Summary:** Two audio frequencies and two devices; Fig. 8d appears sign-inverted.

### E-03: Half-wave voltage of about 11 µV reverses with phase.

**Check.** 0.43 µA through about 25 Ω gives the plotted 11 µV; the other half-cycle stays at zero within noise of a few µV.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p.7; Fig. 4b
- **Summary:** Half-wave voltage of about 11 µV reverses with phase.

### E-04: Pulses flat at about 370 µV are shown.

**Check.** Fig. 4c shows flat pulses near 2Δ/e at one amplitude and 10 Hz; each lasts about a quarter period.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p.9
- **Summary:** Pulses flat at about 370 µV are shown.

### E-05: Reverse current flows through a low-resistance branch for part of each half-cycle.

**Claim (verbatim).** "we implement a proof-of-concept “absolute diode” that combines zero forward resistance with strongly suppressed reverse conduction" (Abstract)

**Internal evidence.** Forward bias is at V = 0 up to 0.45 µA. In reverse, Fig. 4c left shows the current rising to −0.45 µA at only about −7 µV (about 16 Ω, 0.1 RN) before the voltage jumps to about −365 µV; only on the return does the junction stay at the gap voltage. The square pulses fill about a quarter of each period. The source is a current bias, so the reverse current is the source current throughout. The text's 'throughout the return half-cycle' describes the falling quarter.

**Literature.** Gap-voltage hysteresis is ordinary underdamped-junction behaviour.

**Alternatives.** Switching–retrapping hysteresis (the paper's own explanation) gives history-dependent voltage, not a static reverse-blocking characteristic.

**Standard practice.** A voltage-bias or loaded-circuit demonstration of blocking (P-11).

**Strongest reading.** Zero forward voltage, and after reverse switching a high-voltage state until retrapping; not a diode that blocks reverse current from the start of reverse bias.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4c; p.9
- **Would settle it:** Reverse current versus time into a realistic load, over the whole reverse half-cycle.
- **Summary:** Reverse current flows through a low-resistance branch for part of each half-cycle.

## Group E summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: see Depends on lines
- Registry changes made in this phase: none
