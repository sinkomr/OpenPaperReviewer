# Phase 3: Group C, Quantum point contacts

### C-01: Normal-state plateaus

**Check.** D1 shows clear plateaus at 1, 2 and near 3 G0; D2's are weaker but present at 1 and near 2. Without series subtraction the values are near integers.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a, b
- **Summary:** Clear plateaus in D1, weaker in D2.

### C-02: Enhancement in most devices

**Check.** Fig. S4 (15 devices, one not measured): 12 peak above 1.7 G0, three between about 1.5 and 1.65. At exactly zero bias two devices sit near 0.6 G0, which the sentence does not concern since it reads the plateau maximum.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S4
- **Summary:** 12 of 15 devices exceed 1.7 G0 at their maximum.

### C-03: D1 plateau and T1

**Check.** 2T²/(2−T)² = 1.9 gives T = 0.987. The plateau reads 1.9 ± 0.02 G0 and the normal plateau 1.00. Eq. 1 is the Beenakker formula [C-004]. T1 is the mode transmission within that zero-temperature model.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a; C-004
- **Summary:** Recomputes: T = 0.987 from 1.9 G0.

### C-04: Plateau approaches 4e2/h

**Claim (verbatim).** "quantum point contacts show strong Andreev enhancement, with the first conductance plateau approaching 4e2/h, the limit of perfect Andreev reflection." (Abstract)

**Internal evidence.** D1 1.9 G0 flat plateau; D2 1.75–1.9 G0; S4 peaks mostly 1.8–1.95 G0, returning to 1.0 at 50 mT, which is a built-in control (P-4). The about 60 Ω series resistance, not subtracted, would only lower the reading.

**Literature.** 4e²/h per mode is the Beenakker limit [C-004]; doubling was seen earlier in other 2D systems.

**Alternatives.** Supercurrent contribution in a voltage-biased measurement would give a sharp zero-bias peak, not the broad enhancement up to the gap; panels k, o of S4 show small cusps.

**Standard practice.** Many devices and a normal-state control: done. (P-3, P-4, P-7, P-11)

**Strongest reading.** As written, for most devices.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a, b; paper: Fig. S4
- **Summary:** Plateaus of 1.75–1.95 G0 in most devices, removed by field.

### C-05: GS follows Beenakker

**Claim (verbatim).** "In the single-channel regime, the measured relation between GS and GN follows well the Beenakker prediction, with some device-to-device variation (Fig. 3c, Fig. S7 and Fig. S8)." (p. 5)

**Internal evidence.** Read from Fig. 3c, D2 has GS/theory ≈ 0.6 at GN = 0.02, 0.03, 0.1, 0.2 and 0.5 G0; D1 has 0.8–0.9 at 0.1–0.5 and exceeds theory below 0.1. Fig. S7b (D2 again) and S7c (a third device) lie below the T = 0 curve, S7c by up to a factor of about 4 near GN = 0.5. S8 shows the result depends on how GN is defined: for D2, GN taken at −0.5 mV puts several points on or above the curve, the other finite-bias choices mostly further below.

**Literature.** The formula is as in [C-004].

**Alternatives.** Different gate position between the two field values (excluded per caption), GN at 50 mT not equal to the zero-field transmission, finite bias/temperature, or energy-dependent transmission. None is tested for the deficit.

**Standard practice.** Ratio or residual plot, which the log–log axes hide (P-9). (P-9, P-14)

**Strongest reading.** The trend over four decades follows the two-mode-squared law; at the level of the data the measured GS is typically 0.5–0.9 of the prediction in the mid range.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c; paper: Fig. S7; paper: Fig. S8
- **Would settle it:** GS/GS,theory against GN for all devices, with the offset explained.
- **Summary:** Overall shape agrees over decades, but data sit a factor 0.5–0.9 below theory in the mid range.

### C-06: D2 follows throughout

**Claim (verbatim).** "Device D2, for example, follows the prediction throughout the experimentally accessible conductance range" (p. 5, Fig. 3c)

**Internal evidence.** Points read from a 600 dpi crop (GN, GS in G0): (0.023, 1.7e-4), (0.032, 3.3e-4), (0.10, 3.5e-3), (0.22, 1.8e-2), (0.53, 0.16). The formula 2GN²/(2−GN)² gives 2.7e-4, 5.3e-4, 5.5e-3, 3.0e-2, 0.26. Ratio 0.59–0.63 everywhere, far outside the reading uncertainty (about ±5%) and the error bars. Fig. S7b shows the same device below its T = 0 curve.

**Literature.** Formula as in [C-004].

**Alternatives.** A horizontal shift of GN by about 1.3 would reconcile the data. The authors' best reply is Fig. S8d: GN taken at −0.5 mV brings much of D2 to the curve. But Fig. 3c, which the sentence cites, uses GN at 50 mT, and the other three definitions in S8d mostly leave D2 below.

**Standard practice.** Residuals (P-9). (P-9, P-14)

**Strongest reading.** D2 follows the shape of the prediction with a roughly constant deficit of about 40%.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c; paper: Fig. S7b; paper: Fig. S8d
- **Would settle it:** The numerical GS, GN data with the formula overlaid as a ratio.
- **Summary:** With the GN of Fig. 3c, D2 lies a nearly constant factor 0.6 below the prediction from 0.02 to 0.5 G0.

### C-07: Residual DOS

**Check.** The Gqp/GN = 2% curve runs through D1's low-GN points within their error bars, so 'consistent with' and the number within that model hold. It is not unique: see C-08.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S7a
- **Summary:** The stated model fits; it is one of two that do.

### C-08: Thermal broadening unlikely

**Claim (verbatim).** "The excess conductance is unlikely to result from thermal or lock-in excitation broadening because the associated energy scales are both much smaller than the induced gap." (p. 5)

**Internal evidence.** In Fig. S7a the thermally broadened BTK curve at T = 0.2 K (kBT = 17 µeV, still much smaller than εg) passes through the excess low-GN data about as well as the 2% residual-DOS curve. The fridge base is 70 mK and no electron temperature is given. In S7b the 0.2 K curve overshoots another device.

**Literature.** None needed.

**Alternatives.** Electron temperature near 0.2 K in D1's cooldown, or photon-assisted or noise broadening.

**Standard practice.** Measure the electron temperature or the temperature dependence of the excess (P-5). (P-5)

**Strongest reading.** Broadening with T ≤ 0.1 K cannot explain the excess; with T ≈ 0.2 K it can.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S7a; paper: Methods (70 mK)
- **Would settle it:** Temperature dependence of GS at fixed low GN, or an electron thermometry value.
- **Summary:** The paper's own 0.2 K curve reproduces the excess; electron temperature is not reported.

### C-09: Zero-bias doubling and dip

**Check.** Fig. 3d reads 1.9–1.95 against 1.0 at high bias with a shallow dip (D1). Fig. S4 shows the same in many devices; two have deep dips to about 0.6 G0.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3d; paper: Fig. S4
- **Summary:** D1 matches; most other devices behave similarly.

### C-10: Gap edges and suppressed subgap

**Check.** Visible in Fig. 3e and S6 over two to three decades.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3e; paper: Fig. S6
- **Summary:** Clear in the main and supplementary spectra.

### C-11: Induced gap 110 µeV

**Claim (verbatim).** "We therefore adopt the positions of the gap-edge peaks as an operational measure of the induced gap, εg ≈ 110 µeV, with similar values for most devices (see Fig. S5)." (p. 5)

**Internal evidence.** Tallest peak on each side in Fig. S5, from pixel positions (±0.01 mV), 13 measured devices, mean of the two sides: 0.16, 0.17, 0.15, 0.16, 0.115, 0.18, 0.14, 0.145, 0.05, 0.125, 0.13, 0.135, 0.145 mV. Median 0.145 mV; only two or three are within 0.01 of 0.11–0.12. D1 is one of them (0.115). The S5 caption says peaks at 100–180 µV.

**Literature.** None needed.

**Alternatives.** For noisy panels (l, n) the tallest point may not be the gap edge; excluding them does not move the median below 0.14.

**Standard practice.** Tabulate εg per device (P-12). (P-9, P-12)

**Strongest reading.** D1 has εg ≈ 110–115 µeV; most other devices show about 130–175 µeV.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S5
- **Would settle it:** A table of peak positions for all devices in Fig. S5.
- **Summary:** Fig. S5 peaks have a median near 145 µeV; 110 µeV is D1's value, not the typical one.

### C-12: BCS DOS reproduces subgap

**Check.** In S6a–c the curves follow the data over about two decades inside the gap and depart above it; S6d less so. Only T = 0.1 K is stated of the parameters.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S6
- **Summary:** Agreement as described; parameters incompletely stated.

## Group C summary

- Verdicts: 8 Supported, 1 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-04
- Registry changes made in this phase: none
