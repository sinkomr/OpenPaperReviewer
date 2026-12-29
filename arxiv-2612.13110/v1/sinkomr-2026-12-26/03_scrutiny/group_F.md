# 03 Scrutiny, group F: Conclusions, benchmarking and significance

### F-01: Same results on MOSFET and Hall bar at all T and VB

**Claim (verbatim).** "the Split C-V method produces the same results on a MOSFET as it does on a Hall bar, irrespective of temperature and back bias" (Sec. VI, p. 8)

**Internal evidence.** Figs. 3, 5c, 7c, 9c and 9d show agreement within die spread from 50 to 300 K. No Hall-bar split C-V appears at 20 K or below.

**Alternatives.** Dispersion or V_TH alignment could differ between layouts at lower T.

**Standard practice.** Data over the range claimed (P-5).

**Strongest reading.** Split C-V agrees between the two layouts from 50 to 300 K, VB = 0 to 4 V.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 5c, 6c, 7c, 9c, 9d
- **Would settle it:** Hall-bar split C-V at 20 and 4 K.
- **Summary:** Hall-bar split C-V is shown only from 50 K to 300 K.

### F-02: Room-temperature limitation at low density

**Claim (verbatim).** "the Split C-V method shows limitations at room temperature in the low-Ninv regime, with deviations between the two methods observed at as high as 5 × 1012 cm-2" (Sec. VI, p. 8)

**Internal evidence.** 300 K Hall is nearly flat (about 260) down to low N while split C-V falls; at 5e12 the difference is only a few percent. Which method is in error is not tested; a density-dependent Hall factor is not discussed [C-006].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 5a, 5b, 6c
- **Summary:** A low-density deviation at 300 K is clear; its upper bound of 5e12 is hard to read.

### F-03: Reproduces gate-stack information seen by Hall

**Claim (verbatim).** "variable-temperature Split C-V on the die-level not only correctly reproduces information about the gate stack that is observable via the Hall Effect" (Abstract, p. 1)

**Internal evidence.** Zero bias: peak mobility agrees within 10 % from 20 to 300 K. Forward bias: Hall exists only at 4 K (Fig. 9c, d), split C-V goes down to 10 K but not to 4 K, and the gains are not shown to match (D-01). One gate stack was measured, so sensitivity to stack differences is untested.

**Alternatives.** Two methods can share a temperature trend and still differ in how they rank process splits.

**Standard practice.** Same temperatures for both, and more than one stack (P-3).

**Strongest reading.** Split C-V gives the same temperature trend and approximately the same peak mobility as Hall at VB = 0.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 6, 7, 9
- **Would settle it:** Hall and split C-V at common temperatures under forward bias.
- **Summary:** Holds for trends and for zero-bias peak values from 20 to 200 K, not for back-bias gains.

### F-04: Split C-V a reliable stand-in at all temperatures

**Claim (verbatim).** "all three techniques show the same mobility behavior as a function of temperature for this gate stack, confirming that Split C-V on MOSFETs is a reliable approximation for the Hall Effect at all temperatures when considering µmax ." (Sec. V-2, p. 8, Fig. 9)

**Internal evidence.** Fig. 9a (VB = 0) supports 20 to 300 K to within 10 %. Figs. 9c, d have a single Hall temperature, 4 K, and no split C-V there, so no three-way comparison of temperature dependence exists under forward bias. The nearest split C-V, at 10 K, is about 1090 and 2000 at 2 and 4 V against Hall 1400 and 2400; the 2 K estimates (1440, 2120) come closer but rest on an extrapolation (E-03).

**Standard practice.** Matched temperatures (P-5).

**Strongest reading.** True at VB = 0 from 20 to 300 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 9
- **Would settle it:** Hall vs temperature at VB = 2 and 4 V.
- **Summary:** At 2 and 4 V Hall was measured only at 4 K, where split C-V was not.

### F-05: Agreement with other FD-SOI platforms

**Check.** Fig. 9b: 28 nm values [40] overlay this work; 22FDX is lower at 0 V. [40] was not read [C-010]; the 22FDX curve rests on [18], read as a preprint.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Summary:** The plotted values agree; one source was not opened.

### F-06: 22FDX offset due to oxide thickness

**Claim (verbatim).** "the slightly lower mobilities in 22FDXTM are a direct result of the slightly thinner gate-oxide stack (EOT of 1.35 nm vs. 1.55 nm)" (Sec. V-2, p. 8)

**Internal evidence.** No experiment varies EOT alone.

**Literature.** [C-002] (preprint) gives the thin 22FDX oxide as EOT 1.25 nm, not 1.35; its own EOT comparison is 1.25 against 3.4 nm.

**Alternatives.** Gate stack, strain, silicon thickness (6 against 6.5 nm) and BOX all differ.

**Standard practice.** A single-variable split (P-3).

**Strongest reading.** 22FDX shows somewhat lower mobility; a thinner oxide is one plausible cause.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 9b; C-002
- **Would settle it:** An EOT split within one process.
- **Summary:** Two foundry processes differ in more than EOT; no controlled split is shown.

### F-07: Power-law exponent from 0.7 to 1.1

**Claim (verbatim).** "We observe a temperature dependence coefficient (γ) that increases from 0.7 to 1.1 as a forward back bias is applied." (Sec. V-2, p. 8, Fig. 9)

**Internal evidence.** Two-point estimates from Fig. 9: 0 V ln(580/260)/ln 3 = 0.73; 2 V ln(600/300)/ln 3 = 0.63; 4 V ln(1150/330)/ln 3 = 1.14. The 2 V line (0.77) is steeper than this estimate. Caption says the lines are to guide the eye.

**Standard practice.** A fit with range and uncertainty (P-2).

**Strongest reading.** gamma is clearly larger at 4 V than at 0 V.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 9
- **Would settle it:** Fitted exponents with intervals.
- **Summary:** The trend is visible but the lines are guides to the eye with no fit or uncertainty.

### F-08: Both methods reliable above 100 K

**Check.** Fig. 6b at 100, 200, 300 K: differences 4 to 9 %. At 100 and 200 K split C-V sits above the Hall points, a small offset not discussed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The two agree within about 10 percent.

### F-09: Scalable process monitor

**Claim (verbatim).** "when this variable-temperature data is extrapolated to 2 K, it can also provide easy access to a scalable, wafer-level, process monitor, providing highly relevant information for cryoelectronic and qubit operation under both zero and forward back bias conditions." (Sec. V-2, p. 8)

**Internal evidence.** One process of record is measured. A monitor must detect differences between lots or splits, and an estimate anchored to die-level data from one process has not been shown to do so.

**Alternatives.** A wafer-level I-V spread combined with a fixed die-level N_inv curve would miss capacitance changes between wafers.

**Standard practice.** A split or second lot with known differences (P-3).

**Strongest reading.** A candidate procedure for estimating wafer-level mobility on this process.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 8
- **Would settle it:** Apply it to a gate-stack split and check it ranks the splits as Hall does.
- **Summary:** A route is shown on one gate stack; sensitivity to process changes is untested.

## Group F summary

- Verdicts: 3 Supported, 5 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
