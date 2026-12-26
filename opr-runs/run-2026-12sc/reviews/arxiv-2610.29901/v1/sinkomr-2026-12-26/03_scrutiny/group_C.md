# Phase 3: Group C, Bandwidth and noise measurements

### C-01: 200 MHz bandwidth above 17 dB

**Claim (verbatim).** "We find instantaneous bandwidths of 200 MHz with >17 dB of gain" (Abstract; Sec. I; Fig. 6c)

**Internal evidence.** Fig. 6c, rendered at 600 dpi: the curve labelled 200 MHz (green) first and last crosses 17 dB at about 4.94 and 5.13 GHz (about 190 MHz). Between them it runs from about 18 dB down to about 16.5 dB near 5.065 GHz, so it is not above 17 dB throughout. The dotted threshold line in the figure is drawn near 16.8 dB.

**Literature.** No outside source needed.

**Alternatives.** Gain is pump-on minus pump-off (p. 7–8). Fig. 4 shows pump-off (low-power) absorption of the order of 1-3 dB at resonance, also on the branches near 5 GHz. A dip in the reference overstates the gain by its depth, and less than 1 dB would break the 200 MHz span into pieces. No pump-off trace or bypass reference is shown (P-10, P-15).

**Defence.** Pump-off referencing is stated openly (Sec. III B) and is common. It is exact only if the pump-off response is flat, which Fig. 4 does not show for this device.

**Standard practice.** The operating point and calibration reference would be stated for the headline number (P-15).

**Strongest reading.** About 190–200 MHz at or above about 16.5 dB, referenced to pump-off, at one bias.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 6c, Fig. 4
- **Would settle it:** Show the pump-off trace against a through or detuned reference for this operating point.
- **Summary:** About 190 MHz, dipping to about 16.5 dB, and only against an unshown pump-off reference.

### C-11: Centre frequency of the 200 MHz band

**Claim (verbatim).** "centred at ∼5.4 GHz" (Abstract; Sec. I; Fig. 6c)

**Internal evidence.** In Fig. 6c the 200 MHz (green) curve is centred at 5.04 +/- 0.01 GHz. The curve near 5.38 GHz (blue, also shown in Fig. 6a) is labelled 180 MHz. The introduction repeats 200 MHz at about 5.4 GHz.

**Literature.** No outside source needed.

**Alternatives.** A different green-curve legend assignment is excluded by the colours and by the values in the legend.

**Standard practice.** P-3, P-5.

**Strongest reading.** 200 MHz is shown near 5.04 GHz and 180 MHz near 5.38 GHz.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 6c
- **Would settle it:** Correct the frequency in the abstract and introduction.
- **Summary:** The 200 MHz curve is centred near 5.04 GHz; the 5.4 GHz curve is 180 MHz.

### C-02: >100 MHz across >1.2 GHz of tuning

**Claim (verbatim).** "This broadening of amplifier bandwidth is stable with >100 MHz bandwidth at 17 dB gain across >1.2 GHz tunable bandwidth." (Abstract; Sec. III B, Fig. 6c)

**Internal evidence.** Fig. 6c gives five curves from the (1,1,1) device labelled 200, 180, 105, 110, 110 MHz, centred from about 5.04 to 6.31 GHz (1.27 GHz). The sixth curve is another device. There are gaps of roughly 0.07–0.3 GHz between their 17 dB spans, and no data show that >100 MHz is obtainable in them. Flux bias, pump frequency and pump power are not given per curve.

**Literature.** No outside source needed.

**Alternatives.** The pump-off reference issue of C-01 applies; the 6.0 GHz curve dips to the 17 dB line.

**Standard practice.** A tuning sweep of bandwidth against flux would normally support 'across' (P-12, P-14).

**Strongest reading.** At five selected operating points between 5.0 and 6.3 GHz the pump-off-referenced gain exceeds about 17 dB over 105–200 MHz.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 6c
- **Would settle it:** Bandwidth at fixed target gain versus flux over the whole range, with pump settings and an independent gain reference.
- **Summary:** Shown at five separated bias points, with an unverified gain reference.

### C-03: 1.5 GHz tuning range

**Claim (verbatim).** "we could flux-tune an instantaneous bandwidth greater than 100 MHz at 17 dB gain across a broad frequency range of 1.5 GHz, (4.9-6.4) GHz" (Sec. III B, p. 8)

**Internal evidence.** Outer 17 dB edges read from Fig. 6c are about 4.94 and 6.36 GHz (1.42 GHz); centre to centre is 1.27 GHz. The paper also gives >1 GHz (Sec. I) and >1.2 GHz (abstract).

**Literature.** No outside source needed.

**Alternatives.** Rounding.

**Standard practice.** P-3.

**Strongest reading.** About 1.3 GHz between the outer operating points.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 6c
- **Would settle it:** Use one value with its definition.
- **Summary:** Span is 1.27 GHz between centres and about 1.42 GHz edge to edge.

### C-04: Single-SNAIL baseline

**Claim (verbatim).** "For JPAs based on single (M = 1) SNAILs we measured a G(ω) that has a Lorentzian shaped profile, characterized by an instantaneous bandwidth of below 33 MHz at 17 dB gain" (Sec. III B, p. 8)

**Internal evidence.** No figure, table, frequency, coupling capacitance or linewidth is given for the single-SNAIL devices. Without κ, the baseline cannot be compared: resonant-amplifier bandwidth at fixed gain scales with κ.

**Literature.** Ref. [30] lists devices with κ/2π from 30 to 440 MHz [C-002], so bandwidth without matching varies by an order of magnitude with coupling alone.

**Alternatives.** A weaker coupling in the single-SNAIL device would give a narrow band for reasons unrelated to the array.

**Standard practice.** Show the control trace and κ of both devices (P-7, P-16).

**Strongest reading.** The authors report a narrower Lorentzian in single-SNAIL devices.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. III B (no figure or table)
- **Would settle it:** Gain curves and measured κ for the single-SNAIL devices at matched frequency.
- **Summary:** The baseline for the 3–6× improvement is not shown.

### C-05: Baseline consistent with Ref. [30]

**Claim (verbatim).** "consistent with previously published reports by other groups on JPAs based on a single SNAIL [30]" (Sec. III B, p. 8)

**Internal evidence.** Ref. [30]'s Table I includes one M = 1 device (A). The 30–40 MHz 'dynamic bandwidth' quoted there (at 20 dB) is for the later devices with larger κ; devices C, D and E all have M = 20.

**Literature.** [C-002]: κ/2π of device A is 35–55 MHz, which would give a band well under 33 MHz at 17 dB, so the inequality is compatible.

**Alternatives.** None.

**Standard practice.** Name the device compared.

**Strongest reading.** A sub-33 MHz band is compatible with the single-SNAIL device of Ref. [30]; that paper is not a direct report of it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-002
- **Would settle it:** Cite the specific device and value.
- **Summary:** Ref. [30]'s quoted 30–40 MHz band is for multi-SNAIL devices.

### C-06: Factor 3–6 improvement

**Claim (verbatim).** "This is an increase by a factor between 3-6, up to 200 MHz at 17 dB gain which is also reflected in the G-NVR measurements." (Sec. III B, p. 8)

**Internal evidence.** 105/33 = 3.2 and 200/33 = 6.1. NVR is plotted only in Fig. 6a, for the 180 MHz operating point, so the 200 MHz point is not seen in NVR.

**Literature.** No outside source needed.

**Alternatives.** See C-01 and C-04.

**Standard practice.** P-19.

**Strongest reading.** The measured widths are 3–6 times the quoted single-SNAIL bound.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** C-04
- **Basis:** paper: Fig. 6a,c
- **Would settle it:** Show the baseline and the NVR of the 200 MHz point.
- **Summary:** Arithmetic holds against the unshown baseline; NVR is shown for the 180 MHz point only.

### C-07: NVR comparable to Ref. [4]

**Check.** Fig. 6a NVR is about 10–11 dB; Fig. A9 of Ref. [4] shows about 8 dB at 20 dB gain [C-003]. NVR also depends on the measurement chain, so this is not an added-noise measurement, and the paper does not claim one.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6a; C-003
- **Summary:** About 10–11 dB here against about 8 dB at 20 dB gain in Ref. [4].

### C-08: NVR rules out over-driving at all points

**Check.** Only the NVR of one operating point is plotted (Fig. 6a); no criterion for 'over-driven' and no compression data are given.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III B
- **Would settle it:** NVR curves for each operating point of Fig. 6c.
- **Summary:** The NVR curves for Fig. 6c are not shown.

### C-09: Fractional bandwidth against state of the art

**Check.** 200 MHz/5.04 GHz = 4.0% (3.7% if 5.4 GHz were right). Ref. [36]: 640 MHz at 5.9 GHz [C-001]; Ref. [28]: 600 MHz at an average gain of 15 dB [C-005]; Ref. [16]: up to 700 MHz [C-006].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 6c; C-001; C-005; C-006
- **Summary:** 200/5040 = 4.0%; cited devices reach about 10%.

### C-10: Pump power at the device

**Check.** The following arithmetic (−88 + 11.5 + 68 = −8.5 dB) is correct, but the −88 dBm input is not derived, and it uses the model whose parameters are not stated.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III B
- **Would settle it:** Show the energy-scale calculation and its parameters.
- **Summary:** The calculation behind −88 dBm is not given.

## Group C summary

- Verdicts: 2 Supported, 5 Partially Supported, 3 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Registry changes made in this phase: none
