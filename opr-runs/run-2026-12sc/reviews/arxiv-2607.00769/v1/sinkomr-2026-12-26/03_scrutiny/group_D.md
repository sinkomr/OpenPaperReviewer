# Phase 3: Group D, Logic gate measurements

### D-01: Gate voltage switches the wire between two states

**Claim (verbatim).** "It is clear that with an applied gate voltage, the device can be switched between two states, which can be distinguished via voltage measurement" (Sec. 3B, p. 4)

**Internal evidence.** Gate sweeps and time traces show gate-controlled switching from zero to volt-level output; raw traces agree [C-005]. Return to the superconducting state needs a bias reset, which the preceding paragraph states.

**Literature.** Established effect [C-002].

**Alternatives.** Gate leakage heating is the likely mechanism; it does not affect this statement.

**Standard practice.** Adequate (P-4).

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2b, Fig. 3h; C-005
- **Summary:** Directly shown.

### D-02: AND truth table reproduced

**Claim (verbatim).** "therefore it is clear that the device is capable of reproducing the truth table of the AND gate." (Sec. 3C, p. 4, Fig. 3e)

**Internal evidence.** Output about 0.47 V only for both inputs high, two such events. Wires carrying more than the retrapping current (35-37 uA) stay normal, so the return to zero relies on the bias being switched off at input changes. Fig. 3 shows no bias trace. The AND file has no bias column, and its zero-output samples at input changes fall where the output is due to be zero or has not yet risen, so it does not show when the reset was applied [C-005].

**Literature.** Latching nanowire logic with a bias reset is established: the nTron gates of ref. [31] were operated that way [C-001].

**Alternatives.** The falling edges reflect the reset of the bias, not a response of the gate to its inputs. The paper states a reset is needed for hysteretic devices (p. 3-4; SI p. 4) but not when it was applied in Fig. 3.

**Standard practice.** Plot bias with inputs and output; give timing, repetitions and errors (P-11, P-13).

**Defence pass.** The paper states that a hysteretic device needs a bias reset (Sec. 3B, pp. 3-4; SI p. 4), so the table stands as a clocked operation. The missing waveform is a caveat: Minor.

**Strongest reading.** With the bias re-applied at each input combination, the output level follows the truth table for the few cycles shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3e, Sec. 3B, SI p. 4; C-005; C-001
- **Would settle it:** The same trace with the recorded bias waveform plotted, and an error count over many cycles.
- **Summary:** Truth table shown for a clocked, latching operation whose reset waveform is not reported.

### D-03: OR truth table reproduced

**Claim (verbatim).** "therefore device is capable of reproducing the truth table of the OR gate." (Sec. 3C, p. 4, Fig. 3f)

**Internal evidence.** Output about 0.86 V whenever either input is high. Wires carrying more than the retrapping current (35-37 uA) stay normal, so the return to zero relies on the bias being switched off at input changes. Fig. 3 shows no bias trace. The raw OR traces drop to zero for a sample or two between input states that both call for a high output, as a reset would give [C-005].

**Literature.** Latching nanowire logic with a bias reset is established: the nTron gates of ref. [31] were operated that way [C-001].

**Alternatives.** The falling edges reflect the reset of the bias, not a response of the gate to its inputs. The paper states a reset is needed for hysteretic devices (p. 3-4; SI p. 4) but not when it was applied in Fig. 3.

**Standard practice.** Plot bias with inputs and output; give timing, repetitions and errors (P-11, P-13).

**Defence pass.** The paper states that a hysteretic device needs a bias reset (Sec. 3B, pp. 3-4; SI p. 4), so the table stands as a clocked operation. The missing waveform is a caveat: Minor.

**Strongest reading.** With the bias re-applied at each input combination, the output level follows the truth table for the few cycles shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3f, Sec. 3B, SI p. 4; C-005; C-001
- **Would settle it:** The same trace with the recorded bias waveform plotted, and an error count over many cycles.
- **Summary:** Truth table shown for a clocked, latching operation whose reset waveform is not reported.

### D-04: NOT truth table reproduced

**Claim (verbatim).** "Therefore, the operation fulfills the truth table of a classical NOT gate." (Sec. 3C, p. 4, Fig. 3g)

**Internal evidence.** Output 0.16 V for input low and 0 for high. The recorded bias column of the NOT file drops to zero at every high-to-low input step [C-005]. Wires carrying more than the retrapping current (35-37 uA) stay normal, so the return to zero relies on the bias being switched off at input changes. Fig. 3 shows no bias trace.

**Literature.** Latching nanowire logic with a bias reset is established: the nTron gates of ref. [31] were operated that way [C-001].

**Alternatives.** The falling edges reflect the reset of the bias, not a response of the gate to its inputs. The paper states a reset is needed for hysteretic devices (p. 3-4; SI p. 4) but not when it was applied in Fig. 3.

**Standard practice.** Plot bias with inputs and output; give timing, repetitions and errors (P-11, P-13).

**Defence pass.** The paper states that a hysteretic device needs a bias reset (Sec. 3B, pp. 3-4; SI p. 4), so the table stands as a clocked operation. The missing waveform is a caveat: Minor.

**Strongest reading.** With the bias re-applied at each input combination, the output level follows the truth table for the few cycles shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3g, Sec. 3B, SI p. 4; C-005; C-001
- **Would settle it:** The same trace with the recorded bias waveform plotted, and an error count over many cycles.
- **Summary:** Truth table shown for a clocked, latching operation whose reset waveform is not reported.

### D-05: COPY truth table reproduced

**Claim (verbatim).** "thus, showing the COPY gate operation clearly." (Sec. 3C, p. 4, Fig. 3h)

**Internal evidence.** Output follows the input over about seven pulses. Wires carrying more than the retrapping current (35-37 uA) stay normal, so the return to zero relies on the bias being switched off at input changes. Fig. 3 shows no bias trace. The COPY file has no bias column, and the output changes only with its input, so it does not show when the reset was applied [C-005].

**Literature.** Latching nanowire logic with a bias reset is established: the nTron gates of ref. [31] were operated that way [C-001].

**Alternatives.** The falling edges reflect the reset of the bias, not a response of the gate to its inputs. The paper states a reset is needed for hysteretic devices (p. 3-4; SI p. 4) but not when it was applied in Fig. 3.

**Standard practice.** Plot bias with inputs and output; give timing, repetitions and errors (P-11, P-13).

**Defence pass.** The paper states that a hysteretic device needs a bias reset (Sec. 3B, pp. 3-4; SI p. 4), so the table stands as a clocked operation. The missing waveform is a caveat: Minor.

**Strongest reading.** With the bias re-applied at each input combination, the output level follows the truth table for the few cycles shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3h, Sec. 3B, SI p. 4; C-005; C-001
- **Would settle it:** The same trace with the recorded bias waveform plotted, and an error count over many cycles.
- **Summary:** Truth table shown for a clocked, latching operation whose reset waveform is not reported.

### D-06: Mechanism of the NOT gate

**Claim (verbatim).** "This reduces the current flowing through the branch containing the second nanowire below its critical current, allowing the second nanowire to switch to the superconducting state." (Sec. 3C, p. 4)

**Internal evidence.** NW2 must drop below its retrapping current (37 uA), not its critical current (252 uA). With both wires normal, I = 260·1/(1+9.55) = 25 uA, so NW2 can retrap. But NW1 must first switch: with output 0.159 V across 1 kOhm, NW1 carries about 260 − 159 = 101 uA, while its swept Isw is about 170 uA at 34.8 V (the pulse in the raw trace) and 150 uA at 35.0 V (Table 8) [C-005]. The quasi-static data do not predict the switching that is observed; it would need more than about 1.8 kOhm in the resistor arm (1.45 kOhm for 150 uA).

**Literature.** nTron NOT gates use the same shunt-resistor idea [C-001].

**Alternatives.** Gate-step transient (displacement current or leakage pulse) or heating from the adjacent hotspot; not examined.

**Standard practice.** State NW1 current against Isw at the pulse voltage (P-15).

**Defence pass.** The output is observed, and Isw comes from single sweeps that scatter, with isolated dips of up to about 100 uA (Sec. 3A), so a gate step could switch NW1 early. The paper offers the current-redirection account as the gate's operating principle (Sec. 1, p. 2; Sec. 3C) without branch currents, so it still needs evidence.

**Strongest reading.** The NOT output is observed; why NW1 switches at this current is not established.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c, SI Tables 2, 4, 8; C-005
- **Would settle it:** Measure both branch currents during the NOT sequence.
- **Summary:** Retrapping, not critical current, governs NW2; NW1's switching is unexplained by its measured Isw.

### D-07: COPY can reproduce analogue values

**Claim (verbatim).** "One can copy analogue values of the applied gate voltage, not just the logical value, as the normal state resistance and the large critical current of the devices allow for output voltages on the order of 1 V" (Sec. 3C, pp. 4-5)

**Internal evidence.** The circuit has two output states, zero and I·Rn (1.72 V). Table 9 and Fig. 3h use one input step, 1.69 V, chosen about equal to that level. In the raw trace the output is 0 or 1.716 V apart from two single samples (0.19 and 0.30 V), and the input has only two settled levels, so the data test one amplitude [C-005].

**Literature.** Binary switch behaviour is what gated hysteretic wires give [C-001].

**Alternatives.** Matching heights arise from choosing the input amplitude.

**Standard practice.** Output against input amplitude for several amplitudes.

**Defence pass.** Fig. 3 caption (p. 5) reads the claim as "By choosing an appropriate set point": one preset amplitude can be matched, which the trace shows. Copying arbitrary values is not shown. The abstract and Sec. 4 claim only truth tables, which stand without this sentence: Minor.

**Strongest reading.** One input step, chosen in advance, is reproduced at about the same voltage; the output level is set by bias current and Rn, not by the input amplitude.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3h, SI Table 9; C-005
- **Would settle it:** Output versus input amplitude at fixed bias.
- **Summary:** One preset amplitude is matched; the output is set by I·Rn, so arbitrary analogue values are not copied.

### D-08: COPY operating values

**Claim (verbatim).** "Table 9: Gate voltages, bias current, and output voltage for the COPY gate." (SI p. 6, Table 9)

**Internal evidence.** Table 9 gives Ib = 200 uA, output 1.72 V. NW1 normal at 200 uA gives at most 200·5.86 kOhm = 1.17 V. At the high level (33.53 V) Isw is about 235-240 uA (SFig. 3; raw data), so NW1 would stay superconducting. The raw V-I curve reaches 1.72 V near 295 uA [C-005].

**Literature.** Ohm's law and the authors' deposited sweeps [C-005]; no outside literature is needed.

**Alternatives.** A mistyped or wrongly converted bias current, a different series resistor, or wires whose resistance changed between the sweeps and the logic runs. The paper does not say which.

**Standard practice.** Record bias current with each logic trace (P-13).

**Defence pass.** Wires or calibration could differ between sweeps and logic runs, but the paper says neither. NW1 also switches below its swept Isw in the NOT data (D-06), so "would not switch" is the weaker argument; the limit of 1.17 V at 200 uA does not depend on it. A corrected bias would need evidence the paper lacks: Major stands.

**Strongest reading.** A COPY trace was recorded; the bias current in Table 9 cannot be the one that produced it.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: SI Table 9, SFig. 1b, SFig. 3; C-005
- **Would settle it:** The bias current actually applied, with a calibration of the source and series resistor, per logic run.
- **Summary:** At 200 uA the wire would not switch and could not give 1.72 V.

### D-09: Main-text OR operating values

**Claim (verbatim).** "Table 7: Gate voltages, bias current, and output voltage for the OR gate." (SI p. 5, Table 7)

**Internal evidence.** Table 7 gives Ib = 210 uA, output 0.86 V. NW2 normal at 210 uA gives 210·3.69 kOhm = 0.77 V at most (0.57 V in the raw sweep), 0.86 V corresponds to about 235-240 uA [C-005].

**Literature.** Ohm's law and the authors' deposited sweeps [C-005]; no outside literature is needed.

**Alternatives.** A mistyped or wrongly converted bias current, a different series resistor, or wires whose resistance changed between the sweeps and the logic runs. The paper does not say which.

**Standard practice.** Record bias current with each logic trace (P-13).

**Defence pass.** The trace is not in question, and the file name carries the same 210 uA setting (4.2 V), so a typing slip in the table does not explain the gap. The paper gives no calibration that would: Major stands.

**Strongest reading.** An OR trace was recorded; 210 uA is not consistent with its output level.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: SI Table 7, Table 2, SFig. 1c; C-005
- **Would settle it:** The bias current actually applied, with a calibration of the source and series resistor, per logic run.
- **Summary:** Reported output exceeds what NW2 can give at the tabulated bias.

### D-10: AND operating values

**Claim (verbatim).** "Table 5: Gate voltages, bias current, and output voltage for the AND gate." (SI p. 4, Table 5)

**Internal evidence.** Table 5 gives Ib = 175 uA, output 0.47 V. With both wires fully normal in parallel the output is at most 175·(5.86·3.69/9.55 = 2.26 kOhm) = 0.40 V. The raw V-I curves give 0.47 V for a total of about 270 uA [C-005].

**Literature.** Ohm's law and the authors' deposited sweeps [C-005]; no outside literature is needed.

**Alternatives.** A mistyped or wrongly converted bias current, a different series resistor, or wires whose resistance changed between the sweeps and the logic runs. The paper does not say which.

**Standard practice.** Record bias current with each logic trace (P-13).

**Defence pass.** The bound uses only Table 2 and Table 5, and the file name carries the same 175 uA setting (3.5 V). The paper gives no calibration or second set of wire values: Major stands.

**Strongest reading.** An AND trace was recorded; 175 uA is not consistent with its output level.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: SI Table 5, Table 2; C-005
- **Would settle it:** The bias current actually applied, with a calibration of the source and series resistor, per logic run.
- **Summary:** Output exceeds the upper bound I·R(parallel) by about 19%.

### D-11: Second OR realisation: values and explanation

**Claim (verbatim).** "In the case, when any of the inputs is large (the extra 5 V logical signal is applied) one of the wires will switch to the normal state and the truth table of the OR gate is reproduced in terms of the measured output voltage." (SI p. 5, SFig. 4)

**Internal evidence.** The wires are in parallel: one normal wire is shunted by the other (the paper's own AND argument), so both must switch in cascade. Table 6 gives 0.47 V, but SFig. 4 and its raw file show 0.71 V [C-005]; 232.5 uA allows at most 0.53 V.

**Literature.** Parallel nTrons for AND/OR differ only by bias [C-001].

**Alternatives.** Higher actual bias (as D-08 to D-10).

**Standard practice.** Give the cascade condition and the true values.

**Strongest reading.** SFig. 4 shows an OR truth table with both wires ending normal.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SI Table 6, SFig. 4, main text Sec. 3C (AND); C-005
- **Would settle it:** Correct Table 6 and state the switching sequence.
- **Summary:** Both wires must switch, and Table 6 disagrees with SFig. 4.

### D-12: NOT operating values

**Check.** Output 0.159 V agrees with the raw trace and with a load line: V = 1 kOhm·(260 uA − I), I about 100 uA on NW2's partly normal branch [C-005]. The raw trace pulses to 34.8 V where Table 8 gives 35.0 V. The switching question is in D-06.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: SI Table 8, Fig. 3g; C-005
- **Summary:** Bias, output and 1 kOhm shunt are mutually consistent.

### D-13: Only two devices used for logic

**Claim (verbatim).** "More than five devices of this type were systematically characterized during the initial measurement phase." (SI p. 1)

**Internal evidence.** No data from the other devices are shown or deposited; logic was on n = 2, and which device each figure comes from is not stated.

**Literature.** Reproducibility studies of GCS devices report statistics over many devices [C-002].

**Alternatives.** -

**Standard practice.** A table of Isw, Rn and onset voltage per device (P-11).

**Strongest reading.** Data for two wires of the logic device are shown.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SI p. 1
- **Would settle it:** Parameters of all characterised devices.
- **Summary:** Data for the other devices are not shown.

## Group D summary

- Verdicts: 2 Supported, 7 Partially Supported, 0 Unsupported, 3 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-02 to D-05
- Registry changes made in this phase: none
