# Phase 3: Group B, Zero-field effect

### B-01: 4.9 % efficiency at 6.7 GPa

**Claim (verbatim).** "The superconducting diode efficiency, defined as 𝜂𝜂 = (𝐼𝐼𝑐𝑐+ − |𝐼𝐼𝑐𝑐− |)/(𝐼𝐼𝑐𝑐+ + |𝐼𝐼𝑐𝑐− |) , reaches 4.9%" (II, p. 3)

**Internal evidence.** Fig. 1D: Ic+ ≈ 3.67, |Ic−| ≈ 3.33 mA; (3.67−3.33)/(3.67+3.33) = 4.86 %, which agrees. No scatter or repeat count is given.

**Literature.** None needed.

**Alternatives.** At one loading the step positions could include switching scatter, but the 0.34 mA split is several times the smallest splits seen in Fig. 2 (about 0.05 mA).

**Standard practice.** P-3: no uncertainty; the value is a single sweep pair. Optional for reading the step, needed for quoting 4.9 rather than about 5 %.

**Strongest reading.** The quoted value is what Fig. 1D shows.

Not treated as headline: neither title nor abstract depends on it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1D
- **Summary:** Recomputed from Fig. 1D.

### B-02: 100 cycles in 1 hour

**Claim (verbatim).** "Device 1 exhibited stable rectification over 100 cycles (1 hour), confirming the robustness of the SDE device under high pressure" (II, p. 3)

**Internal evidence.** Fig. 1E runs from 0 to 3600 s. Current edges are at about 0, 60, 121, 181, 241 s, a period near 120 s, matching the stated 0.008 Hz (125 s). 3600 s × 0.008 Hz = 29 cycles; 100 cycles would take 12 500 s (3.5 h).

**Literature.** None.

**Alternatives.** A faster drive in another run could give 100 cycles, but neither the figure nor the caption shows one.

**Standard practice.** P-10: recomputation fails.

**Strongest reading.** About 30 cycles over one hour, with the shown portions stable.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1E and caption, p. 3
- **Would settle it:** The full time trace, or the corrected cycle count.
- **Summary:** The stated frequency and duration allow about 30 cycles, not over 100.

### B-03: rectification at 11.0 GPa

**Claim (verbatim).** "Half-wave rectification measured at 1.8 K and 11.0 GPa under zero magnetic field." (Fig. 1E caption, p. 3)

**Internal evidence.** Fig. 1E: at ±3.13 mA the voltage is near zero for positive and about −3 mV for negative current, which requires |Ic−| < 3.13 mA < Ic+. No V-I curve at 11.0 GPa is shown. At the nearest pressure shown (10.5 GPa, Fig. 2C) Ic+ ≈ 2.82 and |Ic−| ≈ 2.76 mA, so both polarities would be resistive at 3.13 mA. No other plotted loading has |Ic−| below 3.13 mA apart from 10.5 GPa.

**Literature.** None.

**Alternatives.** A different thermal cycle may have changed Ic between 10.5 and 11.0 GPa, as it changed elsewhere (Fig. 2A). The paper does not say.

**Standard practice.** P-9: the drive condition cannot be tied to a shown V-I curve.

**Strongest reading.** The trace shows polarity-selective switching at 3.13 mA in some state of Device 1.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 1E, 2C
- **Would settle it:** The V-I curve taken in the same cooldown as Fig. 1E, with its pressure.
- **Summary:** The trace is shown but its pressure and current do not match any plotted V-I curve.

## Group B summary

- Verdicts: 1 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: see registry
- Registry changes made in this phase: none
