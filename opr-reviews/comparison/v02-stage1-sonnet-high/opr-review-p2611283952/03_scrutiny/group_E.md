# Group E: Interpretation, theory and mechanism

### E-01: Spin-orbit coupling and local distortions as the mechanism (headline)

**Claim (verbatim).** "These findings suggest the role of spin-orbit coupling and local structural distortions as the possible mechanism orchestrating such heterogeneous magnetic dynamics." (Abstract)

**Internal evidence.** The structural results are averages from Rietveld refinement of ground powder (Sec. IV B), which are quantities of the global structure, not local distortions; no pair-distribution-function analysis is shown. The dynamics are magnetic only, from resonant magnetic Bragg peaks (Sec. IV C). No measurement relates a structural quantity to the speckle dynamics (no structural-peak XPCS, no simultaneous measurement, no dependence of the dynamics on structural parameters). Spin-orbit coupling is not varied. The statement is hedged ("suggest", "possible") but its object is the title's claim that magneto-structural criticality is "driving" the dynamics.

**Literature.** [38] (C-007, abstract only) reports local distortions in Sr2IrO4 from total scattering that strengthen on cooling and are present already at room temperature (above T_N), which, if taken at face value, is a structural effect independent of the magnetic order. Locking of canting to rotation ([18], C-005) is an established static fact and says nothing on dynamics.

**Alternatives.** The magnetic dynamics (if intrinsic, D-01) may arise from the magnetic domain structure and pinning by defects without any structural dynamics; coupling through the static rotation would exist without it dictating the dynamics.

**Standard practice.** A mechanism claim needs a measurement that varies or measures the proposed cause (P-6, P-8, P-12, P-13).

**Strongest reading.** The paper establishes static magnetic and average-structure anomalies and magnetic speckle dynamics on one crystal; that the coupling of pseudospins to local distortions drives the dynamics is a hypothesis.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** E-02
- **Basis:** paper: Sec. IV B (average-structure refinement of powder), Sec. IV C (magnetic peaks only), Sec. VI
- **Would settle it:** time-resolved structural information (for example XPCS at a structural or oxygen-sensitive reflection, or temperature-dependent local-structure analysis of the crystal) correlated with the magnetic speckle dynamics
- **Summary:** No measurement links structural quantities to the speckle dynamics; the mechanism is a hypothesis.

### E-02: Dynamic imprinting of magnetic fluctuations on the lattice (headline)

**Claim (verbatim).** "We demonstrate through static and time-resolved measurements that local octahedral distortions are structurally locked to the canting of pseudospins, dynamically imprinting critical magnetic fluctuations onto the lattice framework." (p. 9)

**Internal evidence.** The static data are structural averages (rotation, bond length, c-axis) that follow a power law with temperature (Fig. 3); the canting is not measured (RXD measures the antiferromagnetic Bragg intensity; the locking is from the literature, C-005). The time-resolved data are XPCS speckle dynamics of the magnetic Bragg peaks (Fig. 4), which carry no information on the lattice. No time-resolved structural measurement appears anywhere. "Local" distortions are not measured. "Dynamically imprinting ... onto the lattice" has no supporting data.

**Literature.** C-005: spin canting tracks the rotation statically. C-007 (abstract) shows local distortions measured with total scattering; the present paper has not done this.

**Alternatives.** Static locking with no dynamic coupling.

**Standard practice.** To demonstrate dynamic coupling, both subsystems must be measured on the same timescale (P-13).

**Strongest reading.** The paper shows static power-law anomalies in the refined rotation and a static locking known from the literature; no measurement shows lattice dynamics.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Sec. VI p. 9; paper: Sec. IV B (static, average structure); paper: Sec. IV C (magnetic peaks only); C-005
- **Would settle it:** a time-resolved structural measurement on the same crystal, for example XPCS at a structural Bragg peak or a measure of the rotation fluctuation
- **Summary:** "Time-resolved measurements" refer to magnetic speckle only; no structural dynamics were measured.

### E-03: Rigorous theoretical foundation from Eq. 4

**Claim (verbatim).** "This formalism provides a rigorous theoretical foundation for interpreting the dynamics resolved via steady-state XPCS measurements," (p. 9)

**Internal evidence.** Eq. 4 is the lowest-order (in g) cross-correlation of pseudospin and structural coordinate in fluctuation-dissipation form. It contains no relaxation time, no line shape and no wave-vector scaling that can be compared with a measured ISF, and no quantity from Eq. 4 is evaluated or compared with a measurement. The derivation is in SM Sec. III (not supplied). The word "rigorous" applies to a generic perturbative statement, not to its use to interpret the data.

**Literature.** Kubo [56] and Coleman [57] are textbook references for linear response, not opened.

**Alternatives.** Not applicable.

**Standard practice.** A theory used to interpret data should give a prediction that is compared with the data (P-14).

**Strongest reading.** Eq. 4 is a general linear-response statement that a pseudospin-lattice coupling produces correlated fluctuations; it does not interpret the XPCS results quantitatively.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. 4, Sec. V 1 p. 9
- **Would settle it:** an ISF line shape or relaxation time computed from the model and compared with Fig. 4
- **Summary:** Eq. 4 predicts no quantity that is compared with the XPCS data.

### E-04: Uncoupled limit gives gamma of 1, parallel pathways gamma below 1

**Claim (verbatim).** "In the uncoupled limit (g = 0), the subsystems fluctuate independently via classical thermodynamics, mathematically restricting the decay profile to the classical Brownian/Debye limit (γ = 1) [56], whereas independent parallel relaxation pathways yield a stretched-exponential line shape (γ < 1) [58]." (p. 9)

**Internal evidence.** Asserted. Eq. 4 is a cross-correlation and does not contain an ISF. Independent (uncoupled) scatterers can give other shapes: for instance independent particles in uniform ballistic motion or drift give a Gaussian decay (gamma of 2) in the ISF, and the paper's own interpretation of gamma above 1 involves a ballistic-like motion (p. 8). The statement that independent parallel pathways yield gamma below 1 is at odds with the paper's own double-stretched-exponential fits, in which two parallel channels each have gamma above 1 (Fig. 4j).

**Literature.** [56] and [58] were not opened; [58] is a model of hierarchically constrained glassy relaxation.

**Alternatives.** Not applicable.

**Standard practice.** A statement that a limit "mathematically restricts" a shape needs a derivation (shown or in the SM; P-14).

**Strongest reading.** The paper asserts a mapping between coupling and line shape that Eq. 4 does not provide and that is not general.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** E-03
- **Basis:** paper: Eq. 4, Sec. V 1 p. 9; paper: Fig. 4j
- **Would settle it:** the derivation of the ISF line shape in both limits (SM Sec. III), and a calculation for a ballistic uncoupled case
- **Summary:** No derivation links coupling to gamma; the stated limits conflict with ballistic uncoupled motion and with the paper's own fits.

### E-05: Coupling g as microscopic mechanism for gamma above 1

**Check.** The statement is hedged ("may contribute"), and relies on E-04. Eq. 4 provides no ISF, and the following sentence in the paper (localised reorientations acting as elastic dipoles) is the model of [61] (C-006) for gels, not a result for Sr2IrO4. No calculation links g to the measured gamma.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** E-04
- **Basis:** paper: Eq. 4; paper: Sec. V 1 p. 9
- **Would settle it:** a model ISF with the stated coupling and its gamma
- **Summary:** Hedged mechanism with no calculation of the line shape.

### E-06: Cipelletti-Bouchaud model forces gamma of about 1.5

**Claim (verbatim).** "According to the canonical Cipelletti-Bouchaud model for stressed networks, the collective, ballistic-like relaxation and dissipation of internal structural stresses across the heterogeneous domain network mathematically force the system into a compressed exponential profile (γ > 1) with the characteristic signature of γ ≈ 1.5 for strongly cooperative dynamics [48, 51, 59–63]." (p. 9)

**Internal evidence.** The measured exponents are 1.3 to 2.4 at 100 K, 1.7 to 2.1 for (3 2 -4), mean 1.8 (p. 9), not 1.5.

**Literature.** [61] (Bouchaud and Pitard, full text, C-006) computes the structure factor of "an elastic medium where force dipoles appear at random in space and in time" and finds "exp(-A (q tau)^(3/2))" only in an early-time regime, (q tau)^(5/4) in an intermediate regime and a simple exponential (q^(3/2) tau) at long time; it is a model of soft glassy gels. [48] (C-003) notes beta of about 1.5 as a value for jammed soft matter. [59] to [60], [62], [63] were not opened; the record of [62] is mismatched and [63] could not be found (see 01 file). So the model gives gamma of 3/2 in one regime of a system with random force dipoles, and does not "mathematically force" a compressed exponential in an antiferromagnetic domain network.

**Alternatives.** Not applicable.

**Standard practice.** Apply a model within its conditions (P-35).

**Strongest reading.** A model for elastic gels with random force dipoles predicts gamma of 3/2 in an early-time regime; it provides a precedent, not a requirement, for compressed exponentials in this magnet, and the observed exponents are mostly not 1.5.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-006; C-003; paper: Fig. 4j, Sec. V 1
- **Would settle it:** state the regime and system of the model and compare the observed gamma with its prediction as a function of q
- **Summary:** The model gives gamma of 3/2 in one regime for gels; it does not force it here.

### E-07: Spatial variation of interlayer coupling produces distinct dynamics

**Check.** The statement is a hypothesis ("may produce") built on the channel assignment of D-05, which is itself suggestive. Nothing shows spatial variation of the interlayer coupling or links it to the two channels. Other explanations (D-05 alternatives) are not excluded.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** D-05
- **Basis:** paper: Sec. V p. 9; paper: Fig. 4c-g
- **Would settle it:** a spatially resolved measurement (scanning microbeam or coherent imaging) of the two components
- **Summary:** Hypothesis resting on an unconfirmed channel assignment.

### E-08: Discrete domain-wall rearrangements

**Check.** The statement is hedged ("possible") and no measurement of domain-wall motion, real-space imaging or structural network is presented; the data are speckle correlations, which are compatible with discrete rearrangements and with other motions (D-01, D-09).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** D-09
- **Basis:** paper: Sec. VI p. 10; paper: Fig. 4
- **Would settle it:** direct imaging of domain-wall motion, or the q dependence and temporal statistics (for example the distribution of decorrelation events) of the speckle series
- **Summary:** Hedged interpretation with no measurement of domain-wall motion.

## Group E summary

- Verdicts: 0 Supported, 1 Partially Supported, 7 Unsupported, 0 Contradicted, 0 Cannot Evaluate (E-06 Partially Supported)
- Claims that other groups depend on: E-01, E-02
- Registry changes made in this phase: none
