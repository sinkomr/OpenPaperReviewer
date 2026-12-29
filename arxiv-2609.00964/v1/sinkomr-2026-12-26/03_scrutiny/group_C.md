# Group C: device D as a circuit

### C-01: Q of device D

**Check.** Table S1 lists Qint = 2803 and Fig. S6 about 2.85e3 at base, matching "approximately 3 × 103". The reference value 4.5e4 is consistent with its much narrower line in Fig. 4b; its fit is not shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Hybrid Q agrees between text, table and supplementary figure.

### C-02: reference is power independent

**Check.** Fig. 4b shows the reference peak at the same frequency for three powers, while Fig. 4a shows device D moving down and becoming Duffing-like.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Visible directly in Fig. 4a,b.

### C-03: nonlinearity shows inductive participation

**Claim (verbatim).** "indicate the flake participates inductively in the hybrid circuit" (p. 5)

**Internal evidence.** The power shift appears only with the flake (Fig. 4a inset, to about -13e-4), so it is tied to the flake or its interface.

**Alternatives.** Kinetic-inductance nonlinearity, or absorptive heating of the flake, which also lowers frequency given the measured negative temperature coefficient. The paper does not separate them (P-13). The power used for the temperature sweeps is not stated.

**Strongest reading.** The flake or its interface adds a power-dependent term; kinetic inductance is one explanation.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a, Methods E
- **Would settle it:** the low-temperature sweep repeated at two or more powers well below the onset of nonlinearity.
- **Summary:** Flake-related nonlinearity shown; heating not excluded and sweep power not given.

### C-04: capacitive termination picture for device D

**Claim (verbatim).** "The resonance frequency of the hybrid device is comparable to that of the reference resonator, consistent with the flake acting as a capacitive termination" (p. 5)

**Internal evidence.** 5.141 against 4.857 GHz, 6 % apart, as expected for a large shunt capacitance near the quarter-wave limit. With the listed Ceff = 8.68 pF, Z0 = 50 Ω and equal lengths (assumed), the model gives 5.08 GHz without Lk and lower with it (see B-05).

**Strongest reading.** Qualitatively a capacitive termination; the listed values do not close quantitatively without unstated parameters.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table S1, Eqs. 5-7
- **Would settle it:** Z0 and line length for the hybrid resonator.
- **Summary:** Qualitative picture holds; numbers do not close with the information given.

### C-05: niobium control gap

**Claim (verbatim).** "with a fitted superconducting gap of 1.48 meV, in agreement with previous measurements of the niobium film" (p. 5)

**Internal evidence.** Fig. 4c: the Nb data follow the s-wave curve. No uncertainty on 1.48 meV.

**Literature.** Ref. [71] reports 2Δ(0) = 24 cm⁻¹ (Δ = 1.49 meV) for its own 150 Å Nb film [C-009]. It did not measure the film used here.

**Strongest reading.** The fitted gap agrees with a published Nb film value.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** Medium
- **Basis:** paper: p. 5; C-009
- **Would settle it:** rewording to "a niobium film".
- **Summary:** Value agrees with a different Nb film, not "the niobium film".

## Group C summary

- Verdicts: 2 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-02
- Registry changes made in this phase: none
