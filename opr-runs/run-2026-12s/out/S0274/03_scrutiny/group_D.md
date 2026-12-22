# Group D: XMCD and moments

### D-01: not fully polarized at 6 T

**Check.** Ref. [7], Fig. 12 (H ∥ [111], 0.67 K) shows about 1.0 µB at 6 T against about 1.85 µB at 25 T [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-001
- **Summary:** The source's curve shows partial polarization at 6 T.

### D-02: cluster ground-state moment

**Check.** 2 × 0.82 + 0.63 = 2.27 µB, consistent with 2.26 given rounding. The reviewer's ionic model gives ⟨S⟩ = 0.83, ⟨L⟩ = 0.64, 2.29 µB. This is the moment of the fully polarized ground doublet, not the moment at 6 T and 30 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. 4
- **Summary:** Arithmetic holds and an independent model agrees.

### D-03: 1.65 µB "measured at 25 T"

**Claim (verbatim).** "the magnetic moment of approximately 1.65 µB /Co2+ measured at 25 T in bulk magnetization measurements [7]." (Sec. 4)

**Internal evidence.** Imported.

**Literature.** In ref. [7] [C-001], 1.650 µB is the intercept b of a fit M = aH + b above 16 T, which that work calls the saturated moment; the Van Vleck term aH is separate. The measured magnetization at 25 T in its Fig. 12 is about 1.85 ± 0.05 µB. (The slope printed there, 0.081 µB/T, does not match the plotted line, whose slope is about 0.008 µB/T.)

**Alternatives.** None.

**Standard practice.** Quote the quantity as the source defines it (P-8).

**Strongest reading.** The Van Vleck-corrected saturated moment is 1.65 µB, below the calculated 2.26 µB.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001
- **Would settle it:** already settled by the source figure.
- **Summary:** 1.65 µB is the extrapolated saturated moment, not the value measured at 25 T.

### D-04: deficit attributed to collective effects

**Claim (verbatim).** "the reduced bulk magnetization is consistent with collective effects beyond a single-ion description." (Sec. 4)

**Internal evidence.** No calculation or argument is given. The text also says higher fields would be valuable to clarify the approach to saturation.

**Literature.** Ref. [7] [C-001] shows M(H) linear above about 16 T and calls 1.65 µB the saturated moment. Once saturated, exchange between moments is overcome and the Van Vleck-corrected value compares directly with the single-ion 2.26 µB: a ratio of 0.73. An estimate with its J1 ≈ 9 K (saturation scale of order 10 T for six neighbours at one-third occupancy) is consistent with saturation below 25 T.

**Alternatives.** An overestimate of the single-ion moment by the cluster model; local distortions that reduce the moment along [111]; uncertainty in the Co content used to normalize (A-05) or in sample mass; a fraction of spins still antiferromagnetically locked (singlets with J well above 9 K). The paper tests none. Ref. [7] also reports an effective g of 3.98(5) from low-field fits, which corresponds to about 2.0 µB for spin 1/2.

**Standard practice.** P-4: a 27 % deficit needs a test of single-ion explanations.

**Strongest reading.** The bulk saturated moment is lower than the cluster value and the reason is open.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Sec. 4; C-001
- **Would settle it:** single-crystal magnetization with measured composition, compared with a single-ion calculation along [111] including distortions.
- **Summary:** Source data indicate saturation, so collective effects are not shown to explain the deficit.

### D-05: XMCD validates the cubic model

**Claim (verbatim).** "The good agreement between the calculated and measured XMCD line shapes therefore shows that the cubic cluster model captures the local electronic and magnetic structure of the Co2+ ions" (Sec. 4)

**Internal evidence.** At 30 K the measured and calculated L3 dichroism are both negative with similar shape by eye (Fig. 5b). The amplitude is set by the adjusted exchange field (stated), so it is not a test. At 150 K the measured difference is barely above noise (a weak negative L3 signal). L2 dichroism is flat in both data and calculation. No sum-rule analysis, no comparison with distorted models.

**Literature.** Related work accounts for degree of polarization and geometry when comparing XMCD amplitude [C-005].

**Alternatives.** Distorted models with a refitted exchange field could match as well; not tested.

**Standard practice.** P-3, P-13.

**Strongest reading.** The 30 K L3 line shape is compatible with the cubic model.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 4, Fig. 5
- **Would settle it:** XMCD sum rules for m_L/m_S and a comparison with distorted models.
- **Summary:** XMCD is compatible with the cubic model but does not discriminate it.

## Group D summary

- Verdicts: 2 Supported, 1 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02
- Registry changes made in this phase: none
