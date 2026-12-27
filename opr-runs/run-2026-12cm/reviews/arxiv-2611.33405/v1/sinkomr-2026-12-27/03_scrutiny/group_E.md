# Group E: Endurance and retention

### E-01: Endurance of 10^7 cycles

**Claim (verbatim).** "an endurance of 10⁷ cycles and a projected ten-year retention" (Abstract p.2; Fig. 4a)

**Internal evidence.** One device, with the voltage re-adjusted from 12 to 13.4 to 10 V. The PUND 2Pr is ≈5.5 at cycle 1 and ≈14 at 10^7, not constant at 10. These exceed the ≈1.4 µC/cm2 the oxide can hold at 12 V (D-05), so the tracked quantity is largely conducted charge. With the generous 6 pF figure of D-05 (about 6 µC/cm2 at 12 V) the excess is clear only towards the end of the run (≈14 against ≈5 at 10 V).

**Literature.** [29] describes the adjusted-voltage protocol and reports leakage-inflated values near breakdown [C-005].

**Alternatives.** Stable leakage hysteresis.

**Standard practice.** Endurance of a verified switched polarization, fixed conditions, several devices.

**Strongest reading.** One capacitor survived 10^7 cycles of the adjusted pulses without breakdown and kept a first-to-second-pulse difference.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** D-05
- **Basis:** paper: Fig. 4a, Supp. Fig. 17
- **Would settle it:** Endurance on a capacitor whose switched charge is within electrostatic bounds.
- **Summary:** Cycled quantity is not shown to be polarization.

### E-02: Fatigue then leakage at 12 V

**Check.** Upper-bound and subtracted values rise together after ≈10^5 cycles (Fig. 4b), as expected for growing leakage. The preceding dip is called polarization fatigue, which D-05 leaves open, but this sentence concerns only the rise.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The parallel rise points to leakage.

### E-03: Stable partial switching at 8 V

**Claim (verbatim).** "In contrast, the lower voltage enables stable partial switching with minimal variation in 2Pr over 2.1 × 10⁷ cycles." (Results p.15; Fig. 4c)

**Internal evidence.** The 2Pr of 3–4 µC/cm2 is flat. At 8 V the reference capacitance allows at most 0.93 µC/cm2, so this too would be mostly conducted charge; with the generous 6 pF figure of D-05 (3.8 µC/cm2) the charge bound alone does not decide it, and the verdict rests also on the conduction seen in the same kind of device.

**Literature.** Leakage hysteresis [C-001].

**Alternatives.** Stable state-dependent leakage.

**Standard practice.** P-11.

**Strongest reading.** The pulse-to-pulse current difference is stable for 2.1×10^7 cycles at 8 V.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-05
- **Basis:** paper: Fig. 4c, Supp. Fig. 17
- **Would settle it:** As E-01.
- **Summary:** Flat pulse difference is not shown to be partial polarization switching.

### E-04: No loss and ten-year retention

**Claim (verbatim).** "No loss of polarization is observed within the measured range, which extends to 10⁴ s for the positive state and to 1.3 × 10⁵ s (36 h) for the negative state" (Results p.15; Fig. 4d,e; abstract)

**Internal evidence.** Plotted 2Pr is 7–8 and −19 to −25 µC/cm2 at 14 V, where the oxide holds ≤1.6 (6.7 with the 6 pF figure of D-05, which the negative branch still exceeds 3–4 times). The negative value grows ~30% with delay. The two post-delay pulses in Fig. 4e are of the same polarity as the set pulses and are nearly identical, and how Fig. 4d is computed from them is not explained. The ten-year figure extrapolates 3.4 decades, temperature-unaccelerated, without a fit.

**Literature.** None.

**Alternatives.** Time-independent leakage gives time-independent values with no stored state.

**Standard practice.** Opposite-state and same-state reads, a stated formula and fit, several devices.

**Strongest reading.** The computed charge difference does not decrease up to 36 h on one device.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** D-05
- **Basis:** paper: Fig. 4d,e; p.15
- **Would settle it:** Retention of a switched charge within electrostatic bounds, read with opposite-state pulses, with the formula stated.
- **Summary:** Retained quantity is not shown to be stored polarization; projection has no fit.

## Group E summary

- Verdicts: 1 Supported, 0 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-04
- Registry changes made in this phase: none
