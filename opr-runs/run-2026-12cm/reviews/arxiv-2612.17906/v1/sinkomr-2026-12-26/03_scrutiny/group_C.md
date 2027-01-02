# Phase 3: Group C

### C-01: Severe degradation of the TiN-bottom device

**Claim (verbatim).** "devices with TiN electrodes experience severe degradation below –125 °C, including asymmetric coercive voltage shifts and collapsed polarization-voltage hysteresis profiles" (Abstract; Sec. 3.2; Fig. 2)

**Internal evidence.** Fig. 2b: the negative-side switching peak moves from about −1 V (−25 °C) to −2 V (−75 °C) and leaves the ±4 V window by −125 °C. Fig. 2a (−175 °C): the loop is open. Fig. 2c tracks the shift. The onset is between −50 and −75 °C, earlier than "below –125 °C"; −125 °C is where switching is lost within ±4 V. In Fig. 2a the positive branch changes P by about 14 µC/cm² and the negative by about 8.5; in a repeating pulse train these must balance, so reversal occurs outside the integrated intervals or the pulse histories differ; this is not discussed.

**Literature.** TiN/HZO/TiN capacitors made with in-situ PEALD showed sustained PUND polarization at 4 K [C-002], so the degradation belongs to this stack and process, not to TiN electrodes in general. A rise of coercive bias on cooling has been inferred for epitaxial HZO from field-dependent measurements [C-014].

**Alternatives.** A kinetic rise of coercive voltage at low temperature, which [C-014] infers for epitaxial HZO, would act on both polarities and on both stacks; the one-sided, one-stack change argues against it as the whole cause. Probe contact to the bottom electrode, leakage and history effects are not addressed.

**Standard practice.** One device per stack is shown; device count, repeat cool-downs, waveform timing and a return to room temperature are not reported (P-20, P-24, P-25). Fig. S1 was not available.

**Strongest reading.** The Pt/HZO/TiN capacitor fabricated and measured here loses negative-polarity switching within ±4 V on cooling.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a–c; C-002
- **Summary:** The shown device clearly degrades on cooling; scope is this stack, and onset is nearer −75 °C.

### C-02: Pt/HZO/Pt stable to −175 °C

**Claim (verbatim).** "Pt/HZO/Pt symmetric devices maintain stable switching down to –175 °C" (Abstract; Sec. 3.2)

**Internal evidence.** Fig. 2a shows a closed loop at −175 °C; Fig. 2c gives coercive fields on both sides at every temperature. 2Pr is about 15 µC/cm² at −175 °C (±4 V) against 19.4 at room temperature, and the negative coercive field moves from −1.75 to −0.95 MV/cm.

**Literature.** Loss of Pr on cooling is reported for HZO [C-002, C-003].

**Alternatives.** A selected good device; recovery or drift between temperatures. Not excluded.

**Standard practice.** One device, no endurance or retention at temperature (P-20, P-25).

**Strongest reading.** The device keeps two-sided switching down to −175 °C, with reduced Pr and a shifted negative coercive field; "stable" means it does not collapse.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a, c
- **Summary:** Two-sided switching persists to the lowest temperature measured.

### C-03: Negligible Vc change in Pt devices

**Claim (verbatim).** "The Pt BE capacitors exhibited negligible Vc change with decreasing temperature" (Sec. 3.2, p. 11; Fig. 2 caption)

**Internal evidence.** Fig. 2c: the positive branch varies between 2.8 and 3.35 MV/cm without trend; the negative branch goes from −1.75 (−25 °C) to −0.95 (−175 °C), a change of 0.8 MV/cm or about 45 %, much of it in the last step (the value at −150 °C is −1.35). The midpoint offset grows from 0.78 to 1.2 V. The text (p. 11) calls it a "minor" shift in one place and "negligible" in another.

**Literature.** Not needed.

**Alternatives.** Cycling-order imprint, which the authors propose (C-05); not shown.

**Standard practice.** Effect sizes with spread over devices (P-21).

**Strongest reading.** The Pt device's coercive voltages change much less than the TiN negative branch (≈3 MV/cm), but not negligibly.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2c
- **Would settle it:** Vc against temperature for several Pt devices, on cooling and warming.
- **Summary:** The Pt negative coercive field changes by 45 %.

### C-04: Reversed bias moves the shift to positive side

**Check.** The test that would tie the asymmetry to the electrodes is reported as "data not shown"; it cannot be judged. The Pt-bottom comparison gives separate, shown evidence of an electrode dependence.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 3.2, p. 10
- **Would settle it:** Show the reversed-bias I–V at several temperatures.
- **Summary:** The data are not shown.

### C-05: Pt shift from vacancy redistribution

**Check.** The supporting measurement (shift follows cycling order, not temperature direction) is "data not shown", and no measurement identifies oxygen vacancies.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 3.2, p. 11
- **Would settle it:** Cooling and warming sweeps with cycle counts.
- **Summary:** Neither the sequence test nor the vacancy attribution is shown.

### C-06: Pr falls on cooling in the literature

**Check.** Hur et al. report that Pr is "larger for higher temperatures" for pristine and woken-up states [C-002]; Xiong et al. report Pr falling with temperature in epitaxial films [C-003]; Jindal et al. report Pr rising with temperature [C-004]. One study recovers near-identical Pr at 14 K by raising the wake-up voltage [C-005], so the trend depends on drive. The paper's wording is "tends to".

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-002; C-003; C-004; C-005
- **Summary:** The cited trend is reported, with a known dependence on drive voltage.

### C-07: Vc saturated at the window

**Check.** The window argument is sound: at −125 °C and below no negative-side peak appears inside ±4 V (Fig. 2b). But Fig. 2c plots distinct values of about −3.65, −3.7 and −3.9 MV/cm there, not a saturation at −4, and does not mark them as limits. These are window-limited numbers, not coercive fields (P-9).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2b, c
- **Would settle it:** State how Vc was extracted and plot the low-temperature points as lower bounds on |Vc|.
- **Summary:** Plotted points without a peak are bounds, not measured coercive fields.

### C-08: Degradation is electrode dependent

**Check.** Two stacks processed alike except for the bottom electrode behave differently (Fig. 2), a direct control (P-6). It identifies the bottom-electrode side as relevant, without saying which property of it. One device per stack is shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a–c
- **Summary:** The bottom-electrode comparison supports an electrode-related origin.

## Group C summary

- Verdicts: 4 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: C-01, C-02
- Registry changes made in this phase: none
