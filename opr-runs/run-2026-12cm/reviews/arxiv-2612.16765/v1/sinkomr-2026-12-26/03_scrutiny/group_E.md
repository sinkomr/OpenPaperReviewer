# Group E: Conclusions and significance

### E-01: TIC gives V_IF simply and reliably

**Claim (verbatim).** "As demonstrated here, precondition-dependent TIC measurements can provide 𝑉IF simply and reliably." (Conclusion, p. 7)

**Internal evidence.** Simulations support an accuracy near ±0.1 V (B-07). On devices, the knee is visible (C-04), but no independent value of V_IF exists to test reliability, the extraction depends on the peak rule for some curves (C-08), on t_pre in an unexplained way (C-02), and shifts about 0.05 V with sweep direction (C-03).

In the authors' favour, V50% spreads by only 0.04-0.07 V (s.d.) within a stack (Fig. 3e) and agrees with the intersection method on the four devices of Fig. S5; neither is an independent check of V_IF.

**Literature.** No independent experimental validation was found in the cited work.

**Alternatives.** See C-05.

**Standard practice.** Reliability of a measurement method is shown by repeatability and agreement with another method.

**Strongest reading.** TIC provides a simple estimator of V_IF, validated in simulation to about 0.1 V where the σ_app peak is well defined; experimental accuracy is untested.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 2b, S2, S4b
- **Would settle it:** Comparison with an independent V_IF method and repeat measurements on the same devices.
- **Summary:** Simple, but experimental reliability is not established.

### E-02: Comparing contacts independently of recombination

**Claim (verbatim).** "The analysis also offers a straightforward way to compare contact properties across device modifications independently of recombination" (Conclusion, p. 7)

**Internal evidence.** The TIC is measured in the dark and does not use a recombination signal, which is a real advantage. But V50% does not preserve the order of V_IF across offsets (B-06), differences of 70 mV are not resolved (C-08), and no experiment varies recombination at fixed contacts.

**Literature.** No outside test found.

**Alternatives.** Removing a contact layer changes offsets, V_BI, film growth and possibly ion density together.

**Standard practice.** Validate against a contact series with independently known energetics.

**Strongest reading.** The knee position can flag large contact changes (about 0.5 V here); smaller differences cannot yet be interpreted.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 2b, 3e
- **Would settle it:** A contact series with measured work functions and offsets.
- **Summary:** Can flag large contact changes, not rank small ones.

### E-03: Influence of SAM and BCP on V_BI and V_IF

**Claim (verbatim).** "The analysis is used to evaluate the influence of thin interfacial layers, such as self-assembled monolayers (SAMs) and bathocuproine (BCP), on the built-in potential and 𝑉IF of PSCs." (Abstract)

**Internal evidence.** The application is carried out. It establishes a large shift of the knee when both layers are omitted (C-10) and a 0.14 V shift without BCP (C-09). The SAM-only effect is unresolved (C-08) and V_BI is not determined (C-11).

**Literature.** [17] reports buffer-layer benefits for modified BCP [C-009]; it does not quantify V_BI.

**Alternatives.** As in C-11.

**Standard practice.** As in C-11.

**Strongest reading.** The paper evaluates the influence of the layers on V50%; the influence on V_BI is inferred only qualitatively.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 2b, 3e
- **Would settle it:** V_BI measurements alongside V_IF for the four stacks.
- **Summary:** V_IF effects partly resolved; V_BI not measured.

### E-04: Do not overestimate ionic losses

**Check.** Both signs appear in Fig. 4e, and [3] shows the same from simulation [C-002].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4e; C-002
- **Summary:** Both signs observed and predicted before.

## Group E summary

- Verdicts: 1 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
