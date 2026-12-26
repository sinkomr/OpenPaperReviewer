# Group C: Hysteresis

### C-01: Hysteresis values

**Check.** The Fig. 3b legend and point clouds agree with the text (N = 131, 93, 87). The figure plots |ΔVDirac| while p. 3 defines a signed difference. E1 points fall in two clusters (about 0.1–0.4 and 0.5–0.8 V), so its mean and SD summarise a distribution that is not single-peaked; the paper does not mention this. Sweep conditions are not stated (C-02).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Text, legend and points agree; measurement conditions are unstated.

### C-02: Seeding reduces hysteresis

**Claim (verbatim).** "Metal-seeded encapsulation yields … significantly decreased hysteresis compared to direct ALD." (Abstract; §3; §4)

**Internal evidence.** Means differ by a factor of about 2.5, and all E2 points lie between about 0.1 and 0.24 V, so among plotted devices the difference is clear. Only 93 (E2) and 87 (E3) of 135 devices appear, against 131 for E1, with no explanation. Sweep rate, sweep range, dwell, ambient and time since fabrication are not given. No statistical test accompanies 'significantly'.

**Literature.** Ref. 15 shows that graphene FET hysteresis depends on sweep range, sweep rate and surroundings [C-006].

**Alternatives.** (i) Devices with large hysteresis may be absent from the seeded sets; (ii) different ambient exposure or sweep conditions; (iii) chip-to-chip differences, suggested by E1's two clusters.

**Standard practice.** Fixed and stated sweep protocol, same ambient, all devices (P-22, P-18).

**Strongest reading.** For the devices plotted, seeded recipes show lower and tighter hysteresis than direct ALD.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b; p. 3; C-006
- **Would settle it:** Sweep rate, range, start point and ambient for each recipe, all measured devices, and replicate chips.
- **Summary:** Lower for retained devices; 31–36% of seeded devices are missing and sweep conditions unstated.

### C-03: E3 versus E2 spread

**Check.** Fig. 3b: E3 SD 0.09 V against E2 0.03 V, with a few E3 points from 0 to 0.63 V; both means are far below E1's.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Means differ by 0.03 V against 0.24–0.27 V relative to E1.

### C-04: Representative curves

**Claim (verbatim).** "Representative transfer curves for E1–E3 in Figure 3a) show relatively minimal hysteresis, with a reduced separation between the sweeps in E2 and E3 when compared to E1." (§3, p. 6)

**Internal evidence.** Backward peaks sit at about 0.67 (E1), 0.15 (E2) and 0.30 V (E3), ±0.05 V. E2 and E3 are reduced relative to E1. The E1 and E3 examples are both above their means (0.44 and 0.20 V), E1's being in the upper cluster.

**Literature.** None.

**Alternatives.** None needed.

**Standard practice.** Say how representative curves were chosen (P-18).

**Strongest reading.** The E2 and E3 examples show less separation than the E1 example.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3a and 3b
- **Would settle it:** State how the examples were chosen; pick devices near each median.
- **Summary:** Separation is reduced, but the E1 example (≈0.67 V) is not small and sits above its mean.

## Group C summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02
- Registry changes made in this phase: none
