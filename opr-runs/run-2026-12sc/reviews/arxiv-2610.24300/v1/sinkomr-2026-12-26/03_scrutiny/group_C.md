# Phase 3: Group C, tes operation and pulses

### C-01: Devices with low saturation power operate

**Claim (verbatim).** "demonstrating that a wide range of saturation powers are feasible with our setup" (Fig. 4 caption, p. 3)

**Internal evidence.** Read from Fig. 4 left, transitions sit at bias powers of about 10, 15, 45, 100 and 435 fW; these are far below pW-class devices, so the abstract's 'significantly lower' saturation powers holds. The sixth device shows no transition down to about 1 fW, as the text says. Bias power in transition is saturation power less background load, which the paper puts at 10-100 fW.

**Literature.** [5] describes pW-class bolometer systems.

**Alternatives.** Heating by stray power lowers the apparent bias power; it does not remove the transitions.

**Standard practice.** The paper does not say which curve is which device or how they compare with design (P-7).

**Strongest reading.** DC transitions are resolved through this readout for devices biased between about 10 and 435 fW.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4 left
- **Summary:** Five devices show transitions at bias powers from about 10 to 435 fW.

### C-02: Background load of 10-100 fW

**Claim (verbatim).** "we infer a total background load on the order of 10–100 fW" (Sec. IV, p. 3)

**Internal evidence.** Neither the expected saturation powers nor the values from the other testbed are given, and curves are not identified, so the subtraction cannot be repeated. A device with no transition is consistent with a load above its saturation power.

**Strongest reading.** A background load large enough to matter for fW devices is indicated.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV
- **Would settle it:** A table of design, reference-testbed and measured bias power per device.
- **Summary:** The design and reference saturation powers used for the inference are not given.

### C-03: Vibration and EMI contribute

**Check.** The tests named are suitable ones, but no result or size of effect is reported.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV
- **Would settle it:** Bias power with the pulse tube on and off and with the antenna driven.
- **Summary:** The antenna and pulse-tube-off data are not shown.

### C-04: Parasitic resistance 4-7 mΩ

**Check.** The fits are not shown; the method is the usual one and the value is small against R_N.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. IV
- **Summary:** A routine IV-curve fit with a plausible value.

### C-05: Multiplexed pulses on two QET channels

**Claim (verbatim).** "we see clear correlated background pulses in the two QET channels which share an absorber" (Sec. IV, p. 3; Fig. 4 right)

**Internal evidence.** Fig. 4 right shows both channels rising at the same time to many times their baseline fluctuation. This supports the abstract's proof-of-concept multiplexed readout.

**Literature.** [16] [C-012] reports shared multichannel athermal phonon events in a two-channel detector of this kind.

**Alternatives.** Accidental overlap: with the quoted ≳100 Hz rate of small events, a partner within ±0.5 ms would occur by chance about 10% of the time for events of any size (100 Hz × 1 ms); large pulses are much rarer, so the shown pair is unlikely to be chance. Common-mode electrical pickup is not tested; the different pulse shapes argue against it.

**Standard practice.** A coincidence-time histogram and an off-chip control channel would be good to have; the proof of concept does not need them (P-3, P-7).

**Strongest reading.** As claimed.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4 right
- **Summary:** A coincident pulse pair well above the baseline fluctuations is shown.

### C-06: Operating point of the pulse amplitudes

**Claim (verbatim).** "examples of correlated pulses (indicative of athermal phonon bursts) detected with two QET channels on the same chip tuned into their superconducting transition" (Fig. 4 caption, p. 3)

**Internal evidence.** Under voltage bias a heating pulse can at most remove the bias current, I0 = (P/R0)^1/2 (calculation). For R0 = 60 mΩ (0.1 R_N, assumed; the pulse bias point is not given) I0 is 0.4, 1.3 and 2.7 µA at P = 10, 100 and 435 fW. Fig. 4 right shows steps of about 3.8 µA (ch 0) and 8 µA (ch 1). An 8 µA step needs R0 below P/I² = 435 fW / 64 µA² = 7 mΩ even for the highest-power device.

**Alternatives.** A different bias point; a scale factor in the current conversion; or flux-quantum slips in demodulation (one Φ0 is about 9 µA at 227 pH, and the flux ramp samples only every 0.14 ms). The flat top of ch 0 may be saturation. None is addressed.

**Strongest reading.** Coincident pulses are detected (C-05); the amplitude scale cannot be reconciled with the rest of the paper from what is given.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4 left and right
- **Would settle it:** Bias current and resistance of both channels for this record, and the raw demodulated phase.
- **Summary:** The plotted current steps exceed what the bias current of a device biased near 0.1 R_N could supply.

### C-07: Shared-absorber pulses as expected

**Check.** [16] [C-012] reports multichannel events with a pulse shape consistent with substrate athermal phonons. The paper offers this as an expectation and says the event origins are only likely.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-012
- **Summary:** Reference 16 reports shared events consistent with substrate athermal phonons.

### C-08: Rate of low-energy events

**Check.** A visual rate with no threshold or record length cannot be reproduced. The attribution to the adhesive mounting is worded as a possibility.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. IV; no data shown
- **Would settle it:** A triggered rate above a stated threshold.
- **Summary:** No time stream, threshold or counting method is given.

## Group C summary

- Verdicts: 4 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: C-01, C-05
- Registry changes made in this phase: none
