# Group H: Scope and significance

### H-01: persistence of a coupled microwave response at elevated temperature

**Claim (verbatim).** "These results establish the persistence of a coupled microwave response at elevated temperature." (Abstract)

**Internal evidence.** Rests on E-01 (a power-dependent resonance shift of the right size at 2 K), E-08 (a thermally activated form to 1.2 K) and G-01 (one Al device without it at 500 mK). The sentence says "a coupled microwave response", not qubit coherence, which the abstract limits to 400 mK. The qualifications of E-01 (no qubit-free control, visual evidence above 1.6 K) apply.

**Alternatives.** As E-01 and G-02.

**Strongest reading.** The coupled resonator-qubit response, as seen in punchout, persists to at least 1.6 K and probably 2 K in one device; "establish" is stronger than a single device with a visual 2 K map warrants, but not inconsistent with it.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5, Fig. 6b, Fig. 7
- **Summary:** supported for a coupled response in one device, with E-01's caveats

### H-02: the title's "up to 2 K"

**Check.** Qubit-specific properties (T1, T2*) were measured from 50 to 450 mK, qubit spectroscopy only at 50 mK; from 450 mK to 2 K only the resonator response is shown. The abstract states these ranges, which makes the title a wording issue only. It is a limitation the paper states, so at most Minor.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: title; abstract; Fig. 4; Fig. 5
- **Summary:** the title, "Characterisation of Superconducting Qubits up to 2 K", covers the resonator response above 450 mK, as the abstract says

### H-03: "can sustain dispersive coupling ... promising technologies for scalable quantum architectures"

**Check.** The first half rests on E-01 and G-01 (one Nb device, one Al device). The second half is not tested: T1 is ≈ 2 µs at 50 mK against 14.8 µs for the Al device, the qubit is ≈ 45% thermally excited at 2 K (H-04) and the paper's own conclusion says practical operation requires higher-frequency circuits, filters and amplifiers (p. 18).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4, p. 18, Table 2, Fig. S4
- **Summary:** the coupling persists in one device; "promising" is an unquantified outlook

### H-04: thermal occupation is substantial at 2 K

**Check.** Recomputed: n_B(5.77 GHz, 2 K) = 1/(exp(0.1386) − 1) = 6.7; hf_q/k_BT = 0.210 at 2 K gives an excited-state population P1 = 1/(exp(0.210) + 1) ≈ 0.45 for a two-level qubit. Both are "substantial".

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** n = 6.7 photons and P1 ≈ 0.45 at 2 K

### H-05: "a quantitative foundation" for higher-temperature architectures

**Check.** The quantitative content is one device's coherence to 450 mK, a thermally activated fit of its readout resonance to ≈ 1.2 K and a simulation. The paper's mechanism (F-01) does not stand and its T1 interpretation (D-03) is not shown, so the foundation is narrower than stated; the data themselves are useful.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Figs. 4, 6
- **Summary:** the data are quantitative for one device to 1.2 K; two interpretations built on them do not stand

## Group H summary

- Verdicts: 2 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
