# Phase 3: Scrutiny, group F: Microscopic model (Fig. 4)

### F-01: Puddle-network picture

**Claim (verbatim).** "the system should not be viewed as a structurally granular film, but as an emergent moiré network of local paired puddles embedded in a conducting background" (Sec. II.D, p. 8; Fig. 4a)

**Internal evidence.** Fig. 4a is a cartoon. No measurement (scanning probe, local tunnelling, Josephson-array signatures such as Fraunhofer patterns) of puddles is offered; the evidence is the transport features read through this picture (circular for the interpretation). The model contrasts with the Abstract's 'clean' platform (G-02) and requires a conducting background that is not independently identified.

**Literature.** [C-001] (opened) reports two critical-current scales and Fraunhofer-like modulation in twisted trilayer graphene and attributes them to super-moiré inhomogeneity, supporting inhomogeneous superconducting regions in that class of device, but in another device and with different conclusions on the insulator. The theory [C-004] (opened) applies to islands on a dirty normal-metal film with a transition tuned by island spacing.

**Alternatives.** A homogeneous 2D electronic system with interaction and localization corrections (D-04, D-05) needs no puddles.

**Standard practice.** Granularity is usually supported by an independent signature such as critical-current oscillations, a two-step resistive transition, or imaging (P-8).

**Strongest reading.** A puddle-network picture is a possible phenomenological reading; it is assumed, not shown.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a is schematic; no puddle signature shown; C-001; C-004
- **Would settle it:** An independent signature of puddles in this device (critical-current oscillations, local probe).

### F-02: Larkin-Feigel'man renormalization

**Check.** [C-004] (opened, Feigel'man and Larkin, Chem. Phys. 235, 107) derives an effective charging energy suppressed exponentially in the Andreev conductance, E_C* of about G_A exp(-G_A/2) for G_A in units of 2e^2/(pi hbar); in units of e^2/hbar the exponent is pi G_A/4, which matches the paper's formula up to the prefactor. The result is for superconducting islands on a dirty normal metal film and a transition to a normal metal tuned by island spacing, not an insulator. The formula appears in [72]; [71] ([C-005], abstract opened; its full text was searched for 'charging' with no occurrence) treats Andreev conductance and Josephson coupling and does not contain the same formula. The paper does not define the unit of G_A.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### F-03: Mechanism of the field-driven collapse

**Check.** No measurement of the Andreev conductance, the charging energy or the Josephson couplings is shown; the mechanism is inferred through a model whose parameters are in the Supplement. It depends on the puddle picture (F-01). The same data have the fermionic readings in D-04, D-05 and D-10.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** F-01
- **Basis:** paper: Sec. II.D; no independent measurement of G_A or E_C
- **Would settle it:** Independent estimates of G_A and E_C and the fitted parameters.

### F-04: Qualitative agreement of the simulation

**Check.** Fig. 4c reproduces the evolution from a zero-bias dip at 0.2-0.3 T through a weak feature near 0.32-0.4 T to a growing zero-bias peak at 0.5-1 T, as in Fig. 4b. The theory is plotted against energy epsilon (meV) and the experiment against current (nA); the mapping is not given. The simulated peak at 1 T is much sharper and taller than the measured one. 'Qualitative agreement' is what is stated and is what is seen; it does not discriminate between models with the same two channels.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### F-05: Zero-bias anomaly coefficient C*

**Check.** The coefficient C* is defined and its field dependence shown only in the Supplemental Material, which was not supplied.

- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Sec. II.D cites the Supplemental Material for C*, not supplied
- **Would settle it:** The Supplemental Material fitting section.

### F-06: Powerful evidence for the model

**Check.** A two-channel phenomenological conductance fitted to dV/dI curves reproduces their shape (F-04); the same shape arises from other ways of combining a coherent and an incoherent channel. No test discriminates the model from the fermionic alternatives (D-04, D-05, D-10), and the model rests on the unshown puddle picture (F-01).

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** F-01
- **Basis:** paper: Fig. 4c is qualitative; alternatives not tested
- **Would settle it:** A fit with independently constrained parameters that fails for a fermionic alternative.

## Group F summary

- Verdicts: 2 Supported, 0 Partially Supported, 3 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
