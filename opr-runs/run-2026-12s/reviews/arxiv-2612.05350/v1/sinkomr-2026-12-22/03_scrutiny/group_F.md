# Group F: Bandwidth and sensitivity

### F-01: broadband sensor up to 34.6 GHz

**Claim (verbatim).** "operating as a broadband electromagnetic sensor up to 34.6 GHz" (abstract)

**Internal evidence.** Fig. 5a shows a dense response up to about 12.5 GHz at 10 dBm. Above 14 GHz, at 20 dBm (100 mW at the source), only a few isolated peaks leave the noise band: 14.8, 21.6, about 33 and 34.6 GHz. At 34.6 GHz the unscaled signal is about 0.65 µV against a noise band of about ±0.3 µV; Fig. 5b shows the switched step (1.18 to 1.82 µV) clearly and repeatably. T and B for Fig. 5 are not stated, and no field reversal, above-T_C or reference-resistor measurement is shown there.

**Literature.** Not needed.

**Alternatives.** RF heating or rectification at bonds and contacts would give a switched DC step without superconducting nonreciprocity (P-3, P-4). Nothing shown at these frequencies excludes it.

**Standard practice.** Show that the high-frequency voltage reverses with B and vanishes above T_C.

**Strongest reading.** A switched DC voltage appears at selected frequencies up to 34.6 GHz at high source power; it has not been tied to the superconducting mechanism there, and coverage above 14 GHz is not continuous.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5a, b
- **Would settle it:** V_DC at 14.8, 21.6 and 34.6 GHz for ±B and above 13 K; the claim of superconducting sensing fails if the step survives unchanged.
- **Summary:** Switched signals are real, but sparse above 14 GHz and without controls tying them to superconductivity.

### F-02: cutoff set by the emitter, not the material

**Claim (verbatim).** "the highest detectable frequency is not limited by the intrinsic material response but by the bandwidth of our home-made RF emitter; the discrete spectral features arise from the emitter response rather than the sample" (§2.4)

**Internal evidence.** Rests on Supplementary Note 5, not supplied. The main text shows no emitter or transmission spectrum.

**Literature.** None cited.

**Alternatives.** Resonances of bonds, sample holder and cavity; frequency dependence of the film response. Cannot be judged.

**Strongest reading.** Cannot be judged. The abstract and §3 claim only the measured 34.6 GHz, so no conclusion rests on the extrapolated cutoff.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: §2.4, Supplementary Note 5 missing
- **Would settle it:** Note 5 with a measured emitter-to-sample transmission over 0.1–40 GHz.
- **Summary:** The evidence is only in material that was not supplied.

### F-03: the switched signal comes from the input RF

**Check.** Fig. 5b shows steps synchronous with switching at three frequencies, over several cycles (P-3). This establishes that the source causes the step; it does not identify where rectification happens. The off level is about 1.1–1.2 µV, not zero.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5b
- **Summary:** On/off correlation shows the source causes the signal.

### F-04: non-zero response down to −20 dBm

**Claim (verbatim).** "we resolve a non-zero DC response down to −20 dBm input at four selected frequencies." (§2.4)

**Internal evidence.** At −20 dBm Fig. 5c reads about 1–2 µV. With the source off, Fig. 4e reads about 1.5 µV and Fig. 5b about 1.1–1.2 µV. A voltage that is non-zero is therefore not evidence of a response to the RF. No RF-off value or noise is given for Fig. 5c. The Fig. 5d slopes times 0.01 mW (−20 dBm) predict only about 0.3 µV at 2.05 GHz and less at the other three (calculation), below that background and within the grey noise band of Fig. 5a (about −1 to +2 µV, below 14 GHz).

**Literature.** Not needed.

**Alternatives.** Static offset (thermal EMF, nanovoltmeter offset, the unstated treatment of the data).

**Standard practice.** Subtract or show the RF-off level and its scatter (P-5, P-12).

**Strongest reading.** At about −10 dBm and above, the 2.05 GHz curve rises visibly above its low-power floor. The paper's detection conclusions use 0.3 mW (§2.4), not −20 dBm, so they do not depend on this sentence.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 4e, 5b, 5c
- **Would settle it:** interleaved RF on/off differences with scatter at each power down to −20 dBm.
- **Summary:** The −20 dBm value is about the same as the RF-off background.

### F-05: lowest detection power 0.3 mW at 3.6 GHz

**Claim (verbatim).** "The lowest detection power is 0.3 mW for the 3.6 GHz RF signal." (§2.4)

**Internal evidence.** The stated criterion is departure from a straight line through the origin (Fig. 5d). A constant offset makes low-power points depart from such a line whether or not the RF response is detectable, and the departure says nothing about noise. In Fig. 5d the 3.6 GHz data start near 0.1 mW, close to the line plus about 1 µV. No noise floor or signal-to-noise criterion is given.

**Literature.** Not needed.

**Alternatives.** Not applicable.

**Strongest reading.** The response is roughly linear in power above a few tenths of a mW once an offset is allowed for; the real detection limit may be lower than stated.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5d, §2.4
- **Would settle it:** noise-equivalent power from the measured voltage noise at a stated integration time.
- **Summary:** Departure from a line through the origin is not a detection limit.

### F-06: incident powers down to a few µW

**Claim (verbatim).** "at incident powers down to a few μW" (abstract)

**Internal evidence.** 0.3 mW is −5 dBm; minus 15–20 dB gives 3–10 µW (recomputed). Fig. 5d suggests a signal above background already at 0.1 mW, which would give 1–3 µW. The whole step from source power to "incident" power is the attenuation in Figure S8, not supplied, measured between two emitters, which is not the same as power delivered to the film. No impedance or coupling model is given.

**Literature.** None cited.

**Alternatives.** Coupling weaker or stronger than the two-emitter estimate by many dB; the number moves one-for-one with that estimate.

**Standard practice.** Calibrate power at the device, for example from the RF-induced change in critical current or resistance (P-2, P-12).

**Strongest reading.** At 2.05 and 3.6 GHz a signal is seen at source powers of about 0.1–0.3 mW.

- **Headline:** yes
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: §2.4, Fig. 5d, Figure S8 missing
- **Would settle it:** Figure S8 and a calibration of the power absorbed by the film.
- **Summary:** The µW figure depends entirely on an attenuation measurement that was not supplied.

### F-07: responsivity 10⁻²–10⁻¹ V/W

**Claim (verbatim).** "the device achieves a responsivity of 10-2–10-1 V W-1." (§2.4)

**Internal evidence.** Rests on Supplementary Note 7. The slopes of Fig. 5d, per watt of source power, are about 0.03 (2.05 GHz), 0.02 (3.6), 0.005 (7.55) and 0.0015 V/W (12.15); only the first two fall in the quoted range. Referred to power after 15–20 dB loss, the 3.6 GHz value would be about 0.6–2 V/W (calculation).

**Literature.** None cited.

**Alternatives.** Not applicable.

**Strongest reading.** Cannot be judged: the power reference is not stated.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5d, Supplementary Note 7 missing
- **Would settle it:** Note 7 stating frequency and power reference.
- **Summary:** The definition is in missing material and the main-text slopes span a wider range.

## Group F summary

- Verdicts: 1 Supported, 1 Partially Supported, 2 Unsupported, 0 Contradicted, 3 Cannot Evaluate
- Claims that other groups depend on: F-01, F-06
- Registry changes made in this phase: none
