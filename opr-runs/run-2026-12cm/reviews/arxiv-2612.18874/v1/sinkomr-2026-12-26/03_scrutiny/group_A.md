# Group A: Framework and autonomy

### A-01: Autonomous pipeline introduced

**Claim (verbatim).** "we alleviate this bottleneck by introducing a fully autonomous tuning pipeline for existing crossbar chips designed to benchmark semiconductor spin qubits" (Abstract, p. 1)

**Internal evidence.** Fig. 1d and Fig. 2, 3, 4a, 4b, 4d (left) show one unassisted progression through charge-sensor, double-dot, readout and drive stages on a QARPET tile. The paper states what was done by hand: readout-circuit calibration before the run (S-16, Note S3) and the swarm optimiser, launched manually (p. 9).

**Literature.** Ref. [41] [C-001] had already reported a fully autonomous tune-up from a grounded device to Rabi oscillations in a different device; the paper cites it and claims no priority.

**Alternatives.** Human intervention inside the run: the paper says there was none and shows no log. Code and data are not yet available, so this cannot be checked.

**Standard practice.** Repeated runs with a success rate (P-9) would show how reliably the pipeline works; the claim as worded (that a pipeline was introduced) does not need them.

**Strongest reading.** A pipeline that autonomously tuned one tile once, with the stated manual inputs.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d, Fig. 2-4; p. 9
- **Summary:** One unassisted progression through the stages is shown; stated manual inputs lie outside it.

### A-02: Extended finite-state machine

**Check.** A design description, consistent with Fig. 1c and Tables S1-S3; the code is not yet available.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Design description consistent with the state diagram and routing table.

### A-03: Failure triggers fallback

**Claim (verbatim).** "a stage failure automatically triggers a fallback to an earlier stage, which needn’t be the immediately preceding one" (Introduction, p. 2; Fig. 1c)

**Internal evidence.** Table S3 lists the routing. p. 10 states that fallback paths were not invoked for the presented data, so nothing shows one working. The sensor's coarse recalibration (Fig. S5) is a within-stage routine, not a stage fallback.

**Literature.** No source is cited for it.

**Alternatives.** The routing could exist in code but fail to recover a run; nothing in the paper tests this.

**Standard practice.** A forced-failure test or a logged run that used a fallback.

**Strongest reading.** Fallback transitions are specified (Table S3); their operation is not shown.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 10; Table S3
- **Would settle it:** A logged run in which a fallback fired and tuning then succeeded.
- **Summary:** Fallback routing is tabulated but was never exercised in the shown data.

### A-04: Cold start with Table S1 bounds

**Claim (verbatim).** "From a ‘cold start’, supplying only generic parameters and search bounds informed by similar devices (Table S1)" (Introduction, p. 3)

**Internal evidence.** The sensor bounds in Table S1 (vPs −550 to −150 mV, vBs −350 to −100 mV) do not match the search shown in Fig. 2a, whose evaluated points reach the corners of Ps −500 to −100 mV and Bs −300 to −50 mV; Fig. S4 agrees with Fig. 2a. The double-dot bounds do match Fig. 2e. The screening-gate voltage is not listed in Table S1 although Table S3 lists it as a fallback parameter; ohmic bias and readout calibration are not listed either (S-16, Note S3 says the calibration was done before the run).

**Literature.** No source needed.

**Alternatives.** Table S1 may list recommended defaults and not the values of this run; the table title says 'used by ANITA'.

**Standard practice.** The exact configuration of the shown run (P-10).

**Strongest reading.** A run started from zero plunger and barrier voltages with broad bounds, plus hand-set items not all listed.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table S1; Fig. 2a; Fig. S4; Table S3
- **Would settle it:** The configuration file of the shown run.
- **Summary:** Listed sensor bounds differ from the searched range, and some hand-set values are not listed.

## Group A summary

- Verdicts: 2 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
