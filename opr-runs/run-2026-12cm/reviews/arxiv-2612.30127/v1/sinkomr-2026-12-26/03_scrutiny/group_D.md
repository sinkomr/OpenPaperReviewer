# Group D: Gating

### D-01: Gate enhancement of 2-3×

**Claim (verbatim).** "Electrostatic gating further enhances the TA response by a factor of 2–3 as the moiré filling factor increases from ν = 0 to 4." (Abstract)

**Internal evidence.** Fig. 5b: 1.0 to 2.0 for the 1.5° region at 298 K between ν = 0 and 4. The upper figure, 3×, comes from Fig. 5d, a 2.0° sample at 1.6 K plotted against field, not filling; there the maximum over minimum is 6.0/2.85 = 2.1, and maximum over zero field 6.0/5.1 = 1.18.

**Literature.** None needed.

**Alternatives.** Gate-induced Pauli blocking of the monolayer-like response, contact or leakage effects. The BLG and MLG traces are a control at 298 K (1.28× and 1.05×).

**Standard practice.** Number of devices, leakage and hysteresis are not reported (P-13, P-19).

**Strongest reading.** One 1.5° region's response rises about 2× from neutrality to ν ≈ 4.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 5b, 5d
- **Would settle it:** Show ν for the 2.0° data and correct the factor.
- **Summary:** A factor of 2 is shown for one 1.5° device; the factor of 3 does not follow from Fig. 5d.

### D-02: Gate response of TBG, BLG, MLG

**Check.** Fig. 5b reads 2.0, 1.28 and 1.05 at 22 V relative to neutrality. The legend calls 0.30 eV Γ2res, which conflicts with Γres elsewhere and should be corrected.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The plotted traces give the stated ratios.

### D-03: Threefold rise at 1.6 K

**Claim (verbatim).** "Fig. 5d shows that the hot-carrier TA response of the 2.0◦ TBG region at 1.6 K increases by ∼3× over the gate-accessible measured range." (p. 6, Fig. 5d)

**Internal evidence.** Fig. 5d, TBG: 2.85 ± 0.1 ×10⁻³ at -8.5 MV/cm and 6.0 ± 0.1 at the maximum, a ratio of 2.1. The arrow marked ~3X spans 2.7 to 6.0, a difference of 3.3 ×10⁻³ (ratio 2.2). The MLG arrow marked ~1.5X spans 0.3 to 1.75, a difference of 1.45 ×10⁻³ and a ratio of about 6. The labels match differences in units of 10⁻³, not ratios. The field axis reaches ±9 MV/cm (±80 V across 90 nm), while SI Fig. S3 quotes -43 to 46 V (about 5 MV/cm).

**Literature.** None needed.

**Alternatives.** Not applicable.

**Standard practice.** State how field was derived (P-3, P-19).

**Strongest reading.** The TBG signal changes about 2× over the range, and the MLG signal about 6×.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5d, SI Fig. S3
- **Would settle it:** Replot as ratios with raw voltages.
- **Summary:** The plotted values give 2.1× for TBG, not 3×, and the monolayer control changes by a larger factor.

### D-04: Fill factor 4 near 21-22 V

**Check.** For 90 nm SiO2 (ε = 3.9, assumed) C = 3.8×10⁻⁴ F/m²; at 21 V, n = CV/e = 5.0×10¹⁶ m⁻²; with A_M = 7.65×10⁻¹⁷ m² at 1.5°, ν = 3.85. Fig. 5b is flat at its maximum there.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The capacitor estimate reproduces ν ≈ 4.

### D-05: Kinetics independent of gate

**Check.** The three normalized traces of the Fig. 5b inset overlap on a log scale over 0-5 ps.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The inset shows overlapping decays.

### D-06: Decay times rise with field

**Claim (verbatim).** "As the applied field raises the Fermi energy, both extracted τΓ/op and τsc exponential decay times increase." (p. 6, Fig. 5e)

**Internal evidence.** Fig. 5e: τsc = 1.1, 1.7, 2.0 ps at -6, 0, 4.7 MV/cm; fast times <0.08, 0.09, 0.13 ps. No uncertainties; the fast times are below the resolution shown elsewhere. SI Fig. S3 MLG shows a larger trend (0.53-3.1 ps).

**Literature.** None needed.

**Alternatives.** A graphene-like Fermi-level effect, which the paper itself favours.

**Standard practice.** Uncertainties and response function (P-2, P-15).

**Strongest reading.** The slow time rises across the three fields.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5e
- **Would settle it:** Error bars and more field values.
- **Summary:** The slow-time trend is visible; the fast times are not resolved.

### D-07: Ten times larger on/off than bilayer

**Claim (verbatim).** "the maximum observed applied-gate on/off TA response ratio is ∼10× larger for resonantly probed 1.5° TBG than in neighboring Bernal-stacked bilayer graphene." (p. 8, conclusions)

**Internal evidence.** Fig. 5b: TBG 2.0 and BLG 1.28 relative to neutrality. On/off ratios differ by 2.0/1.28 = 1.6; the changes above unity differ by 1.0/0.28 = 3.6. Against MLG (0.05) the ratio of changes is about 20, but the claim names bilayer. Fig. 5d gives no bilayer data.

**Literature.** None needed.

**Alternatives.** Not applicable.

**Standard practice.** Define the ratio (P-10).

**Strongest reading.** The TBG change is about 3.6 times the BLG change.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5b
- **Would settle it:** Define the quantity and recompute.
- **Summary:** Fig. 5b gives 1.6× in on/off ratio, or 3.6× in the change, not 10×.

## Group D summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01
- Registry changes made in this phase: none
