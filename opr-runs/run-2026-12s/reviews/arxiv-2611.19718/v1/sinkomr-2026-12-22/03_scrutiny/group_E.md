# Group E

### E-01: Field modulation

**Check.** Fig. 5 shows a central maximum of about 90 µA, side lobes and minima of 3–16 µA for both polarities. A field-independent short could not give this depth.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Clear interference pattern.

### E-02: Offset is background field

**Check.** Both polarities peak at the same field (about −0.3 mT), which argues against a self-field or current-direction asymmetry. Earth's field (about 0.05 mT) is too small alone, so the remanent field would dominate; no field-reversal or degauss test is shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Same offset for both polarities.

### E-03: 90 µA against 65 µA

**Claim (verbatim).** "The critical current at the central maximum is 90 µA for both polarities. This is about 40 percent higher than the approximately 65 µA obtained from the shielded IV measurement" (III-C)

**Internal evidence.** Fig. 5 maxima read 89.5 µA (positive) and 86 µA (negative); Fig. 4b gives 64 µA at 35 K. 90/64 = 1.41.

**Standard practice.** P-15.

**Strongest reading.** Maxima of about 90 and 86 µA, about 35–40% above the shielded value.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Figs. 4b, 5
- **Would settle it:** Quote both polarities.
- **Summary:** The negative maximum is about 86 µA; the comparison holds.

### E-04: IC R values are conservative

**Claim (verbatim).** "The values of IC R in Fig. 4(c) are therefore, if anything, conservative." (III-C)

**Internal evidence.** The argument needs the shielded run to sit about 0.2 mT from the true field zero (the offset at which Fig. 5 falls to 64 µA), inside a mu-metal shield. At 20 K, the unshielded IC of Fig. 6 (140 µA) is close to the shielded 135 µA, which is not what a 40% off-peak error would give if Fig. 6 were at the pattern maximum (its applied field is not stated).

**Alternatives.** Junction change between runs (ageing, thermal cycling, trapped flux), criterion or sweep differences.

**Standard practice.** P-15, P-21.

**Strongest reading.** IC differed between runs; the cause is unknown, so the direction of any bias in Fig. 4c is not known.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: III-C, Figs. 4b, 5, 6
- **Would settle it:** Shielded and compensated-field IC at the same temperature in one cooldown.
- **Summary:** The field-offset explanation is untested and the run-to-run difference remains open.

### E-05: Excess current bound from modulation

**Claim (verbatim).** "Compared with the full peak-to-peak modulation of 180 µA between the positive and negative bias maxima, the excess current is therefore no larger than about 5 percent." (III-C)

**Internal evidence.** The quoted floor of one polarity (10 µA) is divided by the sum of both maxima (180 µA); like with like, 10/90 = 11%. But 10 µA is not the lowest value in Fig. 5: at −1.66 mT the minima are 5.6 and 2.5 µA, and near +1.05 mT 7.4 and 3.2 µA. A field-independent supercurrent cannot exceed these, giving about 3–6% per polarity. The number therefore survives for a different reason than the one given.

**Alternatives.** A quasiparticle or Andreev excess current appears at finite voltage, so IC(B) read at 5 µV does not bound the high-bias Iexc (carried under C-05).

**Standard practice.** P-13.

**Strongest reading.** A field-independent supercurrent at 35 K is at most about 5% of the maximum.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: III-C, Fig. 5
- **Would settle it:** Form the ratio per polarity from the lowest minima and state that it bounds only a zero-voltage floor.
- **Summary:** The ratio is wrongly formed (10/90 is 11%), but Fig. 5's lowest minima still limit a field-independent supercurrent to about 5%.

### E-06: Shapiro steps

**Check.** The Fig. 6 inset shows steps at multiples of about 42 µV; hf/2e = 20.5 GHz × 2.068 µV/GHz = 42.39 µV.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Step spacing matches hf/2e.

### E-07: Only integer steps

**Claim (verbatim).** "Steps appear only at integer multiples of this voltage, consistent with a sinusoidal current phase relation." (III-D)

**Internal evidence.** The inset shows integer steps at one power and 20 K, with f/fC about 0.07 (fC = 483.6 GHz/mV × 0.645 mV ≈ 312 GHz).

**Literature.** [C-005] reports integer-only steps versus power on related junctions.

**Alternatives.** At small f/fC, and at a single power, weak second-harmonic effects may be hard to see.

**Standard practice.** P-22.

**Strongest reading.** No fractional steps are visible in this trace, which does not conflict with a sinusoidal relation.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6
- **Would settle it:** Step widths against power, including half-integer positions, at higher f/fC.
- **Summary:** One low-frequency trace constrains the current-phase relation only weakly.

### E-08: Zero-voltage current fully suppressed

**Claim (verbatim).** "the zero voltage critical current is fully suppressed" (III-D)

**Internal evidence.** The Fig. 6 inset has a vertical zero-voltage segment of about 10 µA (about 7% of 140 µA). III-D itself says later that the step "is near a null".

**Standard practice.** P-14.

**Strongest reading.** Suppressed to about 7% of its unirradiated value.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 6 inset
- **Would settle it:** Replace "fully" with the residual value.
- **Summary:** A zero-voltage step remains in the inset.

### E-09: Fig. 6 is this junction at 20 K

**Claim (verbatim).** "Current-voltage characteristics of the 500 ions/nm Josephson junction at 20 K with (red) and without (black) 20.5 GHz microwave irradiation" (Fig. 6 caption)

**Internal evidence.** Fig. 6 (no microwaves) has I = 146 µA at 0.5 mV and 172 µA at 0.9 mV; the 20 K curve of Fig. 4a has about 176 and 236 µA. IC agrees (140 vs 135 µA). V/I at 0.9 mV is 5.2 against 3.8 Ω. The differences exceed reading error (±3 µA) many times; a mT-scale field does not change a resistive branch by 27%. The Shapiro spacing supports the voltage axis of Fig. 6. The text does not mention the difference.

**Alternatives.** A different junction, a change in the junction between runs, or an axis or wiring difference in one figure. The paper does not let these be told apart.

**Standard practice.** P-15.

**Strongest reading.** Fig. 6 shows a junction with IC near 140 µA and Shapiro steps; its finite-bias curve does not match Fig. 4a.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 4a, 6
- **Would settle it:** Raw IV files of both runs with device and date; R from Fig. 6 conditions.
- **Summary:** Two 20 K IV curves of the same junction differ by up to 27% in current.

## Group E summary

- Verdicts: 3 Supported, 4 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-05, E-09
- Registry changes made in this phase: none
