# Group A: Setup, calibration and the helium benchmark

### A-01: Cable capacitance C0

**Claim (verbatim).** "the capacitive load presented by the cable was determined to be C0 = 164.674 pF from the measured cross-talk signal" (Sec. II, p. 2)

**Internal evidence.** The inputs are stated: Cc = 1.932 pF measured on the empty cell with a bridge, and the cross-talk signal. Recomputed: Vin G Cc/C0 = 10 mV x 1 x 1.932 pF / 164.674 pF = 117 µV for the helium run (G = 1) and 1.17 mV for the neon run (G = 10). Six significant figures are quoted with no uncertainty, and the raw cross-talk reading is not given. C0 enters C = C0 V0/Vin (0.214 pF for helium) and the neon V0, but the helium and neon runs use the same C0, so an error in C0 largely cancels in the V0-to-C scaling of C-05.

**Literature.** Not applicable; a calibration of the apparatus.

**Alternatives.** The cross-talk could include a contribution not from Cc (stray paths), which would bias C0. Nothing in the paper separates these.

**Standard practice.** An uncertainty with each calibration constant (P-3, P-5). Missing; it does not change a conclusion because C0 cancels in the ratio used.

**Strongest reading.** C0 is about 165 pF, from the stated inputs, with an unstated uncertainty.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II, p. 2
- **Would settle it:** a stated uncertainty and the raw cross-talk value
- **Summary:** the value follows from the stated inputs, but six figures are quoted with no uncertainty.

### A-02: Helium response matches the numerical calculation

**Check.** Fig. 2(a): the measured Argand locus (Vx up to 13.0 µV, Vy minimum -6.2 µV at Vx about 7 µV) lies on the red Bessel-series curve within the symbol width; the lumped-element curve is about 0.3 µV deeper at the minimum. The pool diameter is an adjustable parameter matched to V0, which the text says. The method is established [19, 26, 20].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 2(a) shows the calculated and measured loci agreeing closely on helium, with the fitted pool size disclosed.

### A-03: Helium density from the fit

**Check.** Recomputed from Eq. (2): 8.854e-12 x 1.056 x 32 V / (1.602e-19 x 1.3e-3 m) = 1.44e12 m^-2 (stated 1.4e12). From Fig. 2(b), sigma^-1 = 5.0 MΩ at mu^-1 = 0.90 gives a slope 5.6e6 Ω per (Vs/m²), so ns = 1/(e x slope) = 1.1e12 m^-2, and the quoted 1.2e12 corresponds to 5.2e6 (a 7% difference, about the reading uncertainty of the slope). The 14% difference from the screening value is called "good agreement"; no uncertainty on either number is given, but a 15% scatter is small for the purpose, which is a consistency check on the helium run.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** both densities recompute and agree to about 15%, adequate for a benchmark.

### A-04: Geometric factor gamma

**Check.** From Fig. 2(c) the in-phase slope is about 1.55e6 Ω per (Vs/m²) (1.45 MΩ at 0.90, reading uncertainty 5%). gamma = slope x e x ns = 1.55e6 x 1.602e-19 x 1.2e12 = 0.30, against the stated 0.29. The value is a ratio of two fitted slopes in one run, so it carries both slopes' uncertainty, not stated. Its transfer to neon is judged in C-05, D-06.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** gamma of about 0.3 recomputes from Fig. 2(c); no uncertainty is given.

### A-05: In-phase analysis is adequate for helium

**Internal evidence.** Fig. 2(c): the in-phase R is linear in the inverse vapor mobility over 0 to 1.45 MΩ, and the phase-based R follows it but ends about 14% lower (1.25 against 1.45 MΩ at mu^-1 = 0.90), so the two readings of R agree within about 15% where the lumped model is tested. The regime tested is omega R C from 0 to about 1.6 (R up to 1.45 MΩ, C = 0.214 pF, 1.1 MHz), with the lumped model matching the full calculation within 5% in Vy.

**Literature.** The lumped circuit and phase method are standard [16, 17].

**Alternatives.** The agreement could be specific to a system whose response is close to the lumped form. That is the point of C-01: for neon the lumped locus fails, so this validation does not carry over.

**Standard practice.** Validate the method on a known system (done). Single run, no uncertainty (P-3, P-19).

**Strongest reading.** For helium at 1.1 MHz and omega R C up to about 1.6, the in-phase R gives the resistance to about 15%.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** shown for helium in the tested regime; transfer to neon is judged separately (D-01).

## Group A summary

- Verdicts: 4 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-04, A-05 (for C-05, D-01, D-06)
- Registry changes made in this phase: none
