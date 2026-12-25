# Group A

### A-01: Device description

**Check.** A description of the fabrication; Fig. 1(a) shows the stack. No fabrication methods are given (growth, transfer, ALD conditions, channel size), which limits reproduction but does not contradict the statement.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Descriptive statement, consistent with the schematic; process details are not given.

### A-02: Vth shifts up on cooling

**Check.** Fig. 1(b) and Fig. 2(b) show the constant-current Vth rising monotonically from 0.41 V (300 K) to 1.09 V (6 K). P-8: the linear-extrapolation value behaves differently (A-05).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Transfer curves and constant-current Vth show the shift.

### A-03: Size of the Vth shift

**Check.** Read from Fig. 2(b): 1.09 V at 6 K, 0.44 V at 270 K (0.65 V) and 0.41 V at 300 K (0.68 V), reading error about 0.01 V. Matches 600-700 mV for the constant-current definition.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Recomputed 0.65 V over 6-270 K.

### A-04: Trapping as the cause, with hBN comparison

**Claim (verbatim).** "Such large shifts are consistent with substantial trapping within the dielectric stack and at the MoS2 /HfO2 interface, as comparable devices employing hBN dielectrics exhibit markedly reduced thresholdvoltage instability"

**Internal evidence.** No data in this paper separate trapping from other temperature effects; there is no hysteresis, sweep-rate or hBN measurement. A constant-current (subthreshold) Vth moves with temperature in any FET because the subthreshold swing and band-tail occupation depend on T.

**Literature.** [26] reports a two-stage threshold shift under positive bias-temperature and hot-carrier stress on HfO2 that is absent on exfoliated hBN [C-004]. That is stress-induced instability at and above room temperature, not the shift of Vth on cooling.

**Alternatives.** Thermal statistics in subthreshold (steepening swing) and band-tail states produce a positive shift on cooling without any charge being captured over time; nothing in the paper separates the two.

**Standard practice.** A trapping attribution normally rests on hysteresis, sweep-rate or bias-stress data (P-6). None is shown.

**Strongest reading.** Charge in localized states at or near the interface is a plausible contributor; the cited hBN work shows better bias-stress stability, not a smaller cooldown shift.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-004; paper: p. 2
- **Would settle it:** Cooldown Vth of otherwise identical hBN- and HfO2-gated devices, or hysteresis versus sweep rate at several temperatures.
- **Summary:** Plausible, but the cited comparison concerns bias-stress instability, not the cooldown shift.

### A-05: Both Vth methods rise on cooling

**Claim (verbatim).** "both extraction methods yield the same qualitative conclusion: the threshold voltage increases substantially upon cooling"

**Internal evidence.** Figs. S1 and S2 give linear-extrapolation Vth of 1.31 V at 300 K, about 1.77 V near 85-115 K and 1.59 V at 6 K. It ends higher than at 300 K but falls by about 0.17 V between roughly 100 K and 6 K. The constant-current value rises by 0.68 V monotonically. The SM states the non-monotonic variation.

**Literature.** Not needed.

**Alternatives.** The non-monotonic part may come from the temperature dependence of the transconductance maximum and contacts, as S1 suggests.

**Standard practice.** Two definitions are compared (P-8).

**Strongest reading.** Both methods give a higher Vth at 6 K than at 300 K; only the constant-current value increases throughout cooling.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. S1, S2
- **Would settle it:** State the net rise and the fall below about 100 K for the extrapolated value.
- **Summary:** Net rise holds; the extrapolated Vth falls on cooling below about 100 K.

### A-06: Conclusions independent of Vth definition

**Claim (verbatim).** "The principal conclusions of the main text are therefore independent of the threshold-voltage definition employed."

**Internal evidence.** The paper's ordering Vth < VMIT < VHall, with VMIT = 1.4 V, is a principal conclusion (p. 3, p. 6). With the linear-extrapolation definition the SM gives Vth = 1.59 V at 6 K, 1.76 V at 95 K, 1.70 V at 180 K and 1.43 V at 270 K (Fig. S1), all above 1.4 V. Fig. S2 shows values below 1.4 V only near 285-300 K. The ordering is therefore reversed over almost the whole temperature range.

**Literature.** Not needed; the basis is the paper's own figures.

**Alternatives.** None: this is a direct comparison of numbers the paper gives.

**Standard practice.** Robustness to the threshold definition should be checked against every conclusion that uses Vth (P-8).

**Strongest reading.** The existence of a large temperature dependence of some threshold survives. The three-voltage hierarchy depends on the 1 nA constant-current definition.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. S1, S2, p. 6
- **Would settle it:** Restate the hierarchy as specific to the 1 nA criterion, or show it for a definition-independent quantity.
- **Summary:** With the SM's extrapolated Vth (1.43-1.77 V), Vth exceeds VMIT = 1.4 V, reversing the claimed ordering.

## Group A summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02, A-03
- Registry changes made in this phase: none
