# Group D: Htron memory

### D-01

**Check.** Fig. 9a covers −0.25 to +0.06 Φ0 (0-66 µA). The SJJ cell covers about ±0.17 Φ0 on the transmon. Programmability is shown; 'wide' relative to the other cells is not.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 9
- **Would settle it:** Show the full programmable range.
- **Summary:** The shown range is about 0.31 Φ0, comparable to the SJJ cell.

### D-02

**Check.** Both panels are linear. From Fig. 9b the period is 6.95 µA per step, implying L_load ≈ 0.30 nH (calculation; not compared with design in the paper). Fig. 9a's slope (about 4.7 mΦ0/µA) is about 10% below that of 9b (5.2), within a rough endpoint reading.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 9
- **Summary:** Detected flux is linear in the input current.

### D-03

**Check.** Two interleaved branches each show equal steps of 36 mΦ0, which is the signature of fluxoid quantization in a closed loop. That one step is one quantum rests on the design inductances, not an independent measurement of L_load.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 9b
- **Summary:** Fig. 9b shows a regular staircase with equal steps.

### D-04

**Claim (verbatim).** "The step pattern confirms the minimum memory step size and verifies the design values of htron flux memory." (p.11)

**Internal evidence.** Table 1: design 62.5 mΦ0, experiment 43.8, a 30% shortfall. Fig. 9b, measured from dip centroids over 12 step intervals, gives 36.0 ± 1 mΦ0, 42% below design and 18% below the table. A 30-42% miss does not verify a design value.

**Literature.** None needed.

**Alternatives.** Unmodelled kinetic inductance (Table 1 caption) raises L_load and lowers the step; that explains a miss but does not verify the design. The Fig. 9b axis could differ from Φdevice; the table is headed Φdevice and no conversion is given.

**Standard practice.** Design-versus-measured comparison with uncertainties (P-2, P-4).

**Strongest reading.** The staircase confirms quantized storage with a step substantially smaller than designed.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table 1; paper: Fig. 9b
- **Would settle it:** Give the extraction of the Table 1 value and a re-simulation including kinetic inductance.
- **Summary:** The measured step is 36 mΦ0 in Fig. 9b (43.8 in Table 1) against a 62.5 mΦ0 design.

### D-05

**Claim (verbatim).** "The htron is capable of storing hundreds of flux quanta because it is only limited by the current of the traces" (p.11)

**Internal evidence.** Fig. 9b reaches 100 µA at 6.95 µA per quantum, about 14 quanta from zero. 100 quanta need about 0.70 mA and 200 about 1.4 mA of persistent current. No trace Ic, material or width is given.

**Literature.** Htron memory loops are reported [C-003, abstract only]; that does not fix this trace's limit.

**Alternatives.** Constriction Ic, kinetic-inductance nonlinearity or heater retrapping could limit capacity well below the wire's nominal Ic.

**Standard practice.** Sweep to saturation (P-10).

**Strongest reading.** Capacity is not junction-limited by design; about 14 quanta are demonstrated.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 9
- **Would settle it:** Program increasing currents until the stored value saturates.
- **Summary:** The data reach about 14 quanta; no trace critical current or loop limit is given.

### D-06

**Claim (verbatim).** "The htron has the distinct advantage of being able to store more flux than the other two approaches." (Conclusion, p.12)

**Internal evidence.** Demonstrated counts: htron about 14 quanta; flux lock about 12-13 pulses; SJJ about 37 per polarity (0.17 Φ0 divided by 4.6 mΦ0, or about 45 with 3.8). Demonstrated flux ranges are all about 0.25-0.35 Φ0. Step sizes and load inductances differ, so counts and flux ranges rank differently.

**Literature.** None decides it.

**Alternatives.** Each sweep may have been stopped by choice, not by a limit.

**Standard practice.** Capacity of each cell measured to saturation (P-10).

**Strongest reading.** The htron is not limited by a junction Ic, so it can be designed for more; that was not measured here.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 6, 9; paper: Fig. 8c
- **Would settle it:** Saturation measurement for all three cells, in quanta and in flux.
- **Summary:** Higher capacity is a design expectation; the measured htron range is not the largest.

### D-07

**Claim (verbatim).** "𝐼α is then turned off to make the loop superconducting again, before which 𝐼Δ is turned off." (p.6)

**Internal evidence.** The paragraph says I_α on, I_Δ applied, then I_α off 'before which I_Δ is turned off'. A persistent current results only if the loop closes with I_Δ applied and I_Δ is removed afterwards. No htron panel states whether I_Δ was on during readout.

**Literature.** Fluxoid conservation in a closed superconducting loop.

**Alternatives.** A wording slip for 'after which'.

**Standard practice.** State the pulse sequence with timings (P-6).

**Strongest reading.** Heat, apply current, cool, then remove the current: the standard sequence, presumably intended.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.6
- **Would settle it:** Correct the sentence and show htron readout with I_Δ off.
- **Summary:** As written, the input current is removed while the loop is still normal, which would trap nothing.

### D-08

**Check.** Testing is shown (Fig. 9). No htron simulation is shown. Novelty: htron persistent-current memory cells are prior work [C-003], cited as [12]; the word 'novel' is not examined further.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 3, 9
- **Would settle it:** Show the htron simulation against Fig. 9.
- **Summary:** No htron simulation or comparison appears.

## Group D summary

- Verdicts: 2 Supported, 3 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-05
- Registry changes made in this phase: none
