# Phase 3: Group C, Output voltage

### C-01: About 2 V output just above switching

**Claim (verbatim).** "The output voltage of our NbTiN NW which is ≈ 2 V for bias current values slightly above the switching current" (Sec. 3A, p. 3)

**Internal evidence.** 332 uA times 5.86 kOhm = 1.95 V; raw data give 1.96 V [C-005]. This is NW1; NW2 gives about 0.95 V (SFig. 1c). The logic gates themselves output 0.16-1.72 V.

**Literature.** Consistent with Ohm's law for kOhm wires.

**Alternatives.** None.

**Standard practice.** Adequate.

**Strongest reading.** As written for NW1 in a single-wire V-I.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a, SFig. 1b; C-005
- **Summary:** Follows from measured Isw and Rn for NW1.

### C-02: Other superconducting devices limited to mV

**Claim (verbatim).** "whereas in other superconducting devices the corresponding voltage is typically limited to the millivolt range." (Sec. 3A, p. 3)

**Internal evidence.** No citation is attached.

**Literature.** True of most gate-controlled-supercurrent devices: Ruf et al. give millivolts to tens of millivolts and report up to about 0.25 V [C-002]. Not true of superconducting devices generally: the nanowire cryotron, the paper's ref. [31], reports 8.1 V open-circuit output at 4.2 K [C-001].

**Alternatives.** 'Typically' allows exceptions, but the exception is in the paper's own reference list and is the closest comparator.

**Standard practice.** Say which device family is meant.

**Strongest reading.** Larger than most gate-controlled-supercurrent devices reported in [C-002].

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001; C-002
- **Would settle it:** Restrict to GCS devices and cite [35]; compare with nTron-type devices separately.
- **Summary:** Holds for GCS devices; nanowire cryotrons already give volts.

### C-03: Much higher N-state voltage than listed devices

**Claim (verbatim).** "The voltage drop in the N state is much higher compared to many other devices investigated so far [6,8,9,11–23,37–39], making these devices promising for applications." (Sec. 3A, p. 3)

**Internal evidence.** The measured 1-2 V is large.

**Literature.** The comparison agrees with [C-002] for GCS devices. The cited list includes theory papers that report no device voltage; [13], opened, is a theoretical proposal [C-004]; titles of [8], [12] and [17] indicate the same (not opened).

**Alternatives.** None for the size of the voltage.

**Standard practice.** Cite measured devices with their values.

**Strongest reading.** Higher than typical measured GCS devices.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-002; C-004
- **Would settle it:** A table of measured Ic·Rn values from experimental references only.
- **Summary:** Comparison holds, but the cited list includes theory papers without devices.

### C-04: Volt-level output removes need for amplification and eases CMOS interfacing

**Claim (verbatim).** "The voltage drop in the N state exceeds noise floor of cryogenic wiring and electronics eliminating the need for local amplification and enables simpler interfacing with existing CMOS technology." (Sec. 3A, p. 3)

**Internal evidence.** Read-out without cryogenic amplification is shown: all outputs were read with multimeters. Interfacing is not tested. Gate outputs are 0.16, 0.47, 0.86 and 1.72 V, while inputs are 5 V steps (1.69 V for COPY) on DC offsets of 8-58 V supplied by HV amplifiers.

**Literature.** Ruf et al. name the mismatch between output voltage and gate voltage of tens of volts as the obstacle to GCS logic and fan-out [C-002].

**Alternatives.** -

**Standard practice.** Drive a CMOS or a second GCS input (P-12).

**Strongest reading.** Output states are large enough to read without cryogenic amplification.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3e-h; C-002
- **Would settle it:** Drive one gate from another gate's output, or a CMOS receiver from an output.
- **Summary:** Easy read-out is shown; CMOS interfacing is not, and input requirements are far from CMOS levels.

## Group C summary

- Verdicts: 1 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
