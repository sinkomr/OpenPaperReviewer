# Group D: Spatial maps and correlations

### D-01: Defect-localized conductance below 6 meV

**Claim (verbatim).** "the tunneling conductance is predominantly localized near defects below 6 meV" (Abstract; p.7, Fig. 3b)

**Check.** At ±0.5 and ±3.5 mV the maps are black (< 0.06 µS) except around defect sites. No map between 3.5 and 6 mV is shown, the colour floor at 0.06 µS hides weaker background, and at ±6 mV much of the field is already above the floor, so the statement holds 'below' 6, not at it.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b
- **Summary:** Maps at ±0.5 and ±3.5 mV show conductance confined around defects.

### D-02: Extended conductance at higher energy

**Claim (verbatim).** "becomes spatially extended at higher energies" (Abstract; p.7)

**Check.** Panels at ±7, ±10, ±13 and ±17 mV show conductance across the field.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3b
- **Summary:** Maps from ±7 mV upward are spatially extended.

### D-03: Maps support a 6 meV minimum scale

**Claim (verbatim).** "This behavior supports the interpretation of the 6 meV thresholds as a possible minimum gap scale" (p.7)

**Check.** The claim is hedged ('possible'). The panels are at ±3.5, ±6, ±7 mV; the onset of extended conductance can lie anywhere from just above 3.5 mV. The two rows are not labelled by sign and the ±6 mV rows differ. Strongest reading: onset between about 3.5 and 7 mV.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b
- **Would settle it:** Spatially averaged defect-free conductance against bias, or maps at intermediate biases.
- **Summary:** The maps place the change between the 3.5 and 7 mV panels; they do not single out 6 meV.

### D-04: Pronounced anticorrelation

**Claim (verbatim).** "A pronounced negative correlation occurs between conductance below approximately 6 meV and within the 6–13 meV gap-edge region." (p.9, Fig. 3d)

**Internal evidence.** Colour values of Fig. 3d inverted through its colour bar (±0.05): block medians of C for 0.5–5.5 mV against 6.5–12.5 mV, four sign combinations, are -0.02 to -0.11; individual pairs such as (+5, -10 mV) reach about -0.3. No numerical C values or uncertainties are given.

**Strongest reading.** A weak to moderate anticorrelation at particular bias pairs.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c, Fig. 3d
- **Would settle it:** Quote C values with a pixel-count-based uncertainty.
- **Summary:** A negative correlation exists but is weak over most of the stated region.

### D-05: Redistribution by defect states

**Claim (verbatim).** "consistent with a redistribution of spectral weight associated with defect-induced in-gap states." (p.9)

**Alternatives.** Fig. 3a was taken at 25 mV, 5 nA; if the maps were acquired with the same stabilisation (not stated), the integral of dI/dV from 0 to +25 mV is fixed at 5 nA on every pixel. Extra conductance at low bias on a defect then forces a smaller tip approach and lower conductance elsewhere. Set-point effects of this kind are established [C-009]. Rough size (calculation): an extra ~0.2 µS over ~5 mV is ~1 nA, about 20 % of the set current, which may be enough for a negative C. The negative-bias side is scaled by the same tip height.

**The authors' best reply** is that the anticorrelation is a 6–13 mV effect, not an overall rescaling. Fig. 3d does not show that: inverted block medians of low bias against 13.5–18 mV are -0.03 to -0.11, like those against 6.5–12.5 mV. Only beyond 19 mV (-0.04 to +0.02) does it fade, which noise could also cause (not tested).

**Internal evidence.** No control: no open-loop or normalised maps (P-16). Fig. 1b and 2a do not test it.

**Strongest reading.** Defect pixels carry in-gap weight (seen directly, D-01); a compensating loss at higher bias is not shown to be a property of the sample.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a, Fig. 3d; C-009
- **Would settle it:** Recompute C after stabilising far outside the gap with a normalisation such as G/(I/V), or vary the set-point.
- **Summary:** Constant-current stabilisation could produce this anticorrelation, and it is not excluded.

### D-06: Positive correlations in the gap-edge region

**Claim (verbatim).** "conductance maps within the gap-edge region exhibit positive spatial correlations, suggesting that their spectral features share a similar spatial dependence." (p.9)

**Check.** C(-10, -8) ≈ +0.5 and C(-7.5, -11.5) ≈ +0.25, but C(+7.5, +11.5) ≈ -0.04 and 7.5 against -11.5 mV ≈ -0.06 (±0.05, inverted colour map). Adjacent biases are correlated partly by lock-in and thermal broadening. Strongest reading: positive correlation among nearby biases and among negative gap-edge biases.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c, Fig. 3d
- **Would settle it:** Report the block-averaged C within 6–13 mV for each polarity.
- **Summary:** Positive for nearby and negative-bias pairs, near zero for separated positive-bias pairs.

## Group D summary

- Verdicts: 2 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01
- Registry changes made in this phase: none
