# Group A: Devices and transfer characteristics

### A-01: GIXRD shows sharp peaks only for annealed In2O3

**Check.** Fig. 1d shows four sharp reflections for annealed In2O3 and a broad hump otherwise. IZO composition is not given, which is a note.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1d
- **Summary:** GIXRD shows sharp peaks only for annealed In2O3.

### A-02: Values agree with Fig. 1g

**Check.** Peaks in Fig. 1g agree with the stated values within reading error (about 5 cm2/Vs). The 300 K field-effect value exceeds the Hall mobility of 105.1 cm2/Vs (Fig. 3c) by 39%, on a different device geometry; the paper does not discuss this. No uncertainty or device count (P-15, P-17).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1g
- **Summary:** Values agree with Fig. 1g; contact and capacitance details are not given.

### A-03: Consistent with Fig. 1h

**Check.** Consistent with Fig. 1h within reading error.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1h
- **Summary:** Consistent with Fig. 1h.

### A-04: Holds for In2O3

**Claim (verbatim).** "Transistors with different Lch exhibit near-identical SS at the same temperature" (p. 4, Fig. 2a,b)

**Internal evidence.** In2O3 curves (Fig. 2a) overlap well. In Fig. 2b the IZO minima are similar (about 38-42 mV/dec at 4 K) but the dotted 4 K curves for different Lch separate strongly in current and shape.

**Literature.** Not needed.

**Alternatives.** Noise in the low-current derivative or device-to-device threshold spread could cause the IZO spread.

**Standard practice.** Several devices per length (P-15) would separate these.

**Strongest reading.** Minimum SS does not depend strongly on Lch; full SS-ID curves coincide for In2O3 only.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b
- **Would settle it:** Show IZO transfer curves at 4 K for each Lch and several devices.
- **Summary:** Holds for In2O3; IZO curves at 4 K spread widely with channel length.

### A-05: Both SS(T) curves flatten near 40-43 mV/dec

**Check.** Fig. 2c,d flatten at about 42 and 40 mV/dec, well above the Boltzmann line.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2c,d
- **Summary:** Both SS(T) curves flatten near 40-43 mV/dec.

### A-06: Band tails are a standard explanation, but no alternative is tested and ref. 8 is about TFETs

**Claim (verbatim).** "indicating the presence of exponential band-tail states" (p. 4)

**Internal evidence.** SS saturation (Fig. 2c,d). No band-tail width is extracted or compared with the measured SS.

**Literature.** Ref. 11 treats band tails as the cause of SS saturation [C-006]. Ref. 8, the citation placed on the sentence, is a TFET versus Si MOSFET energy comparison [C-003].

**Alternatives.** Potential fluctuations and contact effects are not excluded; source-drain tunnelling is unlikely at 2 um.

**Standard practice.** Fit SS(T) to a band-tail model.

**Strongest reading.** SS saturation is consistent with band-tail states.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c,d; C-006; C-003
- **Would settle it:** A band-tail fit to SS(T) giving a tail width.
- **Summary:** Band tails are a standard explanation, but no alternative is tested and ref. 8 is about TFETs.

## Group A summary

- Verdicts: 4 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02, A-03, A-01
- Registry changes made in this phase: none
