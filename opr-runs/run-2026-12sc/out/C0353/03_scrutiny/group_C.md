# Phase 3: Group C, Self-sustain boundary

### C-01: The tangency formula follows from the power law and the node

**Claim (verbatim).** "The intersection of the PCS characteristic with the external-circuit load line defines the boundary of self-sustained resistive operation." (Abstract; §5.4, p.18; Fig. 9a)

**Internal evidence.** Minimising V + R_path V^(1-n)/k over V gives V* = (R_path (n-1)/k)^(1/n) and V_p,crit = n V*/(n-1), as printed. For k = 0.640, n = 1.44 this gives 0.0189 and 0.0619 V.

**Literature.** Stable and unstable operating points of self-heated conductors are textbook thermal bistability [C-001].

**Alternatives.** A thermal limit of the zone itself could act first; the paper states it is not separately identified.

**Standard practice.** Static load-line analysis is standard.

**Strongest reading.** Within the quasi-steady power-law model the boundary is the load-line tangency.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: §5.4; C-001
- **Summary:** The tangency formula follows from the power law and the node equation; it recomputes.

### C-02: Only one of three measured laws puts the threshold between 0

**Claim (verbatim).** "For Avanto, the predicted 0.062 V threshold lay between superconducting recovery at 0.06 V and resistive-state persistence at 0.07 V" (Abstract; §5.4, pp.18-19; §9)

**Internal evidence.** The arithmetic for 0.0619 V is right. The same formula gives 0.0718 V for the law from the session that showed the transition (stated in §5.4), 0.0731 V for the (0.655, 1.51) law and 0.0718 V for the unified relation of §5.5 (C = 0.1773, a = 3). Those three say no resistive state should exist at 0.07 V, where one was observed. They are not all independent: the 0.648 law and the unified relation come from the session that showed the transition. The 0.655 law comes from another session, so it is as much an inter-session estimate as the one the paper prefers. The law used, (0.640, 1.44), was fitted over 0.33-2.4 V, the range farthest from the tangency at V_node ≈ 0.02 V. The observed persisting point (V_node = 0.025 V, I_sw = 8.76 A) has V_p,eff = V_node + R_path I_sw = 0.067 V.

**Literature.** Not applicable.

**Alternatives.** The agreement of the one law may be chance within the spread among laws.

**Standard practice.** A predicted threshold needs an uncertainty (P-4). The spread of the laws, 0.062-0.073 V, is about ±8%.

**Defence.** §5.4 prints 0.0718 V, calls the gap to the 0.07 V setpoint (2.6%) the accuracy of the power law, and prefers 0.0619 V as cross-session evidence. The abstract and §9 quote only 0.0619 V, and the 0.655 law, also cross-session, gives 0.0731 V. The fit scatter of 5.8% moves a threshold by only about 4%.

**Strongest reading.** The load-line model places the boundary at 0.062-0.073 V, which agrees with the observed transition to within about 10%; it does not resolve the 0.06-0.07 V bracket.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: §5.3 table; §5.4; §5.5
- **Would settle it:** Repeat the descent in finer voltage steps near the boundary, several times, with the law and its uncertainty fixed beforehand.
- **Summary:** Only one of three measured laws puts the threshold between 0.06 and 0.07 V; the other two and the paper's own unified relation give 0.072-0.073 V.

### C-03: All 24 are classified

**Claim (verbatim).** "and retrospectively classified all 24 archived segments correctly." (Abstract; §5.4, p.19; Fig. 9b)

**Internal evidence.** Fig. 9b shows 22 retained and 2 returned segments. Read from a 400 dpi crop, the returns are at V_p,eff ≈ 0.044 and 0.038 V and the lowest retained segments at ≈ 0.095 and 0.34 V. Any threshold in that gap, including 0.072 and 0.073 V from the other laws, also gives 24/24. Always predicting 'retained' gives 22/24. Seven segments belong to the law's own session, as the paper says. The 0.06/0.07 V transition is not among the 24.

**Literature.** Not applicable.

**Alternatives.** The score reflects the spacing of the setpoint levels.

**Standard practice.** A boundary test needs outcomes on both sides close to it (P-23).

**Defence.** The sentence reports a classification, and Fig. 9b and §5.4 ('Retrospective validation') show it; §5.4 also marks the seven internal segments. §9 repeats no more than that the outcomes were separated. The claim holds as written. How sharply the threshold is tested is judged under C-02.

**Strongest reading.** All 24 outcomes fall on the predicted side. This agrees with any boundary between about 0.045 and 0.094 V, so it adds little to the precision of 0.062 V.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 9b
- **Summary:** All 24 are classified as stated; the same result would follow for any threshold from about 0.045 to 0.094 V, so it does not sharpen 0.062 V.

### C-04: R_path times 33 A is 0.158 V

**Check.** 4.802 mΩ × 33 A = 0.158 V. Without it a return at V_p,eff ≈ 0.04 V would appear near 0.2 V, above the boundary.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 9b; §5.4
- **Summary:** R_path times 33 A is 0.158 V, larger than the separation between the returned segments and the boundary.

### C-05: The conversion to 500 A is correct and the paper labels it a

**Check.** 4.802 mΩ × 500 A = 2.40 V. The paper states that it was not measured at operating current. The result is dominated by R_path I, so the uncertainty of 0.0619 V (C-02) barely matters here.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: §7.3, §8
- **Summary:** The conversion to 500 A is correct and the paper labels it as an untested scenario.

## Group C summary

- Verdicts: 4 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
