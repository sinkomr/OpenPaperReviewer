# Phase 3: Group B, Tuning into the operating regime

### B-01: I_C tuned by field

**Check.** Fig. 2(a) shows steps at about ±33 nA (Fig. 2(c) and 3(a) draw 32 nA). Only the switching current is shown; no repeats or distribution (P-8).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a
- **Summary:** Fig. 2(a) shows voltage steps at about ±33 nA.

### B-02: Normal resistance origin

**Claim (verbatim).** "The normal state resistance is 75 kΩ, predominantly dominated by the polysilicon layer above the thin film." (Sec. III, p. 2)

**Internal evidence.** The normal-branch slope of Fig. 2(a) is about (8 - 1.7) mV / (111 - 33) nA ≈ 81 kΩ (±5 kΩ), consistent with 75 kΩ.

**Literature.** The cited stack has N+ polysilicon over TiN [C-001].

**Alternatives.** Normal TiN in parallel with polysilicon would give the same measured value.

**Standard practice.** A measurement above T_c or a sheet-resistance estimate would separate them.

**Strongest reading.** R_n ≈ 75-80 kΩ.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a
- **Would settle it:** Sheet resistances of the two layers.
- **Summary:** A normal-branch resistance near 80 kΩ is visible; the polysilicon attribution is not tested.

### B-03: Current exceeds I_C

**Check.** The colour scale of Fig. 2(b) reaches 60 nA and the trace of Fig. 2(c) peaks near 45 nA.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2c, 3a
- **Summary:** Fig. 2(c) and 3(a) show peaks above 32 nA.

### B-04: Example trace

**Check.** The peak (≈45 nA) exceeds I_C. The dashed line in Fig. 2(b), described as the cut used for panel (c), lies at about -11 mV (±0.5 mV), not -12 mV.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b
- **Would settle it:** One consistent value of V_DS.
- **Summary:** A peak above I_C is shown, but the marked cut in Fig. 2(b) sits near -11 mV.

### B-05: Enhanced change above I_C

**Claim (verbatim).** "this change is enhanced when we further measure the change in reflected power at an applied drain current of 40 nA, i.e., passed the phase transition (red curve)" (Sec. III, Fig. 2(d))

**Internal evidence.** Peaks near 334 MHz: 0.05, 0.17 and 0.81 dB at 8.6, 30 and 40.8 nA (±0.02 dB). The last step is 4.8 times for a 1.36-fold current increase. The axis label "|ΔΓ|² (dB)" cannot be literal, since the plotted values are negative in places and the reference state is zero change; it reads as a dB difference of magnitudes.

**Literature.** No external support needed.

**Alternatives.** SET resistance also changes with current at V_GS = 1 V; the steep change between 30 and 40.8 nA matches the step of Fig. 2(a).

**Standard practice.** A finer current sweep would show the step directly (optional).

**Strongest reading.** The claim as written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d
- **Summary:** The change rises from 0.17 dB at 30 nA to 0.81 dB at 40.8 nA.

### B-06: Undercoupling at 0.6 T

**Claim (verbatim).** "the resonator in the superconducting state became substantially undercoupled (with respect to its zero field state), thus reducing the variation of the reflection coefficient to ≈ 10%" (Sec. III, p. 3)

**Internal evidence.** 0.81 dB is an amplitude ratio of 10^(0.81/20) = 1.098. The zero-field resonance is not shown.

**Literature.** β ∝ 1/L for this topology; the cited study reports an 884 MHz resonance at zero field for the same capacitor values [C-001], against 334 MHz here.

**Alternatives.** Field-induced loss would also reduce contrast.

**Standard practice.** S11 at 0 and 0.6 T would show it directly (P-11).

**Strongest reading.** The claim as written; the cause is inferred.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d
- **Summary:** A 0.8 dB change is about 10%, and a field-raised inductance would undercouple the circuit.

### B-07: Conditions met

**Claim (verbatim).** "we have demonstrated the ability to meet the conditions required to link the phase transition of the superconducting thin film to the resistance state of the FET" (Sec. III, p. 3)

**Internal evidence.** Fig. 2(a) gives the threshold, Fig. 2(c) currents above it, and Fig. 3(b) a step in reflected voltage at the gate voltage where I_D in Fig. 3(a) crosses 32 nA.

**Literature.** None needed.

**Alternatives.** A smooth SET-resistance effect would not produce a step of this shape; the -4.5 mV trace, which stays below I_C, is smooth.

**Standard practice.** Controls at zero field would add (P-3).

**Strongest reading.** The claim as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a-d, 3a-b
- **Summary:** Current above I_C is reachable and the rf response switches there.

### B-08: Series resistances

**Claim (verbatim).** "A constant slope of 312 kΩ, 112 kΩ associated with the on-state resistance of the FET and 200 kΩ with drain and source low-pass filters, is removed" (Fig. 2 caption)

**Internal evidence.** Fig. 3(a): 27 nA × 200 kΩ = 5.4 mV at an applied |V_DS| of 4.5 mV, and 38 nA × 200 kΩ = 7.6 mV at 7.5 mV, before any drop across film or SET. Both exceed the bias. So either V_DS in Figs. 2(b,c) and 3 is not the applied voltage (for example, already corrected for series drops), or the filters are not in this current path, or a number is wrong. The paper does not say which.

**Literature.** None.

**Alternatives.** As above; the data here cannot choose.

**Standard practice.** State how V_DS is defined and where the filters sit (P-2).

**Strongest reading.** The slope was removed; what V_DS denotes is not determinable.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2 caption, Fig. 3a
- **Would settle it:** The wiring diagram with filter resistances and the definition of V_DS.
- **Summary:** With 200 kΩ in series, the biases and currents of Fig. 3(a) cannot both be the applied voltage and the current.

## Group B summary

- Verdicts: 5 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
