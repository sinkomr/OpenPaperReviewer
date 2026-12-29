# Group B: Heating, drift and resolution

### B-01: Parabolic R(J) is Joule heating

**Check.** R rises quadratically and evenly in J (Fig. 2a), and the implied power per area is linear in the temperature rise (Fig. 2c inset).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Even, quadratic rise consistent with R(T).

### B-02: Thermal boundary conductance

**Check.** The inset slope is about 23 MW m−2 K−1, matching the quoted value. The inset's axis label gives P/S in MW/m²K, which should be MW/m². The comparison works [C-021, C-022] were not opened beyond their records.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Value recomputes from the inset; comparison sources unread.

### B-03: Uncorrected slope is bath drift

**Claim (verbatim).** "This analysis demonstrates that the previously observed enhancement originates predominantly from the slow drift of the bath temperature during the measurement" (Sec. II, Fig. 3b)

**Internal evidence.** Uncorrected ΔV falls to −0.185 mV at 7 MA/cm²; after subtraction the means lie between about −0.02 and +0.055 mV with no clear slope, mostly slightly positive. δT/T of 2×10−4 on 0.93 V, about 20 mK, matches.

**Literature.** No outside source needed.

**Alternatives.** Electronics drift or thermovoltage would not be removed by a diode-based subtraction with no free parameter.

**Standard practice.** Uncorrected and corrected data are both shown (P-3).

**Strongest reading.** The slope is removed by the bath correction on this device.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Subtracting the independently measured bath term removes the slope.

### B-04: Measurement resolution

**Claim (verbatim).** "After correcting for the drift of the bath temperature, this resolution is 0.04–0.3 mV, corresponding to a relative resolution of 10−4 of the applied voltage." (Abstract)

**Internal evidence.** Drift bands read about 0.036 and 0.057 mV (Fig. 4), 0.11 and 0.135 mV (Fig. 6) and 0.27 mV (Fig. 3b). 0.27 mV on 0.93 V is 3×10−4, so 10−4 is an order-of-magnitude statement (Table I gives 1–3×10−4). The band is a min–max range, not a standard uncertainty, and some bridge error bars in Fig. 4 reach 0.09 mV, above its band.

**Literature.** Not a literature matter.

**Alternatives.** Device-to-device and run-to-run variation of the drift is not reported.

**Standard practice.** A standard uncertainty per device would be better (P-5); this is optional for an order-of-magnitude statement.

**Strongest reading.** The same-polarity drift of these measurements is 0.04–0.3 mV, of order 10−4 of V.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Drift bands in Figs. 3, 4 and 6 span this range at order 1e-4.

## Group B summary

- Verdicts: 4 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
