# Phase 3: Group B, Architecture and circuit

### B-01: mux21 design features

**Check.** The mux21 design paper describes an architecture designed for differential readout [C-004]. The measured effect of 'faster' is judged under C-03, and the measured chain used single-ended electronics, as Sec. 2 states.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-004; paper: Sec. 2
- **Summary:** Differential design is documented for mux21; the speed part is judged under C-03.

### B-02: Differential paths reject RF

**Check.** Durkin et al. report lower EMI susceptibility with differential than single-ended input coils [C-003, abstract]. Sec. 2.3 states that demonstration in this chain must wait for the warm electronics.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-003; paper: Sec. 2.3
- **Summary:** The cited work reports lower EMI susceptibility with differential input coils; the paper says it has not yet shown this itself.

### B-03: Fewer row-address pairs

**Check.** 10 + 50/10 = 15 against 50. Dawson et al. demonstrate the two-level switch with the same counting (10 + 10 for 100 rows) [C-005].

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. 2; C-005
- **Summary:** 10 row selects plus 50/10 = 5 group switches gives 15 pairs.

### B-04: Lower heat load and cost

**Claim (verbatim).** "This reduces the heat load on the lowest temperature stages of the cryogenic system, as well as the integration cost and complexity of these TDM chips." (Sec. 2, p. 3)

**Internal evidence.** Only the wire count.

**Literature.** Dawson et al. [C-005] support the reduction in row-select lines.

**Alternatives.** Added group switches could lower chip yield or add addressing power on chip.

**Standard practice.** A thermal budget would normally accompany a heat-load statement.

**Strongest reading.** Wiring, and with it conducted load and integration work, is reduced.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2
- **Would settle it:** A heat-load budget in µW per stage and a statement of the added chip-level switches and yield.
- **Summary:** Fewer wires lowers wiring load and integration effort; cost and complexity of the chips themselves are not assessed.

### B-05: Higher signal amplification

**Claim (verbatim).** "higher TES signal amplification" (Abstract)

**Internal evidence.** Fig. 5: modulation depth 9.9 mV (3x2) and 6.5 mV (2x3) against 8.0 mV single-ended. Peak slopes digitised from the curves are about 1.01, 0.67 and 0.75 mV/µA (± 5 %), so 3x2 is about 1.3 times and 2x3 about 0.9 times the single-ended SSA. Sec. 2 asserts that mux21 SQUIDs have higher gain; no SQ1 transfer curve is shown.

**Literature.** The mux21 papers read only as abstracts [C-004, C-003] do not quote a gain.

**Alternatives.** The claim may refer to SQ1 gain known from design or bench tests not shown.

**Standard practice.** A gain claim is shown as a transfer function of the deployed chain.

**Strongest reading.** One candidate differential SSA (3x2) gives about 24 % more modulation depth and about 30 % more peak slope.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5, Sec. 2.3
- **Would settle it:** A referred-to-TES-input gain (A/A or V per µA of input current) for the chain that will be deployed, against the current chain.
- **Summary:** Only one of two candidate SSAs has higher gain than the single-ended one, none is selected, and SQ1 gain is not measured.

### B-06: What sets row dwell

**Claim (verbatim).** "The row dwelling time is set primarily by the cryogenic SQUID components" (Sec. 2.1, p. 3)

**Internal evidence.** Fig. 1 shows the response but not its origin.

**Literature.** In Doriese et al. [C-002] the open-loop bandwidth involves the chip-to-SA loop and, separately, the SA and its transmission line.

**Alternatives.** Cable capacitance, amplifier bandwidth and MCE slew could all contribute.

**Standard practice.** The limit is normally located by changing one element at a time.

**Strongest reading.** Cryogenic components are one important contributor.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.1, Sec. 3; C-002
- **Would settle it:** Settling time of the same device with two warm-electronics or SSA bandwidths.
- **Summary:** No test separates cryogenic from warm-electronics limits, and the paper expects the time to improve with new warm electronics.

### B-07: Aliased-noise scaling

**Check.** Amplifier noise of open-loop bandwidth f_OL (noise bandwidth (π/2) f_OL) sampled once per frame of N·t_row folds by sqrt(2·(π/2)·f_OL·N·t_row) = sqrt(π f_OL t_row N), proportional to sqrt(N) at fixed t_row (derivation).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. 2.1
- **Summary:** Follows from noise bandwidth against per-channel sampling rate.

### B-08: Time constant of the transient

**Claim (verbatim).** "a transient current is present in the readout column from the previous row that persists with a time constant set by the self-inductance of the SQ1 input coil and readout circuit resistance" (Sec. 2.2, p. 4)

**Internal evidence.** No calculation is shown. By the paper's own Sec. 2, each SQ1 is coupled to its detector through its input coil and its output is in series with the SSA input coil. A row switch changes which SQ1 drives the output loop; the current in each SQ1 input coil is set by its TES and does not switch.

**Literature.** Doriese et al. [C-002] attribute the low-pass response to the loop inductance (SA input plus wiring), with the SQUID dynamic resistance.

**Alternatives.** A slip of wording (SSA input coil intended) is the likely reading.

**Standard practice.** Not applicable.

**Strongest reading.** A transient with an L/R time constant exists in the column; L is that of the output loop.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2; C-002
- **Would settle it:** Stating the loop inductance (SSA input coil and wiring) and the SQUID dynamic resistance, with their values.
- **Summary:** The switched loop is the SQ1 output into the SSA input coil; the SQ1 input coil sits in the TES bias circuit.

## Group B summary

- Verdicts: 4 Supported, 3 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03, B-06
- Registry changes made in this phase: none
