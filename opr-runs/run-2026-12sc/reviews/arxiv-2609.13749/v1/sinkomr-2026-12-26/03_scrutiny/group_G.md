# Group G: Magnetic field

### G-01: operation at 100 mT

**Check.** Fig. 5a shows a clear sinusoid and Fig. 5b a √n_w trend at 100 mT. The field direction relative to the film is not stated, and no zero-field data taken identically are shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a; C-002
- **Summary:** Fig. 5 shows a phase oscillation and its scaling at the stated field.

### G-02: grAl resilience in the literature

**Check.** Ref. [24] reports oscillations up to 0.7 T in-plane and 0.2 T out of plane [C-002]; Ref. [28] a grAl fluxonium beyond 1 T in-plane [C-005]; Ref. [29] a grAl amplifier up to 1 T in-plane [C-006]. The in-plane condition is not mentioned in the paper.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-002, C-005, C-006
- **Summary:** The three sources report what is cited, for in-plane fields.

### G-03: sensitivity at 100 mT

**Check.** In Fig. 5b the points stand above the shaded noise level from a few 1e-4 upward, so a signal of 5e-4 photon is resolved, as the caption says. The vertical line drawn in the same panel is at about 3e-5 (±0.1 decade), where the data are scatter; it disagrees with the caption by about fifteen times and should be corrected. Photon numbers carry the A-07 uncertainty.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5b
- **Summary:** Signals of 5e-4 photon are resolved in Fig. 5b; the line drawn there near 3e-5 is not supported by the data.

### G-04: grAl lifts the field constraint

**Claim (verbatim).** "our use of granular aluminum which have been shown to be strongly magnetic field resilient lift the constraint of some setups using superconducting quantum bits [33]." (Sec. VII, p. 7)

**Internal evidence.** Fig. 5 reaches 0.1 T. Haloscope magnets are several tesla; the paper does not say where the circuit would sit relative to that field.

**Literature.** grAl devices tolerate about 1 T in-plane [C-005, C-006], but Ref. [24] reports only 0.2 T out of plane for this kind of circuit [C-002]. Ref. [33]'s search is for hidden photons, which needs no magnet; for axions it proposes a separate accumulation cavity in the field that passes photons to the qubit's cavity [C-004]. Ref. [24] reports this kind of circuit working to 0.7 T in-plane [C-002].

**Alternatives.** The paper's p. 7 words 'we could imagine' mark higher fields as untested, but the conclusion states the constraint as lifted. Shielding or transport of the signal to a field-free detector would also relieve the constraint for qubits.

**Standard practice.** P-14.

**Strongest reading.** The circuit tolerates more field than conventional aluminium junctions; fitness for haloscope fields is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5; C-002, C-004
- **Would settle it:** The full protocol in the field and orientation a haloscope would use.
- **Summary:** This setup is shown at 100 mT only; tesla-class operation rests on other devices and orientations.

## Group G summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
