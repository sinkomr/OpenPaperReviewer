# Group C: stand-alone hybrid performance

### C-01: Amplitude imbalance below 0.6 dB

**Claim (verbatim).** "the amplitude imbalance remains below 0.6 dB across the entire 4–20 GHz IF band" (§IV-A; also Abstract, §V)

**Internal evidence.** Fig. 6b, digitised from the embedded image for this review: the largest value in 4–20 GHz is 0.62 ± 0.01 dB (reading) at 13.1 GHz; about 3 % of the band lies above 0.6 dB. It is about 0.55 dB at 4 GHz and near 0.55 dB from 17 to 20 GHz. Fig. 6a gives the same differences (about 0.5 dB at 18.5 GHz).

**Literature.** Not cited support.

**Alternatives.** Calibration error could move the curve either way; the Fig. 6b bars are up to about ±0.2 dB.

**Standard practice.** An uncertainty on the bound (P-3, P-4). One device (P-16).

**Strongest reading.** The mean curve of the measured device stays at or below about 0.6 dB, to the one significant figure quoted. The 0.02 dB excess is inside rounding.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 6b
- **Summary:** The curve peaks at 0.62 dB, which is 0.6 dB to the precision quoted.

### C-02: Phase imbalance within ±6°

**Claim (verbatim).** "the phase imbalance remains within ±6◦" (§IV-A; Abstract: "better than … 6◦"; §V)

**Internal evidence.** Fig. 6b plots the measured phase between the outputs; imbalance is its departure from 90° (Eq. 15). Digitised for this review, it runs from 86.8° (8.7 GHz) to 97.1 ± 0.3° (16.3 GHz, reading uncertainty from line width), and exceeds 96° in parts of about 16–19 GHz. The largest imbalance is therefore about +7.1°, not within 6°. The error bars (about ±3° to ±5°) reach about 101° to 102°. Averaged over 1 GHz, to smooth the ripple, the curve still peaks near 96.3°. The simulation itself comes to about 96° there.

**Literature.** Not cited support.

**Alternatives.** The bound might refer to an average over port combinations or a smoothed curve; the figure shows neither as distinct from the plotted line, and the ripple peaks are part of the measured data. §IV-A attributes ripple to residual mismatch, growing toward the upper end; on that reading the smoothed excess over 6° is only a few tenths of a degree, but the paper states the bound without this qualification and gives no uncertainty that would support it.

**Standard practice.** Quote the maximum from the data with its uncertainty (P-3, P-15).

**Strongest reading.** Phase imbalance of the measured port-1 data is within about 7° over 4–20 GHz, with a port-combination spread of about ±4°. Below about 15 GHz it is within roughly 3°.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 6b, Eq. 15
- **Would settle it:** the numerical S-parameters, with the maximum of |Δφ| over 4–20 GHz.
- **Summary:** Fig. 6b reaches about 97°, an imbalance of 7° against the stated 6°; only a bound of about 7° holds for the plotted curve.

### C-03: Low loss

**Claim (verbatim).** "retaining a compact superconducting implementation with low loss and good quadrature balance" (Abstract)

**Internal evidence.** No loss figure is quoted anywhere. Fig. 6a shows |S31| and |S41| between −3.0 and −4.3 dB, against −3.0 dB ideal. Near 18.5 GHz they are about −3.8 and −4.3 dB, so the two outputs carry 79 % of the input (−1.0 dB). Adding reflection and isolation at about −17 and −18 dB (Fig. 7) brings this to about 83 %, leaving about 0.8 dB unaccounted. In the simulation, with tan δ = 10⁻³, the two outputs together are only about 0.3 dB below the input there. The text notes "increased insertion loss" above 15 GHz but does not quantify or explain it beyond calibration and fabrication.

**Literature.** For scale, a superconducting tandem coupler is reported with insertion loss below 0.5 dB at 26–44 GHz; the abstract gives no loss figure for its 8–18 GHz version [C-006].

**Alternatives.** Residual cable loss after fixture compensation, connector and bead transitions, radiation or box modes, film or contact loss. Nothing separates them.

**Standard practice.** State insertion loss with its uncertainty and close the power balance (P-19).

**Strongest reading.** Excess loss of the packaged, compensated measurement is a few tenths of a dB over much of the band and reaches about 1 dB near 18–19 GHz. The conductor is expected to contribute little, but the device-level loss is not shown to be low there.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 6a, Fig. 7, §IV-A
- **Would settle it:** de-embedded insertion loss with uncertainty, including a thru of the same package.
- **Summary:** Loss is never quantified; Fig. 6a implies up to about 1 dB excess near 18.5 GHz.

### C-04: No air bridges

**Check.** Figs. 3 and 5 show two edge-coupled layers joined capacitively, with the crossover at C3 and no air bridges. Lange couplers conventionally connect fingers with bridges, as [C-001] and [C-002] describe.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3; C-001; C-002
- **Summary:** The layout uses a two-layer crossover instead of air bridges.

### C-05: Isolation and reflection near −15 dB

**Check.** In Fig. 7 the measured traces lie mostly between about −15 and −22 dB from 7 to 20 GHz, with peaks near −13 dB.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 7
- **Summary:** Consistent with Fig. 7.

### C-06: Matching suitable for the IF chain

**Claim (verbatim).** "the matching remains suitable for use in the 2SB IF chain" (§IV-A)

**Internal evidence.** No match requirement is stated. The receiver does work (Fig. 8), but its IRR varies with frequency, which the paper itself ascribes to reflections (D-07).

**Literature.** Hesper et al. find that reflections, more than hybrid balance, can dominate IRR once balance is good [C-004].

**Alternatives.** The IRR ripple may be partly set by the hybrid's −13 to −17 dB reflections and isolation; nothing tests this.

**Standard practice.** State the requirement and model the cascade (P-21).

**Strongest reading.** The match allows IRR of about 10 dB or more over most of the band in this receiver; whether it limits IRR is open.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 7, Fig. 8; C-004
- **Would settle it:** a cascade calculation with measured mixer, hybrid and amplifier S-parameters.
- **Summary:** No requirement is given, and the hybrid's mismatch may shape the receiver IRR.

## Group C summary

- Verdicts: 3 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-02, C-05
- Registry changes made in this phase: none
