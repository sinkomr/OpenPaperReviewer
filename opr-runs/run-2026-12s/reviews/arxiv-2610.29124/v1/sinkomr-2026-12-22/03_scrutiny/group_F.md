# Group F: Conclusions and significance

### F-01: The diode originates from magnetization-current coupling

**Claim (verbatim).** "Numerical simulations combining magnetization dynamics and Josephson phase dynamics reproduce these features, confirming that the JDE originates from interfacial coupling between magnetization and Josephson current." (Abstract; title; p. 13)

**Internal evidence.** Three gaps. (1) Zero field in the model: (S1) has antiferromagnetic coupling Jex > 0, so the rest state has mt = -mb and m+ = 0. Supp. Note 3B gives m+ = η(h + αΓ sin φ) to first order. At h = 0 the moment is induced by the current, odd in φ, so the effective relation sin(φ - α·m+) + i2 sin 2φ stays odd in φ and Ic+ = |Ic-|. The stated model therefore gives no zero-field JDE unless a remanent m+ is added, which contradicts or is absent from the antiferromagnetic ground state. (2) No simulation shows the measured zero-field value: Supp. Fig. 3c-d read about 2 % or less at zero flux. (3) The three data sets are matched with different α, i2 and Γ. Reproduction with adjusted inputs does not confirm an origin.

**Literature.** A zero-field diode arises without magnetism from self-field plus trapped flux [C-001].

**Alternatives.** Residual field or trapped flux with self-field and nonuniform Jc; the fast parallel-channel oscillation (B-08).

**Standard practice.** A tier-3 origin claim needs a control in which the magnetization is changed or absent (P-3).

**Strongest reading.** Magnetization-current coupling remains a hypothesis for the asymmetries of this junction; no narrower form of the origin claim is established.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Eqs. (1), (S1), Supp. Note 3B, Fig. 2d, Supp. Fig. 3; C-001
- **Would settle it:** A measurement that changes the magnetization at fixed effective field (history or warm-up) and follows the diode sign, plus a simulation from one stated parameter set that yields the measured zero-field η.
- **Summary:** As written the model gives no diode at zero field, no zero-field diode is simulated, and ordinary causes are not excluded.

### F-02: Unified mechanism

**Claim (verbatim).** "These results suggest that magnetization–supercurrent coupling provides a unified mechanism for the enhanced second-harmonic response and finite phase shift required to account for the observed Shapiro response and the zero-field JDE." (p. 13)

**Internal evidence.** α is (-15, 75), (-6, 30) and (40, 20); i2 is -0.2, -0.1, +0.1; dynamic screening and interference rescaling are invoked without a shown derivation. The zero-field case is addressed in F-01.

**Literature.** None needed.

**Alternatives.** Separate causes for the dc, resonance and rf observations.

**Standard practice.** P-12.

**Strongest reading.** Each data set can be mimicked by the model family with its own parameters, except the zero-field value, which is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eqs. (S5), (S7), (S10), Supp. Note 3B
- **Would settle it:** A joint fit of Figs. 2-4 with one set of material parameters.
- **Summary:** Parameters change between data sets and the zero-field case is not reproduced.

### F-03: Interfacial magnetic structure

**Claim (verbatim).** "they suggest antiferromagnetic alignment between the two interfacial magnetic layers, while preserving ferromagnetic order within each individual layer." (p. 13)

**Internal evidence.** Antiferromagnetic exchange is assumed in (S1); Note 1 says the data are consistent with it and that other spin configurations give similar results in unpublished work.

**Literature.** No cited source determines the alignment for FTS.

**Alternatives.** Ferromagnetic alignment, which would also permit a remanent m+.

**Standard practice.** No direct probe.

**Strongest reading.** A hypothesis.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-09
- **Basis:** paper: Supp. Note 1, p. 13
- **Would settle it:** Magnetometry or magneto-optic measurement of the stacked interface.
- **Summary:** The structure is an input of the model, and no measurement distinguishes it from other structures.

### F-04: A route to pinpoint the mechanism

**Claim (verbatim).** "This work provides a transport-based route to pinpoint the microscopic mechanism of the JDE" (Abstract)

**Internal evidence.** The paper combines switching statistics, field hysteresis, a finite-voltage feature and Shapiro steps. None is paired with a prediction of the competing mechanisms.

**Literature.** None needed.

**Alternatives.** Not applicable.

**Standard practice.** P-3.

**Strongest reading.** These transport probes are a reasonable starting set for testing a mechanism.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2-4
- **Would settle it:** Show for each probe a result that would differ under a non-magnetic mechanism.
- **Summary:** The combination of dc, field-history and rf probes is useful, but as applied it does not discriminate between mechanisms.

### F-05: Device design implication

**Claim (verbatim).** "enables the design of nonreciprocal superconducting devices in clean, interface-engineered van der Waals systems." (Abstract)

**Internal evidence.** No device is designed or tuned using the mechanism.

**Literature.** None needed.

**Alternatives.** Not applicable.

**Standard practice.** Not applicable.

**Strongest reading.** Stacked FTS junctions can show a diode response.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** F-01
- **Basis:** paper: Abstract
- **Would settle it:** Show a device property changed as predicted by the proposed mechanism.
- **Summary:** No design rule or tunable parameter is demonstrated.

## Group F summary

- Verdicts: 0 Supported, 1 Partially Supported, 4 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
