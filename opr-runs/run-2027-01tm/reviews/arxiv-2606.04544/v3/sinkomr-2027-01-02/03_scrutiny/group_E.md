# Group E: PbTe field-effect device: resistive sensing

### E-01: Deeper resonance from better matching

**Claim (verbatim).** "the resonance here is deeper, reaching 10 dB for G = 3.14 × 2e2 /h (see the pink curve in Fig. 5(c)). The sharper resonance is due to improved impedance matching." (Sec. V, p. 5)

**Internal evidence.** Fig. 5c: about 10 dB at G = 3.14 against the shoulder level. The model with the listed values gives −6.4 to −10.9 dB for G = 0 to 3 and a width of about 14 MHz, comparable with the data.

**Literature.** The matching argument is standard [C-009].

**Alternatives.** Background structure in the line changes apparent depth.

**Standard practice.** P-12.

**Strongest reading.** The deeper dip is consistent with an impedance nearer 50 Ω.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5b–d
- **Summary:** Model and data agree in trend and rough size.

### E-02: Impedance 27.9 − 2.7i Ω

**Claim (verbatim).** "We calculate the circuit impedance at the resonance frequency (f = 167 MHz) to be 27.9 − 2.7i (Ω) for G = 3 × 2e2 /h." (Sec. V, p. 5)

**Internal evidence.** The text says elements other than those listed are identical to Fig. 1b, which includes the 5 kΩ R_onPCB branch. With that branch the review obtains 50.3 − 0.0i Ω near 168 MHz at G = 3 (a nearly perfect match and a very deep dip). 27.9 − 2.8i Ω, and the Fig. 5d depths, are obtained only with the branch removed. The NS numbers (A-06, Fig. 7) are obtained with it included.

**Literature.** Not applicable.

**Alternatives.** The dc line may present a different rf termination than 5 kΩ; the paper does not say.

**Standard practice.** P-9.

**Strongest reading.** The value holds for a circuit without the dc-in branch.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. V, Fig. 1b, Fig. 5d
- **Would settle it:** State the circuit used for each simulation.
- **Summary:** The two devices were evidently simulated with different bias-tee branches.

### E-03: Simulation captures the data qualitatively

**Check.** Fig. 5c,d: depth grows with G and the resonance stays near 167 MHz in both. Depth at G = 0 is larger in the model than in the data.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Holds as a qualitative statement.

## Group E summary

- Verdicts: 2 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
