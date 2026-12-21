# Phase 3: Group E: Microscopic mechanism: Josephson network, Andreev dissipation and Bose-Hubbard model

### E-01: Josephson-network collapse in a Bose-Hubbard framework

**Claim (verbatim).** "We describe the transition as a magnetic field-driven collapse of a phase-coherent Josephson network where the competition of Josephson coupling and Coulomb interaction is essential in the Bose-Hubbard model [44-46]." (Introduction, p. 3; Sec. II.D; Fig. 4a)

**Internal evidence.** Fig. 4b and 4c show 14 measured and 14 simulated dV/dI curves with a similar evolution from a dip to a peak. The model has at least a coherent channel, an incoherent Coulomb-blockade channel, a field-dependent Josephson coupling, an Andreev conductance and a zero-bias-anomaly coefficient C*, with the field dependence of each apparently set by fitting (details in the Supplement). The simulated axis is energy (meV) and the measured axis is bias current (nA); how one is mapped to the other is not stated. The theory curves show a sharper, taller peak at high field than the data. 'Qualitative agreement' of a multi-parameter model with a family of curves does not test the mechanism.

**Literature.** [44-46] (Ma and Lee, Fazio, Greiner) are general sources for localised superconductors, junction-array QPTs and the cold-atom Bose-Hubbard transition (records checked, not opened). [71] and [72] were read (C-008 and C-009): they treat Andreev conductance with Coulomb effects and an island array coupled to a metal film that undergoes a superconductor-to-metal transition, not an insulating transition.

**Alternatives.** Other models of the same shape: dynamical Coulomb blockade for normal electrons with a superconducting-fluctuation contribution; a disorder-driven Griffiths scenario (Mahapatra et al. [C-002]).

**Standard practice.** P-44 to P-47: a mechanism fit needs the model's free parameters, their correlations, fixed values, residuals and a comparison with alternative models.

**Strongest reading.** A two-channel model with field-dependent parameters reproduces the qualitative evolution of dV/dI. It is not tested against alternatives, and its parameter values are not available.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Low
- **Basis:** paper: Fig. 4b, 4c; Sec. II.D
- **Would settle it:** The fit parameters with uncertainties and correlations versus field, residuals, and a fit of an alternative model (normal granular Coulomb blockade) to the same curves.

### E-02: Field weakens J and suppresses G_A, restoring E_C*

**Claim (verbatim).** "Magnetic field therefore drives the SIT … through two cooperative effects: it weakens the coherent inter-puddle coupling … and, at the same time, suppresses the Andreev dissipative protection … thereby restoring … and enhancing quantum phase fluctuations." (Sec. II.D, p. 8; Fig. 4a)

**Internal evidence.** Neither the field dependence of J_ij nor that of G_A is shown in the main text; the statement is 'therefore' from a picture. The renormalisation E_C* = E_C exp(-pi G_A/4) appears only as an equation in the Fig. 4 caption and text.

**Literature.** Feigel'man and Larkin [C-009, arXiv cond-mat/9803006, full text]: for an array of superconducting islands on a dirty metal film with dissipative action governed by the Andreev conductance G_A, the correlation time t_c of the single-island phase correlator is exponentially long in G_A (t_c proportional to exp(G_A/2) in the paper's normalisation), and the effective charging energy is exponentially suppressed; the transition studied there is superconductor to normal metal. I did not verify the pi/4 coefficient in the exponent, which depends on how G_A is normalised, and I did not find it in [71].

**Alternatives.** A field-dependent normal-state conductance with an interaction-induced zero-bias anomaly could be fitted by choosing G_A(B) and J(B) freely.

**Standard practice.** P-44, P-47: the free functions J(B), G_A(B), C*(B) should be shown with uncertainties and tested for uniqueness.

**Strongest reading.** The mechanism is a proposal; the evidence for the specific field dependence of J and G_A is in the Supplement.

- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Low
- **Basis:** paper: Sec. II.D cites SM fitting procedure [47]; supplement not supplied
- **Would settle it:** The fitted J(B), G_A(B), E_C*(B) and C*(B) with uncertainties.

### E-03: Qualitative agreement of simulation with data

**Check.** Fig. 4b and 4c show the same sequence: a dip at 0.2-0.3 T, a flat region near 0.32 T and a growing zero-bias peak from 0.4 T to 1 T, with the peak height at 1 T about 20 kOhm in both. Differences: the theory peak is sharper and the shape of the dip differs. The statement is limited to 'qualitative' and is fair on that basis; it does not say the model is tested.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### E-04: 'Powerful evidence' for phase-fluctuation-driven SIT

**Check.** The evidence is a qualitative fit of a model with several free channels (E-01) to a nonlinear feature that normal-electron Coulomb models also produce (D-03). No alternative is fitted and no independent measurement supports the mechanism. 'Powerful' is not earned by the evidence shown.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-01
- **Basis:** paper: Sec. II.D, Fig. 3, Fig. 4; C-004; C-008
- **Would settle it:** Fit of the alternative model to the same data and a parameter-free prediction tested against a new measurement.

### E-05: Emergent puddle network, not a granular film

**Check.** The picture of puddles 'embedded in a conducting background' is introduced to carry the model; no local probe shows puddles. It also sits in tension with 'clean': a network of puddles with a conducting background is an inhomogeneous system, which the paper does not quantify (A-01, F-02). Mahapatra et al. [C-002] attribute a similar inhomogeneity to moire disorder in twisted trilayer graphene. As written, an assertion.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II.D (no imaging or local probe); C-002
- **Would settle it:** A local probe (scanning SQUID, STM or nano-SQUID-on-tip imaging) or a twist-angle map showing the puddle scale.

### E-06: Zeeman coupling as a route to phase fluctuations

**Claim (verbatim).** "for in-plane fields, the Zeeman effect provides a different microscopic route to the same low-energy outcome." (Sec. II.D, p. 8; also Sec. II.C, p. 7)

**Internal evidence.** In a spin-singlet superconductor a Zeeman field depairs electrons, the textbook fermionic route that the introduction contrasts with the bosonic one. The paper does not explain why Zeeman coupling would suppress phase coherence while leaving the local pairing intact. As a size check, the weak-coupling Pauli limit is about 1.86 T per kelvin of Tc (recalled textbook value, not opened here), giving ~2.2 T for Tc ~ 1.2 K; the in-plane insulating onset is 4.6 T, roughly twice that, so the transition is above the Pauli estimate and a simple Zeeman picture is not obviously right either.

**Literature.** Mahapatra et al. [C-002, full text]: for in-plane field 'quantum fluctuations are expected to be dominated by the Zeeman effect. However, the strong violation of the Pauli limit observed in TTG devices ... suggests the possibility of a spin-triplet pairing configuration, in which the Zeeman effect would not play a significant role' and offer an alternative (Josephson islands). Ref. [17] (Cao et al.) is the Pauli-limit violation paper (record checked only).

**Alternatives.** Orbital effects of the finite layer thickness, interlayer tunnelling suppression, or Zeeman pair breaking (fermionic) all produce a field-driven transition.

**Standard practice.** P-11: a value (4.6 T) set against an established limit (the Pauli limit) should be discussed; the paper does not.

**Strongest reading.** An in-plane field drives a transition at ~4.6 T. The role of Zeeman coupling and its relation to phase fluctuations is not shown.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-06
- **Basis:** paper: Sec. II.C-II.D; recomputation 1.86 x 1.2 = 2.2 T; C-002
- **Would settle it:** Angle-dependent field series separating Zeeman from orbital coupling, and a comparison of Bc_par with the Pauli estimate.

### E-07: Local pairs survive above Bc

**Claim (verbatim).** "Above the critical field, local pairs survive but lose global coherence, and their transport is governed by Coulomb-renormalized tunneling and low-energy suppression." (Conclusions, p. 9; Sec. II.D)

**Internal evidence.** Survival of pairs in the insulating state is the defining feature of a Bose insulator. The offered evidence is four transport features that are each non-specific (small Hall resistance; a logarithm; a zero-bias peak; equal resistance at large bias) and each has a fermionic or heating explanation (C-09, C-12, D-03, D-09). No measurement addresses the charge or the pairing of the carriers in the insulating state.

**Literature.** Sacepe et al. [C-003]: preformed pairs 'obviously difficult to identify based on transport measurements', identified instead 'from local spectroscopy data'; Mahapatra et al. [C-002] assign a similar insulating state in twisted trilayer graphene to Anderson localisation, 'fundamentally different from the Bose insulators'.

**Alternatives.** An Anderson- or interaction-localised fermionic insulator with a Coulomb-phase zero-bias anomaly (C-12, D-03).

**Standard practice.** P-6, P-53: a measurement that distinguishes an insulator with pairs from one without.

**Strongest reading.** The insulating state is consistent with localised pairs and with interacting fermions. The data shown do not choose.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** C-12, D-03, D-09
- **Basis:** paper: Secs. II.B-II.D, Conclusions; C-002; C-003
- **Would settle it:** A pair-sensitive probe of the insulating state: h/2e flux periodicity in a patterned loop, shot-noise charge, tunnelling spectroscopy or Nernst signal.

## Group E summary

- Verdicts: 1 Supported, 1 Partially Supported, 4 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: E-01, E-06, E-07
- Registry changes made in this phase: none
