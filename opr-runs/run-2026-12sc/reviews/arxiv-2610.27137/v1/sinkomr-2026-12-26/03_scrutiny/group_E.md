# Scrutiny, group E: Implications

### E-01: Potential isolator replacement

**Claim (verbatim).** "establishing it as a potential chip-based integrated replacement for readout-chain isolators" (Abstract, p. 1)

**Internal evidence.** The suppression of idle-time noise is shown. During readout the switch transmits, so it gives no reverse isolation then. All measurements keep three circulators in the chain, the injected noise bypasses them, and no insertion loss or signal-to-noise comparison with the switch absent is reported.

**Literature.** Chapman et al. [C-004] report insertion loss below 0.5 dB for other TIBs; that is not a measurement of this assembly. Rosenthal et al. [C-001] used TIBs with an amplifier as part of a pulsed non-reciprocal scheme, not as a lone isolator.

**Alternatives.** Amplifier pump leakage and noise during readout would reach the resonator through a transmitting switch; nothing in the paper tests this.

**Standard practice.** P-5, P-17: a test with isolators removed, and insertion loss.

**Strongest reading.** The switch is a candidate for one function of an isolator, protecting an idle qubit from noise coming down the output line.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 1a, 1c, 3; C-001; C-004
- **Would settle it:** Coherence, readout efficiency and backaction with one or more circulators removed and a real amplifier on; insertion loss of the packaged switch.
- **Summary:** Idle-time isolation is shown; isolation during readout, insertion loss and operation without circulators are not.

### E-02: Removes size, heat and shielding

**Claim (verbatim).** "These results show that this device could replace ferrite-based circulators and isolators in the qubit readout chain, removing their footprint, thermal load, and magnetic shielding requirements." (Conclusion, p. 4)

**Internal evidence.** No circulator was removed. The switch needs two flux lines; its dissipation and field sensitivity are not measured, and Fig. 1b notes possible flux instability.

**Literature.** Rosenthal et al. [C-001] describe on-chip low-pass filters and bias lines for TIBs; flux-tuned SQUID arrays are field sensitive in general.

**Alternatives.** A flux-biased SQUID device may need its own magnetic shielding.

**Standard practice.** P-8: a conclusion needs a result behind it.

**Strongest reading.** The device avoids ferrite magnets. Whether it replaces circulators, or lowers heat load and shielding needs, is open.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1a, Fig. 1b, conclusion
- **Would settle it:** Heat load on the flux lines, field sensitivity, and operation with circulators removed.
- **Summary:** No removal of circulators is tested, and no heat load or shielding requirement of the switch is measured.

### E-03: Benefit at higher frequency

**Check.** Anferov et al. [C-006] show that higher qubit frequencies relax the temperature limits from thermal photons. They do not study switches. Lower occupancy makes residual photons smaller with or without a switch, and nothing here measures this TIB above 8 GHz.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-006; paper: Fig. 1c
- **Would settle it:** Switch contrast at the higher frequencies intended.
- **Summary:** The cited work concerns high-frequency qubits, not the switch, whose contrast is untested above 8 GHz.

### E-04: Cascading and routing

**Check.** Chapman et al. [C-004] demonstrated two-channel code-domain multiplexed readout of random bit streams (not of qubits) with two TIBs. Series cascading is not demonstrated there; the sentence claims only that such networks are possible.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-004
- **Summary:** A modest outlook; two-TIB code-domain multiplexing of test bit streams has been demonstrated.

### E-05: Prior integration with amplifiers

**Check.** Rosenthal et al. [C-001] report a parametric cavity with TIB switches on both ports.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-001
- **Summary:** Ref. 22 integrates TIBs with a parametric amplifier.

### E-06: Why isolators are needed

**Check.** Wang et al. [C-002] describe the coupling of the readout mode to output-line components as a source of thermal photons that dephase the qubit.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-002
- **Summary:** Standard background on readout-line noise.

## Group E summary

- Verdicts: 3 Supported, 1 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
