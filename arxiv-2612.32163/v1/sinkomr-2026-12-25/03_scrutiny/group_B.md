# Phase 3: Group B: Quasi-reversible logic gates

### B-01: RQFP gate is logically and physically reversible

**Claim (verbatim).** "the RQFP gate is logically reversible. ... the RQFP gate can operate in a timereversible manner and is thus physically reversible." (pp. 3-4, Fig. 2a)

**Internal evidence.** With x = MAJ(not a, b, c), y = MAJ(a, not b, c), z = MAJ(a, b, not c) the eight inputs give eight distinct outputs (recomputed). Fig. 2h shows exactly these outputs.

**Literature.** Ref 27 (full text) simulated the junction phases under forward and reversed drive and reports the gate physically as well as logically reversible [C-001].

**Alternatives.** Fabrication spread breaks the ideal symmetry; a 2025 preprint estimates this raises dissipation above the ideal [C-002]. That affects the energy floor, not the logical mapping.

**Standard practice.** Simulation of an ideal circuit is the usual evidence; no measurement of reversibility is claimed.

**Strongest reading.** As written, for the nominal circuit.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: pp. 3-4; C-001
- **Summary:** Mapping recomputed as bijective; time-reversibility simulated in ref 27.

### B-02: Simulated RQFP gate energy

**Claim (verbatim).** "the energy dissipation was estimated to be 1.93 × 10−21 J ≈ 33kBT at 1 GHz by numerical simulations" (p. 4)

**Internal evidence.** 1.93e-21 J / (kB x 4.2 K) = 33, as stated. No figure or methods text says whether this is at 0 K, over which inputs, or with which buffers.

**Literature.** Ref 27 simulates an RQFP gate, but with an earlier parameter set, so it does not fix this number [C-001].

**Alternatives.** Peripheral buffers or input amplitude could be included or excluded and change the value severalfold.

**Standard practice.** A quoted simulation result normally comes with its conditions (P-2).

**Strongest reading.** A simulated value of this order is reported.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 4
- **Would settle it:** The simulation conditions (temperature, input patterns, netlist) and the per-junction breakdown for this gate.
- **Summary:** The simulation behind the value is not shown.

### B-03: Cause of the gap between estimate and simulation

**Claim (verbatim).** "various parameters, such as LIc products and input signal amplitudes, affect the energy dissipation of AQFPs37, which caused the discrepancy between the analytical estimation and simulation results" (p. 4)

**Internal evidence.** The analytical 6e-22 J recomputes to 6.5e-22 J (sum of Ic = 375 uA); the simulated value is three times larger. The attribution is stated without any variation of parameters.

**Literature.** Ref 37 (not accessible here) is cited for the general dependence, not for this circuit.

**Alternatives.** The rough formula itself (prefactor 2, tau as the only time scale) may be off by this factor; nothing separates the two.

**Standard practice.** An attribution of a discrepancy is normally tested by changing the named parameter.

**Strongest reading.** Such parameters affect AQFP dissipation and may contribute.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4
- **Would settle it:** A simulation in which LIc and input amplitude are varied toward the ideal values of the estimate and the 6e-22 J figure is recovered.
- **Summary:** No analysis shows these parameters account for the factor of three.

### B-04: Minimum energy of the qr gates

**Claim (verbatim).** "the minimum energy dissipation is given by the energy costs for erasing x and z (= 2kBTln2)" (p. 5)

**Internal evidence.** p. 5 itself says X and Z undergo slight nonadiabatic switching for (a, c) = (1, 1), adding ~1e-22 J, and that buffers which would remove it are omitted. 1e-22 J = 1.7 kBT, larger than 2 kBT ln2 = 1.39 kBT. So for the fabricated gate the floor is not 2 kBT ln2. The paper states this, hence Minor.

**Literature.** Ref 28 (abstract) reports that erased data set the minimum for its reversible flip-flop circuit [C-003]. A 2025 preprint finds parameter mismatch raises termination dissipation several-fold [C-002].

**Alternatives.** Fabrication spread adds further non-ideal dissipation.

**Standard practice.** Ideal-circuit statement; spread not simulated (P-12).

**Strongest reading.** 2 kBT ln2 is the floor of an idealized gate with buffers added after the erased outputs.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5; C-003; C-002
- **Would settle it:** Simulated quasi-static energy of the fabricated qr-AND netlist for all four inputs, with and without the extra buffers.
- **Summary:** Holds for an ideal gate with extra buffers; the built gate has a further ~1e-22 J for one input.

### B-05: qr gates are energy- and hardware-efficient

**Claim (verbatim).** "the energy dissipation is much less than that of irreversible logic gates (typically, > 100kBT)23,33, and no additional hardware or clocking schemes, such as Bennett clocking and conservative logic, are required" (p. 5)

**Internal evidence.** The qr gates reuse the RQFP structure, simulated at 33 kBT at 1 GHz (B-02); they were not separately simulated.

**Literature.** Ref 33 (full text, Fig. 4d) simulates an irreversible majority gate: about 1e-20 J (about 170 kBT) at 1 GHz for the input (1, 0, 1), which switches nonadiabatically, and about 5e-22 J (about 8 kBT), falling with frequency, for (1, 1, 1) [C-005]. Only these two inputs are shown; a typical value above 100 kBT is consistent if most mixed inputs behave like (1, 0, 1).

**Alternatives.** Parameter sets may differ, and for some inputs an irreversible gate dissipates less than 33 kBT; the typical-input comparison (about five-fold against the nonadiabatic case) survives this.

**Standard practice.** Same-condition simulation of both gates would be optional.

**Strongest reading.** As written; 'no additional hardware' means relative to reversible schemes that restore garbage.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: pp. 4-5; C-005
- **Summary:** A gate of about 33 kBT sits well below the nonadiabatic-input energy of a published irreversible MAJ gate.

### B-06: Correct gate operation measured

**Claim (verbatim).** "demonstrating the correct logic operations of all circuits" (p. 5, Fig. 2h)

**Internal evidence.** Recomputed truth tables for x, y, z, MAJ(a,b,c) and a AND c over the eight inputs agree with every label, and pulses appear exactly where the label is 1 (panel read at 300 dpi).

**Literature.** Consistent with the earlier demonstration of RQFP-based circuits [C-006].

**Alternatives.** Input feed-through would mimic an input, not these functions.

**Standard practice.** All input combinations are applied (P-4); 100 kHz only; one chip.

**Strongest reading.** As written, at 100 kHz and 4.2 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2h
- **Summary:** All 40 output labels match the expected truth tables and the traces.

### B-07: Measured gate operating margins

**Check.** Routine measured values, reported without a margin definition, raw data or number of chips. These are omissions to note, not evidence against the numbers.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 5
- **Summary:** Routine reported values; definition and data not shown.

### B-08: Gates usable as building blocks

**Check.** The adder (C-01) and microprocessor datapath (D-02) built from these gates ran at 100 kHz, which shows they compose.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 2h, 4c
- **Summary:** Larger circuits built from them ran at low speed.

## Group B summary

- Verdicts: 5 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-01
- Registry changes made in this phase: none
