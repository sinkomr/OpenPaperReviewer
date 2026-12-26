# Group C: Pump–probe method

### C-01: Novelty of the pump–probe technique

**Claim (verbatim).** "we introduce a pump-probe technique which allows us to measure their intrinsic relaxation time." (p. 2)

**Internal evidence.** Figs. 3 and 4 show the sequence working, and parking the qubit at a chosen detuning during the delay gives the Purcell curve.

**Literature.** Excite–wait–read measurements of TLS T1 through a qubit are long established: Ref. [45] swaps an excitation into a TLS, waits and swaps it back [C-001]. Ref. [25] polarizes long-lived TLSs by repeated qubit operations and follows their relaxation [C-002].

**Alternatives.** Not applicable.

**Standard practice.** Novelty statements should say what differs from earlier protocols.

**Strongest reading.** The paper adapts qubit-mediated TLS pump–probe to the weak-coupling regime, with repeated incoherent pumping and detuning-dependent parking.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001; C-002
- **Would settle it:** a sentence stating the difference from the protocols of Refs. [25] and [45].
- **Summary:** Useful adaptation, but qubit-mediated TLS pump–probe already existed.

### C-02: Polarizing the TLS

**Claim (verbatim).** "This fit reveals that by repeating the pumping cycle N -times we can polarize the TLS" (p. 3)

**Internal evidence.** In Fig. 3b the measured return grows with N from about 0.1 to 0.2, before any model is applied. The absolute TLS population (inset) comes from a two-parameter Solomon fit; the fit lies above the N = 1 data and below some N = 60 points.

**Literature.** Solomon-equation treatment of Ref. [42]; polarization of TLSs by a qubit was shown in Ref. [25] [C-002].

**Alternatives.** Qubit heating by repeated resets and pulses; the off-resonance trace of Fig. 3c bounds it for N = 400.

**Standard practice.** P-2: no parameter uncertainties.

**Strongest reading.** Repeated pumping raises the TLS population; the quoted values are model-dependent.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Measured return rises with N.

### C-03: Larger polarization in Fig. 3c

**Check.** Fig. 3c uses N = 400 against at most 60 in Fig. 3b, and its larger inferred population follows the same trend. The two panels also differ in t_probe, which the model accounts for.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Consistent with the trend with N.

## Group C summary

- Verdicts: 2 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
