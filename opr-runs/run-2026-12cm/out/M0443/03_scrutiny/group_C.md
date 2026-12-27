# Phase 3, group C: frequency dependence

### C-01: Demonstrated up to 110 Hz

**Claim (verbatim).** "Pyroelectric energy harvesting is experimentally demonstrated at frequencies up to 110 Hz" (Abstract)

**Internal evidence.** At 110 Hz the pad current is 287 nA and the reference 192 nA (Fig. 4c): a ratio of 1.49, against 1.45 for the paper's own pad correction. Under in-phase subtraction with 1.45 × reference, the values at 1, 2, 5, 10, 20, 60, 110 Hz are 10.7, 16.1, 26.1, 30.5, 25.3, 14.6, 8.5 nA. If the pyroelectric current is instead 90° from the piezoelectric current, sqrt(red² − (1.45·blue)²) gives 13.4, 21.7, 35.4, 47.9, 54.8, 67.5, 69.3 nA. As plotted (factor 1, amplitude difference) they are 11.6, 18.1, 29.5, 37.4, 39.8, 60.7, 95.0 nA. At 110 Hz the in-phase residual is 3% of the total and changes by about 1.9 nA per 0.01 in the factor. No heater-off trace, time trace or phase is shown above 5 Hz.

**Literature.** Phase-based separation is the established route [C-013].

**Alternatives.** Pad piezoelectric current alone would reproduce the 110 Hz point with a factor of 1.49. Near the first bending resonance (speculatively ~160 Hz from the stated dimensions) the pad/reference ratio could also differ.

**Standard practice.** A heater-off measurement at 110 Hz is the minimum (P-7, P-12).

**Strongest reading.** Heating-related current is shown at low frequency (5 Hz trace); values up to roughly 10 Hz are far above any plausible piezoelectric mismatch. A 110 Hz pyroelectric current may well exist, but its presence and size are not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b, 4c; C-013
- **Would settle it:** Heater-off and heater-on waveforms of both electrodes, phase-referenced to the drive, at 20, 60 and 110 Hz.
- **Summary:** At 110 Hz the pyroelectric part rests on an unmeasured pad factor and phase.

### C-02: Signal grows with frequency, 1–110 Hz

**Claim (verbatim).** "demonstrating an enhancement of the pyroelectric signal with increasing frequency over the range of 1–110 Hz" (p.3, Fig. 4c)

**Internal evidence.** Under in-phase subtraction with 1.45 × reference, the values at 1, 2, 5, 10, 20, 60, 110 Hz are 10.7, 16.1, 26.1, 30.5, 25.3, 14.6, 8.5 nA. If the pyroelectric current is instead 90° from the piezoelectric current, sqrt(red² − (1.45·blue)²) gives 13.4, 21.7, 35.4, 47.9, 54.8, 67.5, 69.3 nA. As plotted (factor 1, amplitude difference) they are 11.6, 18.1, 29.5, 37.4, 39.8, 60.7, 95.0 nA. The sign of the trend above 10 Hz therefore depends on an analysis choice the paper does not test. With the pad factor of Fig. 4b and amplitude subtraction, as in Fig. 4b, the signal falls above about 10 Hz. With 1.34, the heater-off to reference ratio from a fit to Fig. 4a, it is roughly flat (32, 29, 26, 30 nA from 10 to 110 Hz).

**Literature.** Garn and Sharp place pyroelectric current in quadrature with the temperature wave [C-013]; thermal lag would push it toward quadrature with the piezoelectric current at high frequency, in which case the signal does rise and level off.

**Alternatives.** Uncorrected pad piezoelectric current, which grows linearly with frequency.

**Standard practice.** Robustness to the factor and to phase (P-7, P-12).

**Strongest reading.** The signal increases from 1 Hz to about 10 Hz under every treatment.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b, 4c; C-013
- **Would settle it:** Phase-resolved, heater-off-subtracted frequency sweep.
- **Summary:** Rise holds to about 10 Hz; above that the trend depends on untested analysis choices.

### C-03: 36.48 nA at 10 Hz, 70% below calculation

**Claim (verbatim).** "At 10 Hz, for example, the measured pyrocurrent amplitude is 36.48 nA, approximately 70% smaller than the calculated value of 127.46 nA." (p.3)

**Internal evidence.** 1 − 36.48/127.46 = 71%. 36.48 nA matches the unscaled difference in Fig. 4c (37.4 nA), so it lacks the pad correction applied to the 1 Hz value. With 1.45 it is about 30 nA (76% smaller); in quadrature about 48 nA (62%).

**Literature.** No outside source needed.

**Alternatives.** As B-01.

**Standard practice.** Same correction at all frequencies (P-10).

**Strongest reading.** At 10 Hz the current is well below the ideal value, by roughly 60–75%.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.3; Fig. 4c
- **Would settle it:** State which correction applies.
- **Summary:** Uncorrected, unlike the 1 Hz value; the suppression itself is robust.

### C-04: Current falls below Eq. (2) at higher frequency

**Check.** Robust to the separation problem: at 110 Hz even the whole pad current (287 nA) is far below 110 × 12.75 = 1403 nA.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Even the uncorrected total is far below the ideal value.

### C-05: Consistent with fast thermal response

**Claim (verbatim).** "consistent with the fast thermal response of the thin PZT/Si MEMS structure." (p.3)

**Internal evidence.** Heat diffusion through 12 µm takes microseconds (d²/α with α ≈ 9×10⁻⁵ m²/s for Si), so the stack itself is fast. The response including contact is not: the paper finds strong suppression by 10 Hz.

**Literature.** No outside source needed.

**Alternatives.** A rising amplitude can come from piezoelectric current alone.

**Standard practice.** Needs C-02 settled.

**Strongest reading.** The stack is intrinsically fast; Fig. 4c does not show it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** C-02
- **Basis:** paper: Fig. 4c, 4d
- **Would settle it:** Phase-resolved data (as C-02).
- **Summary:** The cited rise is not a clean measure of thermal speed.

## Group C summary

- Verdicts: 1 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-04
- Registry changes made in this phase: none
