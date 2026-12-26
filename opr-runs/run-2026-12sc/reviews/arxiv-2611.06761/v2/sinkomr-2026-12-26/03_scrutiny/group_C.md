# Group C: Noise measurements

### C-01: System noise of 2.5–3.5 quanta

**Claim (verbatim).** "The system noise performance, as measured by a variable-temperature noise source, is 2.5-3.5 quanta." (Abstract; Sec. IV D 1; Sec. VI)

**Internal evidence.** Fig. 3, with Fig. 7 showing linear VTS fits. Composite read from the vector figure over 300–700 MHz: median 3.00, range 2.42–4.89; 89 % of points within 2.5–3.5 and 9 % above 3.5, namely 300–315 MHz (up to 4.9, i.e. 1.4 quanta above the range), 573–591 MHz (up to 3.9) and near 694–700 MHz (rising to 4.4 by 710). The text does state a gap in uniform coverage near 580 MHz (hysteresis at the 1.45 GHz pump, Sec. IV D 1) and degraded idler frequencies below 300 MHz; the abstract and Sec. VI give 2.5–3.5 quanta for 300–700 MHz without the exception. With the stated 0.25–0.33 quanta uncertainty the 3.9 near 580 MHz is marginal, while the 4.9 near 300 MHz is not. A rough refit of the points in Fig. 7b gives 3.1 quanta at 400 MHz and 2.6 at 630 MHz, consistent with Fig. 3. The quantity is N_ex in Eq. (6), the noise added by the whole chain referred to the VTS output, excluding the signal's own half quantum.

**Literature.** The predecessor reports about 2 quanta of "total system noise" at 500–800 MHz [C-001] with a two-load Y-factor; its convention may differ, and the paper does not compare the two.

**Alternatives.** A temperature error at the source shifts N: 4 mK is 0.21 quanta at 400 MHz (4 mK / 19.2 mK per quantum) and 0.13 at 630 MHz, so it cannot remove the edge excess. Follow-on HEMT noise is addressed by the pump-power study (Fig. 4) at 1.3 GHz only.

**Standard practice.** P-18: the signal gain at the noise operating points is not given (the text says 20–23 dB peak idler-band gain), so the more than 30 dB of Fig. 1 and this noise are not shown at the same settings; Fig. 4 indicates higher pump power does not worsen noise at 1.3 GHz. P-12: captions and text agree on about 3 quanta.

**Strongest reading.** Added noise is about 2.5–3.5 quanta (median 3.0) over about 320–570 and 595–695 MHz, rising to about 4–5 at the band edge near 300 MHz and to about 4 near 580 and 700 MHz, using eight pump settings.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3
- **Would settle it:** Quote the range with its frequency intervals, or the median and maximum over 300–700 MHz.
- **Summary:** Holds over about 90 % of 300–700 MHz; exceeds 3.5 quanta near 300, 580 and 700 MHz.

### C-02: Noise reproducible at 5 %

**Check.** Stated for repeats within a cooldown and one month apart; no repeat traces shown. Data were taken without a shield, and E-03 adds an independent repeat with one.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Asserted repeatability, consistent with E-03.

### C-03: Three tuning steps cover 390–480 MHz

**Check.** From the 1.3, 1.325 and 1.35 GHz curves of Fig. 3, the best of the three over 390–480 MHz has a median of 2.74 and a maximum of 3.12 quanta; 96 % of points are at or below 3.0. Any two of the three reach 4–5 quanta somewhere.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Holds within the stated 0.25–0.33 quanta uncertainty.

### C-04: Noise floor with rising pump power

**Check.** Fig. 4: the minimum falls from about 5 quanta at −1 dB to about 2.6 at baseline, +0.5 and +1 dB, while the low-noise bandwidth widens.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Shown directly for the 1.3 GHz pump.

### C-05: Where the noise above the quantum limit comes from

**Claim (verbatim).** "The noise above the quantum limit could be due to defects in the TWPA that create hotspots and thermal noise. It could also be due to poor thermalization in the internal components of the diplexers" (Sec. IV D 1, p. 8)

**Internal evidence.** Two candidates are offered as possibilities, without a test. The conclusion says further testing is needed to separate intrinsic noise from input loss.

**Literature.** The predecessor measured 0.7–1 dB insertion loss in the signal band and about 1.5 dB in the idler band for a device of this design [C-001], and modelled about 1 quantum of added noise from the TWPA. Loss is treated as an input-side noise term by Malnou et al. [C-007].

**Alternatives.** Loss inside the TWPA and in the diplexers and cable is the most ordinary candidate and is not named here. Estimate: for cold loss of transmission η ahead of an ideal amplifier, N = 1/η − 1/2; reaching 2.5 needs η = 1/3 (4.8 dB). So a dB or so of passive loss accounts for part, not all. The data also bound the loss that follows the mixing-chamber temperature (E-02).

**Standard practice.** P-7, P-17: the path from VTS to TWPA was not measured in place (the diplexers were only "validated" at 10 mK).

**Strongest reading.** Hotspots and poorly thermalized diplexers are possible contributors; device and path loss are others.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV D 1; C-001
- **Would settle it:** Measure cold insertion loss from VTS to TWPA input and across the TWPA, and repeat the noise fit with the VTS switched directly to the TWPA.
- **Summary:** The offered causes are possible, but the list omits insertion loss of the device and input path, for which numbers exist.

### C-06: Reference plane at the VTS output

**Check.** Follows from Fig. 2: every element after the VTS attenuator is inside the fitted chain.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Correct description of the method.

### C-07: No heating–cooling hysteresis

**Check.** Footnoted observation; no data shown. The two lowest-temperature points in Fig. 7 lie on the fit.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Asserted, consistent with Fig. 7.

### C-08: "Near-quantum-limited" readout

**Claim (verbatim).** "Near-Quantum-Limited Readout" (Title)

**Internal evidence.** Added noise of 2.5–3.5 quanta is 5–7 times the half-quantum minimum for phase-preserving amplification; including the signal vacuum, the total is 3–4 times the standard quantum limit of 1 quantum.

**Literature.** The definitions match Malnou et al. [C-007]. A few quanta referred to the input is commonly called near-quantum-limited in this field.

**Alternatives.** None.

**Standard practice.** P-10: the text gives the numbers beside the label.

**Strongest reading.** The chain is within a few quanta of the quantum limit over most of the band.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Conventional use of the term, with the numbers stated.

## Group C summary

- Verdicts: 6 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01
- Registry changes made in this phase: none
