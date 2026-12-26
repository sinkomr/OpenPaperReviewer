# Group B: DC transistor performance

### B-01: Submicron on-current and transconductance

**Claim (verbatim).** "transistors with on-currents up to 94 µA µm-1 at VDS = VGS = −5 V and peak transconductance exceeding 22 µS µm-1 at VDS = −5 V" (p. 2, p. 6 (units as printed: µS µm-1), Fig. 4D)

**Internal evidence.** Fig. 4D shows gm peaking at ≈22 µS/µm at VDS −5 V for one 'representative' 700 nm device. No I–V curve for it is shown. Integrating the VDS = −5 V gm curve from VGS = +3 to −5 V (trapezoid, 1 V steps: values ≈0.5, 2, 6, 17, 22, 18, 17, 10, 2.5 µS/µm) gives ≈94 µA/µm (±10 %), which agrees with the quoted current. The value is for one device, and width is not stated.

**Literature.** None needed.

**Alternatives.** Short devices with wide contacts or fringing current would inflate per-width values; the width used is not given.

**Standard practice.** I–V curves and the spread over devices are expected (P-8). (P-7, P-8)

**Strongest reading.** One 700 nm device reaches about 94 µA/µm and 22 µS/µm at −5 V.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4D
- **Summary:** The current follows from the plotted transconductance.

### B-02: gm comparable to flexible, above stretchable

**Check.** Fig. 4E places this work (22 µS/µm at 5 V) well above the plotted stretchable points (≤0.8) and within a factor of about two of the plotted flexible CNT and IGZO points at matched VDS. The comparison is to the cited set, not to the highest flexible values (see D-10). (P-6)

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4E
- **Summary:** True for the works plotted.

### B-03: 1 µm on-current, average and maximum

**Claim (verbatim).** "At a channel length of 1 µm, the transistors delivered average on-currents of 27.4 µA µm-1 with maxima up to 40.2 µA µm-1" (p. 4, Fig. 2G)

**Internal evidence.** The average agrees with Fig. 2G (≈27 µA/µm, n = 55). The 'representative' output curve of a 1 µm device in Fig. 2C reaches ≈45 µA/µm at VGS = VDS = −5 V, above the stated maximum of 40.2.

**Literature.** None needed.

**Alternatives.** Fig. 2C may come from a different batch or width normalization; neither is stated.

**Standard practice.** One data set should give the maximum. (P-6, P-8)

**Strongest reading.** The average of 27 µA/µm stands; the maximum is inconsistent with Fig. 2C.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2C
- **Would settle it:** Which devices enter the statistics and the width of the Fig. 2C device.
- **Summary:** Fig. 2C exceeds the stated maximum.

### B-04: 1 µm transconductance

**Claim (verbatim).** "average peak transconductance of 7.9 µS µm-1, with maxima of 12.5 µS µm-1 (Fig. 2G, H)" (p. 4)

**Internal evidence.** In Fig. 2H the 1 µm point at |VDS| = 5 V reads ≈5.8 ± 0.5 µS/µm, below the stated average of 7.9. The distribution behind the average and maximum is not plotted.

**Literature.** None needed.

**Alternatives.** Fig. 2H may show a single device; the caption does not say.

**Standard practice.** Plot and text should use the same statistic. (P-6)

**Strongest reading.** A gm of several µS/µm at 1 µm.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2H
- **Would settle it:** The per-device gm values at 1 µm.
- **Summary:** The plotted value is below the quoted average.

### B-05: 47× and 28× over the previous best

**Claim (verbatim).** "These values are 47 and 28 times higher than the previous best for intrinsically stretchable transistors (15)" (p. 4)

**Internal evidence.** The ratios imply prior values of 27.4/47 = 0.58 µA/µm and 7.9/28 = 0.28 µS/µm. The paper's own Fig. 2G plots a prior CNT point at ≈2 µA/µm (Lch 2 µm), giving 27.4/2 = 14. Fig. 2H plots prior CNT gm ≈0.8 µS/µm at 5 V, giving 7.9/0.8 ≈ 10.

**Literature.** The abstract of [15] reports 'a high drive current of around 2 μA μm−1 at a supply voltage of 5 V' [C-001], again giving about 14. The record has an Author Correction [C-005] not read here; it could have changed the figure, but Fig. 2G agrees with 2 µA/µm.

**Alternatives.** A comparison at different width definitions or bias could give 47; none is stated.

**Standard practice.** State the reference values and bias. (P-5, P-6)

**Strongest reading.** About 14 times the on-current and about 10 times the gm of [15] as plotted: a large improvement, several times smaller than stated.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2G, Fig. 2H; C-001
- **Would settle it:** The exact values taken from [15] and their bias conditions.
- **Summary:** The paper's figures and [15]'s abstract give about 14× and 10×.

### B-06: Subthreshold swing of 67 mV/dec

**Claim (verbatim).** "The transistors exhibit subthreshold swings (SS) as low as 67 mV dec-1, approaching the 60 mV dec-1 thermionic emission limit at 300 K" (p. 2, p. 4, Fig. 2F)

**Internal evidence.** Fig. 2F gives ≈67 mV/dec for I_D ≈3×10⁻¹³ to 3×10⁻¹² A/µm. Fig. 2B (same Lch, VDS −0.1 V) has gate current up to ≈7×10⁻¹³ A/µm and a current floor of ≈7×10⁻¹⁴, so the steepest decade lies at the level of the gate-current noise. SS is ≈100 mV/dec at 5×10⁻¹¹ and ≈200 at 4×10⁻¹⁰ A/µm. One curve is shown; no device count, sweep direction or spread.

**Literature.** The plotted prior points of [21] also approach 90 mV/dec only at the lowest currents.

**Alternatives.** Gate leakage or noise subtracting from drain current can steepen an apparent slope near the floor; hysteresis can too. Fig. 2B's dashed gate current is not shown to be subtracted or excluded.

**Standard practice.** Plot gate current with the transfer curve, record forward and backward sweeps and show device statistics [C-006]; an SS read well above the noise is the reviewer's judgement. (P-7, P-9)

**Strongest reading.** A swing below about 100 mV/dec over about two decades in at least one device; 67 mV/dec only in the lowest decade.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2B, Fig. 2F; C-006
- **Would settle it:** SS versus I_D for many devices, both sweep directions, with a lower noise floor or larger W.
- **Summary:** The minimum is read where drain and gate current are comparable.

### B-07: Field-effect mobility

**Check.** Fig. 2I shows ≈19–20 cm²/V·s for 2–10 µm and 13.4 ± 2 at 1 µm, with stated device numbers. The extraction formula and the capacitance used are not given, and the value inherits the unshown CET (A-02). As a measured average it stands as worded. (P-2, P-4)

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2I
- **Summary:** Plotted averages with standard errors and n match the text.

### B-08: Gate leakage below 100 fA/µm

**Claim (verbatim).** "The devices also exhibited negligible gate leakage (< 100 fA µm-1)" (p. 5; also p. 4 (< 10-13 A µm-1))

**Internal evidence.** Fig. 2B shows |I_G| repeatedly at (2–5)×10⁻¹³ A/µm and up to ≈7×10⁻¹³, above 10⁻¹³ over much of the sweep. Fig. 2K gives ≈2×10⁻⁹ A under strain testing, width not stated.

**Literature.** None needed.

**Alternatives.** The trace may be instrument noise, in which case the bound is on noise, not met by the plotted data either.

**Standard practice.** Quote the plotted level. (P-6, P-9)

**Strongest reading.** Gate leakage below about 1 pA/µm.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2B
- **Would settle it:** Gate current of a large-area capacitor with higher resolution.
- **Summary:** The paper's own trace exceeds the bound.

### B-09: Hysteresis of 4.9 mV

**Check.** No forward/backward sweeps are identified and no sweep rate is given. 'As low as' is a best case. (P-9)

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5
- **Would settle it:** Labelled dual sweeps with rate and device statistics.
- **Summary:** No data for hysteresis are shown.

### B-10: Delay and EDP over 100× better

**Claim (verbatim).** "both metrics improved by more than two orders-of-magnitude relative to the most recent report of high-performance stretchable CNT transistors (Fig. 2J)" (p. 5)

**Internal evidence.** Read from Fig. 2J at matched VDD: delay 2×10⁻⁸/4.5×10⁻¹⁰ ≈ 44 (3 V) and 3.5×10⁻⁸/6.5×10⁻¹⁰ ≈ 54 (2 V); EDP 10⁻²¹/8×10⁻²⁴ ≈ 125 and 8×10⁻²²/4.5×10⁻²⁴ ≈ 180. EDP improves by more than 100×; delay does not. Only mixing voltages (1 V prior against 3 V here) exceeds 100 in delay.

**Literature.** [15] read in abstract only [C-001].

**Alternatives.** Reading errors of ±20 % cannot turn 50 into 100.

**Standard practice.** These are intrinsic estimates (formula not given), not measured circuit delays. (P-6)

**Strongest reading.** EDP improved by over 100×; intrinsic delay by about 50×.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2J
- **Would settle it:** The tabulated delay and EDP values and their formulae.
- **Summary:** Fig. 2J shows about 50× in delay, not over 100×.

### B-11: Record DC performance among stretchable transistors

**Check.** Figs. 2F–J and 4E show on-current, gm, SS and intrinsic delay well beyond the plotted prior stretchable devices. Mobility is not a record: it reaches ≈20 while the abstract of [15] reports more than 20 cm²/V·s under 100 % strain [C-001]. My search found no stretchable transistor with higher current or gm, which is not proof of absence. (P-5)

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2F–J; C-001
- **Summary:** Holds for current, gm and delay, not mobility.

### B-12: EGaIn improves bias stability

**Claim (verbatim).** "EGaIn also serves as an effective encapsulation layer that markedly improves bias stability (Fig. 2D)." (p. 3, Fig. 2D)

**Internal evidence.** Fig. 2D (n = 5) shows ΔVt ≈0 for dual-gate against ≈1.6 V for bottom-gate devices at 10³ s. The stress voltages and ambient are not given.

**Literature.** [24] is cited for moisture sensitivity, not read.

**Alternatives.** The two arms differ in gating, field per gate and stacking as well as in the EGaIn cover; no bottom-gate device with a grounded or unconnected EGaIn or equivalent encapsulation is shown.

**Standard practice.** That control would isolate encapsulation. (P-3)

**Strongest reading.** Dual-gate devices with EGaIn are much more bias-stable than bottom-gate ones.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2D
- **Would settle it:** Bottom-gate device with a floating EGaIn cover under the same stress.
- **Summary:** The stability gain is shown; its cause is not isolated.

## Group B summary

- Verdicts: 4 Supported, 3 Partially Supported, 0 Unsupported, 4 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-01
- Registry changes made in this phase: none
