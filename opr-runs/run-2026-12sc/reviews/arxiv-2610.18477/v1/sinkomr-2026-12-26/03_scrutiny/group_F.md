# Group F: Literature framing and significance

### F-01: C-shunt spectrum in the literature

**Claim (verbatim).** "A capacitively shunted flux qubit (C-shunt) provides a tunable spectrum with large positive anharmonicity without a superinductor [39, 40]." (Sec. I)

**Internal evidence.** Citation claim.

**Literature.** Ref. [39] reports an anharmonicity of 500-910 MHz at its devices' operating (degeneracy) point [C-003]. Ref. [40] was not opened. "Tunable" and "large positive" do not hold together away from degeneracy [C-005].

**Alternatives.** Not applicable.

**Standard practice.** State that the large value applies near half flux.

**Strongest reading.** Large positive anharmonicity near the degeneracy point, without a superinductor.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-003; C-005
- **Would settle it:** A qualification of the bias range.
- **Summary:** Holds near degeneracy, not across the tuning range.

### F-02: Theory proposal

**Check.** Ref. [41] proposes a C-shunt flux coupler to suppress residual couplings between transmons [C-005]. Its design idles the coupler below the qubit frequencies, unlike this device; the paper does not say so.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The cited proposal exists as described.

### F-03: Feasibility of low-interaction idling with fast gates

**Claim (verbatim).** "These results demonstrate the experimental feasibility of C-shunt flux-qubit couplers for combining low-interaction idling with fast entangling operations between transmon qubits." (Abstract)

**Internal evidence.** A CZ gate with a 99.23(15)% IRB estimate (D-01) and single-qubit X estimates above 99.7% (C-01) are shown on a C-shunt-coupled pair. The idle side is weaker: exchange is not suppressed at the quoted idle bias (B-02), residual ZZ there is not reported (B-01), and the positive anharmonicity that motivates this coupler is not in play at the operating biases (A-03).

**Literature.** Comparable or better CZ and idle performance is reported with transmon couplers [C-006].

**Alternatives.** The idle performance may come mainly from the 96 MHz qubit detuning.

**Standard practice.** Report idle ζ and exchange (P-9, P-19).

**Strongest reading.** A C-shunt flux coupler can mediate a fast CZ between transmons while single-qubit gates remain at the 99.7% level.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-02
- **Basis:** paper: Figs. 2, 3
- **Would settle it:** ζ and g_eff at the idle bias used for the gate data.
- **Summary:** CZ and single-qubit performance are shown; low-interaction idling is only partly shown.

## Group F summary

- Verdicts: 1 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
