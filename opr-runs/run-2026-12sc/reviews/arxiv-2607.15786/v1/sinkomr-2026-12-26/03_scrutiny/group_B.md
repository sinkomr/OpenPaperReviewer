# Group B: nonlocal Josephson response

### B-01: pronounced nonlocal response

**Claim (verbatim).** "we observe a pronounced nonlocal Josephson response" (Abstract)

**Internal evidence.** Fig. 2c: the left-junction Isw changes from 2.17 to 0.07 times its mean (ratio about 30) as only the right-junction flux changes. Fig. S4b shows the same kind of modulation with pulsed switching; Fig. S3b follows it over many gate values; Fig. 3d shows it in device T.

**Literature.** Nonlocal Josephson effects were reported in InAs-based devices [C-003, C-004, C-005] and predicted for Andreev molecules [C-006].

**Alternatives.** Direct flux pickup by the left junction: it is not in a loop. Circulating current in the right loop acting on the left junction through a shared ground impedance or mutual inductance would also be periodic; its strong gate dependence, and near-zero values at some gates (circle trace, contrast 0.06), argue against a purely circuit origin. No control device with a wide central electrode is shown (P-3); optional here.

**Standard practice.** Met: two devices, two methods.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 2c, 3d, S3, S4b; C-003; C-005
- **Summary:** Large gate-tunable modulation of the left junction by the right-junction flux is shown in two devices.

### B-02: contrast from near zero to near unity

**Check.** Using Eq. (1) on the plotted points of Fig. 2c gives 0.06, 0.60 and 0.94, so the range holds. Fig. S3b spans about 0.03 to 1, with one point at 1.16 (Vg ≈ 14.142 V, above the top of the axis) that Eq. (1) cannot produce for non-negative currents; how S3b was computed should be checked (see B-03).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 2c, S3b
- **Summary:** Eq. (1) applied to plotted data spans about 0.06 to 0.94.

### B-03: contrast values of Fig. 2c

**Claim (verbatim).** "The periodic modulation demonstrates a pronounced nonlocal Josephson response that is quantified with a modulation contrasts CI extracted for each curve." (Fig. 2c)

**Internal evidence.** The legend gives CI = 0.11, 0.75, 0.97. From the plotted points: circle max 1.066, min 0.952; square 1.607, 0.400; triangle 2.167, 0.069. Eq. (1): (1.066-0.952)/(1.066+0.952) = 0.056; (1.607-0.400)/(2.007) = 0.60; (2.167-0.069)/(2.236) = 0.94. The legend values equal (max-min)/max instead: 0.107, 0.751, 0.968. All three match to the printed precision.

**Literature.** Not applicable.

**Alternatives.** Contrast computed on raw data differing from plotted data would not reproduce (max-min)/max three times.

**Standard practice.** Values should follow the stated definition (P-7).

**Strongest reading.** The modulation is strong; the printed numbers are a different quantity from Eq. (1).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2c, Eq. (1)
- **Would settle it:** the analysis code for CI in Figs. 2c and S3b.
- **Summary:** The legend values are (max-min)/max; Eq. (1) gives 0.06, 0.60 and 0.94.

### B-04: nonlocal effect in device T

**Check.** Fig. 3d shows sinusoids of relative amplitude 0.54 and 0.25 with a common period, and Fig. 3c shows the contrast over a map, so a periodic nonlocal signal is recovered. The claim also says it has "the same flux periodicity as observed in device B". The plotted periods are about 130 µA (device T) and 160 µA (device B), so that part does not hold in flux-line current (see A-05). CG is not defined by a formula, and its reading as a Josephson quantity is limited as in A-07.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** A-05
- **Basis:** paper: Figs. 2c, 3c,d
- **Would settle it:** the current calibration of the flux line in each device's cooldown.
- **Summary:** A flux-periodic nonlocal signal appears in device T, but its period in flux-line current differs from device B's.

## Group B summary

- Verdicts: 2 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01
- Registry changes made in this phase: none
