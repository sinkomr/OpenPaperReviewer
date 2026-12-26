# Phase 3: Group D, Photon and dark counting

### D-01: Normalized count curves

**Claim (verbatim).** "Fig. 5(a) shows nearly overlapping normalized photon-count curves before and after exposure, indicating preserved bias-dependent response." (Sec. III-C, p. 5)

**Internal evidence.** Curves in Fig. 5a differ by at most about 0.03 in Ib/Ic at 20, 50 and 70 % (recomputed from the plotted points). Both axes are normalized per sweep, so a change in Ic or in peak count rate is removed.

**Literature.** None.

**Alternatives.** A uniform current or efficiency change would be invisible.

**Standard practice.** Absolute currents and count rates would be shown (P-10, P-26).

**Strongest reading.** The shape of the normalized response is preserved to within about 0.03 in Ib/Ic, similar to the controls.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5a
- **Summary:** Normalized shapes agree to about the control scatter.

### D-02: DCR after exposure

**Claim (verbatim).** "Fig. 5(b) shows no systematic post-irradiation increase in DCR." (Sec. III-C, p. 5)

**Internal evidence.** In all four devices the after curve lies at lower current than the before curve: at 1e4 Hz by 0.31 and 0.65 µA (controls) and 0.36 and 0.56 µA (irradiated), i.e. about 2.6 to 4.4 times more dark counts at the same current. So there is a systematic increase, shared with the controls; the text says the changes are comparable to the controls'. In the third panel the bottom y label is wrong: the minor ticks give five decades, the labels 10^6, 10^4 and 10^2 are two decades apart, and the bottom label "10^0", one decade below 10^2, should read 10^1.

**Literature.** None.

**Alternatives.** Aging, thermal cycling or a setup change between cooldowns (all four shift).

**Standard practice.** Quantify the shift (P-21) and fix the axis.

**Strongest reading.** DCR rose at fixed current in all devices, with no extra rise in the irradiated ones.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5b
- **Would settle it:** Table of the current at fixed DCR before and after, with the axis label corrected.
- **Summary:** DCR did rise at fixed current in all devices; no excess in irradiated ones.

### D-03: DCR slopes

**Claim (verbatim).** "the slope of log10(DCR) versus bias current does not systematically increase" (Sec. III-C, p. 5)

**Internal evidence.** Refitting the plotted points over 1e3 to 1e5 Hz (third panel read with its 10^2 to 10^6 labels) reproduces seven of eight bars to 0.002 (C2 1.19 to 0.92, I1 1.34 to 1.15, I2 1.37 to 1.15, C1 after 1.30). Control 1 before does not: the points give 0.75 with the isolated point near 20.9 µA and 6300 Hz, and 1.57 without it, against 1.17 in Fig. 5c. The 1.17 is recovered if that point is kept and the window starts at 1e2 Hz, which is not the stated window.

**Literature.** None.

**Alternatives.** A different window for Control 1. Without the isolated point its slope falls by 0.27, as in Control 2, and still no irradiated slope rises.

**Standard practice.** Exclusions should be stated (P-22).

**Strongest reading.** No irradiated slope increased.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5b,c
- **Summary:** Both irradiated slopes fell; one control bar does not follow from the points under the stated fit window.

### D-04: Bias shifts are small

**Claim (verbatim).** "the bias-current shifts ∆(Ib/Ic) at 20%, 50%, and 70% of the maximum photon-count response remain small" (Sec. III-C, p. 5)

**Internal evidence.** Crossings from the plotted points of Fig. 5a (after minus before, 20/50/70 %): C1 +0.015/+0.007/+0.015; C2 -0.007/-0.024/-0.024; I1 -0.027/-0.023/-0.016; I2 -0.004/+0.001/+0.015. The bars of Fig. 5d, though they differ (D-08), are also small (at most 0.051 in size).

**Literature.** None.

**Alternatives.** Normalization by a per-sweep current removes any change in that current (D-01, D-07).

**Standard practice.** Give the extraction rule (P-9).

**Strongest reading.** As written: the shifts in normalized bias current are a few hundredths or less.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5a; Fig. 5d
- **Summary:** Shifts recomputed from Fig. 5a are at most 0.027 in size.

### D-08: Stated range of the bias shifts

**Claim (verbatim).** "ranging from approximately −0.055 to 0.025." (Sec. III-C, p. 5)

**Internal evidence.** The range is that of the Fig. 5d bars (-0.051 to +0.024), and those do not follow from Fig. 5a, whose points give -0.027 to +0.015 (values under D-04). Fig. 5d gives I1 +0.024/-0.011/+0.023 (20/50/70 %), opposite in sign at 20 and 70 %, and C2 50 % -0.051. Using the last crossing or 5- or 7-point smoothing keeps the I1 sign negative; the last crossing moves C2 70 % only to -0.043. In Fig. 5a the I1 after curve is visibly left of the before curve. The y label -0.04 in Fig. 5d sits at the -0.02 position of the linear scale set by the other labels.

**Literature.** None.

**Alternatives.** Fig. 5d may use different data, normalization currents or a different sign; none is stated.

**Standard practice.** State the extraction rule (P-9).

**Strongest reading.** The shifts span about -0.027 to +0.015 in the plotted curves.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5a; Fig. 5d
- **Would settle it:** Recompute Fig. 5d from the Fig. 5a data and correct the axis label and range.
- **Summary:** Fig. 5d and the quoted range disagree with Fig. 5a, in sign for one irradiated device.

### D-05: Irradiated within control range

**Claim (verbatim).** "Irradiated-device changes remain within the range observed for controls." (Fig. 5 caption, p. 5)

**Internal evidence.** Slopes: irradiated changes -0.19 and -0.23, controls +0.13 and -0.27, so within. Shifts from Fig. 5a: controls -0.024 to +0.015; irradiated -0.027 to +0.015, so one value (I1 at 20 %) is just outside, and outside the control range at that level (-0.007 to +0.015).

On the bars of Fig. 5d itself, I1 at 20 and 70 % (+0.024, +0.023) lies above both controls (at most +0.010); those bars are in doubt (D-08). If the isolated Control 1 point is left out, both control slopes fall by 0.27 and the irradiated ones fall slightly less, which is not a degradation.

**Literature.** None.

**Alternatives.** Two controls do not define a range well.

**Standard practice.** More devices (P-20).

**Strongest reading.** Irradiated changes are of the same size as control changes.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5a,c
- **Would settle it:** Corrected Fig. 5d and more devices.
- **Summary:** Same size as controls; one recomputed shift is marginally outside.

### D-06: No dark-count degradation

**Claim (verbatim).** "Measurements before and after irradiation show no systematic degradation of ... dark-count behavior" (Abstract; Sec. IV)

**Internal evidence.** Irradiated current shifts at fixed DCR (0.36, 0.56 µA) fall inside the control shifts (0.31, 0.65 µA), and slopes did not increase (D-03). Read as 'no degradation attributable to irradiation' the data support it, to a resolution of about 0.3 µA set by two controls. In I1 the after sweep also shows counts at low current (7 to 14 µA, mostly 10 to 60 Hz, up to about 600 Hz near 7 to 8 µA). Its before sweep has only two plotted points below 14 µA and none below 12 µA, so most of this cannot be compared (a log axis also drops zero counts). No other device shows it to this extent, the paper does not mention it, and it lies well below the currents where the photon response rises.

**Literature.** None.

**Alternatives.** A radiation effect smaller than the control scatter.

**Standard practice.** The resolution should be stated (P-21).

**Strongest reading.** No dark-count change at high bias beyond that of the controls; a low-bias background in one irradiated device is unexplained.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5b,c
- **Summary:** Irradiated high-bias dark-count shifts match the controls; a low-bias background in one irradiated device is unexplained.

### D-07: No photon-count degradation

**Claim (verbatim).** "Measurements before and after irradiation show no systematic degradation of ... photon-count response." (Abstract; Sec. III-C; Sec. IV)

**Internal evidence.** Only LCR-DCR divided by its own maximum is shown (Fig. 5a). The count rate, system detection efficiency and optical power are not given. A detector that lost half its efficiency uniformly would give the same curves. Fig. 5d also needs correction (D-04).

**Literature.** He-ion work shows irradiation can change count rate [C-004].

**Alternatives.** Loss or gain of absolute efficiency; an Ic change removed by normalization.

**Standard practice.** Count rate at fixed calibrated power before and after (P-26).

**Strongest reading.** The normalized bias dependence of the response is not degraded.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5a; Sec. II-A
- **Would settle it:** Absolute photon count rate versus bias at the same monitored optical power, before and after, for all four devices.
- **Summary:** Only normalized shape is shown; absolute efficiency is untested.

## Group D summary

- Verdicts: 4 Supported, 3 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-06, D-07
- Registry changes made in this phase: none (Phase 7 split D-04 into D-04 and D-08)
