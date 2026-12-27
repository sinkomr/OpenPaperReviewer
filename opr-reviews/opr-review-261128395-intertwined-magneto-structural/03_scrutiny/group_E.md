# Group E: Theory, mechanism and conclusions

Re-read: Secs. III, V, VI; SM Secs. II–III; title and abstract.

### E-01: ε = N M² from Landau minimization

**Check.** SM Sec. II minimizes f = a(T − TC)M² + (b/2)M⁴ + λεM² + ½C_EL ε² with respect to ε and obtains ε = −(λ/C_EL)M², the standard lowest-order magnetostriction result. The same derivation gives the mean-field β = 1/2 (SM Eq. 13), which the paper does not use; that bears on how exponents are read (C-08, C-09), not on Eq. 1.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### E-02: Eq. 4, lowest-order spin–lattice cross-correlation

**Check.** SM Sec. III writes χ_Su = g χ⁽⁰⁾_SS χ⁽⁰⁾_uu + O(g²) and inserts it in the fluctuation–dissipation theorem, giving Eq. 4. This is a standard first-order linear-response result (Kubo [56]); the algebra in SM Eqs. 21–28 is consistent. As a statement that finite g produces spin–lattice cross-correlations governed by the bare response functions, it holds.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### E-03: Eq. 4 as foundation and mechanism for compressed relaxation

**Claim (verbatim).** "This formalism provides a rigorous theoretical foundation for interpreting the dynamics resolved via steady-state XPCS measurements ... Furthermore, the coupling parameter g provides a microscopic mechanism for collective relaxation processes that may contribute to the observed compressed-exponential behavior (γ > 1)." (Sec. V.1)

**Internal evidence.** Eq. 4 gives the frequency-domain cross-spectrum ⟨δS δu⟩ in linear response. XPCS of a magnetic Bragg peak measures the autocorrelation of magnetic speckle intensity, |F_SS(q, τ)|², not the spin–lattice cross-correlation. No step connects Eq. 4 to the time-domain lineshape, to γ, or to timescales of 10–10³ s; no response functions are specified, no prediction is computed, and nothing is compared with data. A first-order linear-response expression with generic χ⁽⁰⁾ does not single out compressed decays.

**Literature.** Not needed; the gap is internal.

**Alternatives.** The compressed shapes have the alternatives listed in D-06.

**Standard practice.** A model offered as a mechanism should yield a testable prediction for the measured quantity (here γ, τ or their q- or T-dependence).

**Strongest reading.** Eq. 4 shows that spin–lattice coupling produces cross-correlated fluctuations in principle; it is not connected to the measured decays.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. 4, Sec. V.1, SM Sec. III
- **Would settle it:** a calculation from the model of the magnetic intermediate scattering function with explicit χ⁽⁰⁾ forms, predicting γ and its dependence on g, compared with Fig. 4(j).

### E-04: g = 0 forces γ = 1; parallel pathways give γ < 1

**Claim (verbatim).** "In the uncoupled limit (g = 0), the subsystems fluctuate independently via classical thermodynamics, mathematically restricting the decay profile to the classical Brownian/Debye limit (γ = 1) [56], whereas independent parallel relaxation pathways yield a stretched-exponential line shape (γ < 1) [58]." (Sec. V.1)

**Internal evidence.** Eq. 4 and SM Sec. III say nothing about the lineshape at g = 0. An uncoupled magnetic subsystem can relax non-exponentially (critical dynamics, disorder, pinning), so g = 0 does not "mathematically" imply γ = 1. The paper's own (3 2 4̄) data would then require g > 0 by assumption rather than by test.

**Literature.** The FDT [56] relates correlation and response; it does not fix the response to Debye form. [58] was not opened.

**Alternatives.** Not applicable.

**Standard practice.** Not applicable.

**Strongest reading.** A single Debye relaxation gives γ = 1 and a superposition of independent exponentials gives γ ≤ 1; neither is derived from g = 0.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. V.1, SM Sec. III
- **Would settle it:** a derivation of the g = 0 lineshape from the model.

### E-05: Cipelletti–Bouchaud model gives γ ≈ 1.5

**Claim (verbatim).** "According to the canonical Cipelletti-Bouchaud model for stressed networks, the collective, ballistic-like relaxation and dissipation of internal structural stresses across the heterogeneous domain network mathematically force the system into a compressed exponential profile (γ > 1) with the characteristic signature of γ ≈ 1.5 for strongly cooperative dynamics" (Sec. V.1)

**Internal evidence.** Not applicable (a citation claim). The reference list has record problems in this citation string: [62] and [63] carry volume/page numbers that belong to other papers (Götze & Sperl, PRE 66, 011405; Kukreja et al., PRL 121, 177601, which is also [49]) [C-014, C-015].

**Literature.** Bouchaud & Pitard [61] obtain ln S ∝ (qτ)^{3/2} in an early-time regime and (qτ)^{5/4} in an intermediate regime of a random force-dipole model, with a characteristic q-dependence [C-006]; [48] cites ~1.5 as "a universal value for dynamics of soft condensed matter systems in a jammed state" [C-003]. [59] could not be opened [C-005]. So γ ≈ 1.5 is an established empirical and model value in one regime; "mathematically force" and the application to "the heterogeneous domain network" of a magnet go beyond the sources.

**Alternatives.** Not applicable.

**Standard practice.** P-35.

**Strongest reading.** Stress-dipole models of soft gels predict a 3/2 compressed exponent in one regime, with τ ∝ 1/q, and many systems show γ ≈ 1.5.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-003; C-006; C-014; C-015
- **Would settle it:** corrected references [62] and [63], and the q-dependence test on the present data.

### E-06: Title — magneto-structural criticality driving the dynamics

**Claim (verbatim).** "Intertwined Magneto-Structural Criticality Driving Heterogeneous Collective-Pseudospin Dynamics in Sr2IrO4" (Title)

**Internal evidence.** The paper shows (a) structural parameters that change near the higher magnetic onset (C-06 to C-09, each Partially Supported or weaker) and (b) slow, two-step, compressed magnetic speckle decays at 100 K and 200–220 K (D-02, D-06, Partially Supported). "Driving" asserts that (a) causes (b). No measurement links them: structural data are from powder, dynamics from a crystal; no dynamic quantity is correlated with a structural parameter; the lattice dynamics are not measured (E-09); the theory (Eq. 4) is not connected to the data (E-03). The structural "criticality" sets in at ~243 K, while the XPCS data are at 100 K and 170–220 K, mostly far from that temperature.

**Literature.** Spin–lattice coupling in Sr2IrO4 is established in the literature the paper cites ([20], [45]; not read here); the dynamics link is new and untested.

**Alternatives.** The dynamics could be ordinary domain-wall motion governed by pinning to defects, by magnetic anisotropy, or by instrumental effects (D-06), without a role for structural criticality.

**Standard practice.** P-7, P-8, P-10: a tier-3 causal claim needs a test that would fail if the cause were absent, e.g. dynamics tracking a tuned structural parameter (strain, pressure, Rh doping) or simultaneous lattice-speckle dynamics.

**Strongest reading.** In this batch of Sr2IrO4, a magneto-structural anomaly near 240–245 K coexists with slow, compressed, multi-timescale magnetic speckle dynamics at lower temperatures.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Sec. II (separate specimens); paper: Figs. 3–4; paper: Sec. V, Eq. 4
- **Would settle it:** XPCS of a lattice (charge) Bragg reflection measured simultaneously with the magnetic one, or magnetic XPCS under controlled uniaxial strain.

### E-07: Abstract — spin–orbit coupling and local structural distortions as the possible mechanism

**Claim (verbatim).** "These findings suggest the role of spin-orbit coupling and local structural distortions as the possible mechanism orchestrating such heterogeneous magnetic dynamics." (Abstract)

**Internal evidence.** Spin–orbit coupling is not varied or probed in any measurement. "Local" structural distortions are not measured: the total-scattering data are analysed only by Rietveld refinement (average structure), and no pair-distribution-function analysis is shown (00_extraction Q-19). The "local strain ... interstitial defects" explanation in Sec. IV.A.1 is introduced with "We speculate". The statement is hedged ("suggest", "possible"), but as written it cannot be tested from the data presented.

**Literature.** Not applicable.

**Alternatives.** As in E-06.

**Standard practice.** P-8, P-10, P-23. For a mechanism to be testable it should predict how the dynamics change when the proposed cause changes (e.g. with local distortion measured by PDF, or with Rh/La substitution that changes SOC or rotation).

**Strongest reading.** The authors propose spin–lattice coupling as a hypothesis for the dynamics.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Abstract; Sec. II; Sec. IV.A.1 ("We speculate"); Sec. IV.B
- **Would settle it:** local-structure (PDF) refinements across 150–300 K compared with the temperature dependence of the XPCS times on the same batch.

### E-08: Conclusion — octahedral distortions locked to pseudospin canting

**Claim (verbatim).** "We demonstrate through static and time-resolved measurements that local octahedral distortions are structurally locked to the canting of pseudospins" (Sec. VI)

**Internal evidence.** The paper measures the octahedral rotation (C-06) and the AFM Bragg intensity, not the canting angle; the locking of canting to rotation is taken from the literature ([14], [20], [40], Sec. IV.B.2). What is shown is that the rotation increases below ~243 K, coinciding with the higher magnetic onset (C-09). "Time-resolved measurements" contribute nothing to this claim; XPCS does not measure octahedral distortions. "Local" again refers to average-structure refinement.

**Literature.** That canting tracks rotation in Sr2IrO4 is established elsewhere (cited [20]; not read in this run), so the claim's physics is plausible; it is not demonstrated here.

**Alternatives.** Not applicable.

**Standard practice.** P-9, P-10.

**Strongest reading.** The average octahedral rotation changes below the magnetic onset, consistent with known pseudospin–lattice locking.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(a), Tables I–II, Sec. IV.B.2
- **Would settle it:** a direct measurement of the canting (e.g. weak-ferromagnetic moment or polarization-resolved magnetic scattering) versus θoct on the same sample.

### E-09: Conclusion — dynamically imprinting critical fluctuations onto the lattice

**Claim (verbatim).** "dynamically imprinting critical magnetic fluctuations onto the lattice framework. Mediated by the continuous corner-sharing network of the IrO6 cages, these fluctuations manifest as a highly collective, coupled response [38]." (Sec. VI)

**Internal evidence.** No lattice dynamics are measured: XPCS was performed only on the magnetic reflections (1 2 0) and (3 2 4̄) (Sec. II, Fig. 4); the structural data are static Rietveld refinements at fixed temperatures. Nothing shows magnetic fluctuations transferred to the lattice. The "critical" character of the fluctuations is itself not established (D-10).

**Literature.** [38] (not read) concerns local lattice distortions in Sr2IrO4 by PDF; it cannot supply the dynamics measured in this sample.

**Alternatives.** Not applicable.

**Standard practice.** P-8, P-10: a tier-3 claim about lattice dynamics needs a lattice-dynamics measurement (XPCS of a charge peak, diffuse scattering, inelastic scattering).

**Strongest reading.** Static magneto-structural coupling is seen (E-08); dynamic imprinting is not measured.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Sec. II; Fig. 4; Sec. VI
- **Would settle it:** XPCS or inelastic X-ray measurements of a structural (charge) reflection across 150–250 K.

## Group E summary

- Verdicts: 2 Supported, 2 Partially Supported, 5 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
