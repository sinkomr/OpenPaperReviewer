# Group E: Theory, mechanism and overall conclusions

### E-01: Timescales "convoluted by the magnetostructural coupling"

**Claim (verbatim).** "because the fluctuation timescales in our XPCS measurements are inherently convoluted by the magnetostructural coupling at the probed lengthscales" (Sec. IV.C.1)

**Internal evidence.** Stated as a fact, with no data. The XPCS probes the magnetic speckle of resonant Bragg peaks; no structural speckle, structural time series or measurement that distinguishes a lattice contribution to the decorrelation is shown. The same sentence goes on to concede that assigning the channels to correlation dimensionalities is "highly suggestive rather than definitive".

**Literature.** None cited.

**Alternatives.** Purely magnetic domain-wall motion with pinning by defects; extrinsic instrument or beam effects.

**Standard practice.** A statement that lattice fluctuations contribute to a measured decay would be tested with a lattice-sensitive probe or by comparing a magnetic and a charge Bragg peak under the same conditions (P-6, P-8).

**Strongest reading.** The authors suppose that a lattice contribution exists; no data bear on it.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. IV.C.1, Sec. II (resonant magnetic XPCS only)
- **Would settle it:** XPCS on a charge Bragg peak and a magnetic peak at the same conditions, or time-resolved structural data.

### E-02: A "rigorous theoretical foundation" for the XPCS dynamics

**Claim (verbatim).** "This formalism provides a rigorous theoretical foundation for interpreting the dynamics resolved via steady-state XPCS measurements, mapping the relative weight of competing structural and magnetic modes to their temporal evolution via characteristic timescales (τF )." (Sec. V.1)

**Internal evidence.** Eq. 4 (SM Eqs. 15-28) gives the pseudospin-lattice cross-correlation spectrum to first order in the coupling g as a product of the bare response functions of the two subsystems. The response functions are not specified, the coupling is a scalar between a pseudospin density and one structural coordinate, and the derivation ends at that general expression: it does not produce a relaxation function, an exponent, a timescale tau_F, or a weight of any mode. The measured quantity is the autocorrelation of the intensity of a magnetic Bragg speckle (a spin-spin quantity), not the spin-lattice cross-correlation. SM Sec. III itself states that "The precise prefactor and the ordering of the operators depend on the definitions".

**Literature.** [56] (Kubo, 1966) is the source of the fluctuation-dissipation relation (record check only); [57] is a textbook.

**Alternatives.** The derivation is a generic linear-response identity that holds for any weakly coupled pair of fields.

**Standard practice.** A model used to interpret a relaxation shape normally predicts that shape (or a timescale) from stated inputs, and is compared with data (P-8).

**Strongest reading.** Eq. 4 is a correct generic perturbative statement about spin-lattice cross-correlation to first order in g; it is not connected to the measured ISFs by any step shown.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. V.1, Eq. 4, SM Sec. III (Eqs. 15-28), Sec. IV.C (measured quantity)
- **Would settle it:** a calculation of the ISF, or of tau_F and gamma, from the model with stated inputs, compared with Fig. 4.

### E-03: The uncoupled limit forces gamma = 1

**Claim (verbatim).** "In the uncoupled limit (g = 0), the subsystems fluctuate independently via classical thermodynamics, mathematically restricting the decay profile to the classical Brownian/Debye limit (γ = 1) [56]" (Sec. V.1)

**Internal evidence.** No derivation is given in the paper or the SM. Eq. 4 contains no line shape. For g = 0 the cross-correlation vanishes; the autocorrelation of each subsystem is whatever its bare response function is, and nothing in Kubo's relation fixes that to a single exponential. The statement is asserted.

**Literature.** [56] is cited; the FDT relates correlation to dissipation and does not restrict a line shape. The compressed-relaxation model the paper itself cites arises from elastic stress relaxation of a medium with random force dipoles [C-005], with no spin-lattice coupling constant g in it.

**Alternatives.** Any bare response with gamma different from 1 (for example ballistic or glassy dynamics).

**Standard practice.** As E-02.

**Strongest reading.** If the bare relaxations are single-exponential, then they give gamma = 1; nothing shows that they are.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-02
- **Basis:** paper: Sec. V.1, SM Sec. III (no line-shape derivation); C-004; C-005
- **Would settle it:** a derivation showing the line shape for g = 0 and g > 0 from stated response functions.

### E-04: g > 0 creates elastic dipoles and a jammed network

**Claim (verbatim).** "Conversely, when g > 0, localized microscopic spin reorientation act as elastic dipoles that generate long-range elastic strain fields, creating a jammed, collective network." (Sec. V.1)

**Internal evidence.** Asserted. The first-order coupling of Eq. 4 contains no elastic Green function, no dipole density and no stress statistics. The statement describes the Bouchaud-Pitard picture (random force dipoles in an elastic medium) in magnetic language without carrying out the calculation for this system.

**Literature.** [C-005] (opened) computes the dynamical structure factor of an elastic medium with randomly occurring force dipoles from "micro-collapses"; it does not involve spin-lattice coupling.

**Alternatives.** Compressed relaxation from other stress-driven processes, or from drift (D-05).

**Standard practice.** As E-02.

**Strongest reading.** A qualitative analogy with stress-driven relaxation in soft matter.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-02
- **Basis:** paper: Sec. V.1, SM Sec. III; C-005
- **Would settle it:** an estimate of the force-dipole strength from the measured magnetoelastic coupling and its consequence for tau_F.

### E-05: "Canonical Cipelletti-Bouchaud" model forces gamma about 1.5

**Claim (verbatim).** "According to the canonical Cipelletti-Bouchaud model for stressed networks, the collective, ballistic-like relaxation and dissipation of internal structural stresses across the heterogeneous domain network mathematically force the system into a compressed exponential profile (γ > 1) with the characteristic signature of γ ≈ 1.5 for strongly cooperative dynamics [48, 51, 59–63]." (Sec. V.1)

**Internal evidence.** The paper's own exponents are 1.3-2.4 at 100 K and 1.7-2.1 for the (3 2 4̄) (mean 1.8), not 1.5; no comparison of shape with the model is made.

**Literature.** [C-005] (opened) predicts, for a medium with randomly occurring force dipoles, "(qτ)^(3/2)" at early times (gamma = 3/2), "(qτ)^(5/4)" at intermediate times and a pure exponential ("q^(3/2) τ") at long times; it concerns soft glassy gels, with a wave-vector dependence. [C-004] (opened) found gamma about 1.5 for domain fluctuations in Cr and cites it as a universal jammed-soft-matter value. The model therefore gives 1.5 or 1.25 in specific regimes and does not "force" a general compressed shape; values near 2 are not predicted. [59] and the other cited works were not opened.

**Alternatives.** Other processes giving gamma = 2 (drift).

**Standard practice.** A model comparison states the predicted exponent, its regime and q-dependence and checks them against the data (P-32).

**Strongest reading.** A stress-relaxation model for soft glassy systems produces compressed relaxation with gamma = 1.5 in a regime; whether Sr2IrO4 domain motion belongs to it is not shown and the observed exponents depart from it.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. IV.C, Fig. 4j, SM Fig. 11; C-004; C-005
- **Would settle it:** the q-dependence of tau_F (predicted linear or q^(3/2)-type) measured on one process.

### E-06: Slow-jammed fluctuations from discrete domain-wall rearrangements

**Claim (verbatim).** "The observed dynamics shows slow-jammed fluctuations possible originating from discrete domain-wall rearrangements within the coupled pseudospin-octahedral network, rather than the spatially homogeneous, continuous motion characteristic of independent fluctuations." (Sec. VI)

**Internal evidence.** No measurement distinguishes discrete rearrangements from continuous motion (for example two-time correlations, the distribution of decorrelation events, or the q-dependence). The hedge "possible" is in the text. No domain imaging is shown and the structural network is not measured dynamically.

**Literature.** [C-004] (opened) interprets compressed shapes as "elastically coupled dynamics between blocks of spins", an interpretation and not a test.

**Alternatives.** Drift, beam effects (D-05), continuous elastic relaxation.

**Standard practice.** Dynamical heterogeneity is established with two-time correlations or higher-order correlation functions (P-8, P-12).

**Strongest reading.** The compressed ISF is compatible with a stress-relaxation picture; no data discriminate discrete from continuous motion.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-05
- **Basis:** paper: Sec. VI, Sec. IV.C (only ISF shown)
- **Would settle it:** two-time correlation or dynamical-susceptibility analysis of the same speckle series.

### E-07: Distortions locked to canting, "dynamically imprinting" magnetic fluctuations on the lattice

**Claim (verbatim).** "We demonstrate through static and time-resolved measurements that local octahedral distortions are structurally locked to the canting of pseudospins, dynamically imprinting critical magnetic fluctuations onto the lattice framework." (Sec. VI)

**Internal evidence.** The "static" evidence is the refined rotation against temperature (Fig. 3a; partially supported, C-04, C-08). The canting angle is not measured here; the locking comes from the literature. The "time-resolved" evidence is the XPCS of magnetic Bragg speckle (Fig. 4). No time-resolved measurement of the lattice, octahedra or any structural quantity is presented, no structural speckle, and no analysis of local (pair-distribution-function) structure, although the word "local" is used. The measurements are in different samples (crystal and powder) and at different times; no experiment correlates a structural fluctuation with a magnetic one.

**Literature.** [C-006] (opened) states that the single-crystal neutron diffraction "proves the rigid coupling of the spin canting with the rotation of the IrO6 octahedra" for the average structure. [C-007] (abstract only) reports local distortions in the paramagnetic phase from total scattering, i.e. that local structure is richer than the average one the present Rietveld analysis tests.

**Alternatives.** The lattice simply follows the magnetic order, with the dynamics determined by magnetic domain walls and defects.

**Standard practice.** "Dynamical imprinting on the lattice" would need a time- or energy-resolved structural probe (for example XPCS on a structural peak, inelastic scattering, or an ultrafast diffraction experiment) (P-6, P-13).

**Strongest reading.** The rotation (average structure) is locked to the in-plane canting by symmetry [C-006]; the refined rotation of this sample changes on cooling through TN; the magnetic speckle shows slow compressed decays. Nothing demonstrates the lattice response to magnetic fluctuations in time.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** C-09, D-03
- **Basis:** paper: Sec. II (XPCS of resonant magnetic reflections; powder diffraction separately), Sec. IV.B, IV.C, Sec. VI; C-006
- **Would settle it:** XPCS or another time-resolved measurement on a structural quantity, in the same sample and conditions, correlated with the magnetic decay.

### E-08: Magneto-structural criticality "driving" the dynamics (title)

**Claim (verbatim).** "Intertwined Magneto-Structural Criticality Driving Heterogeneous Collective-Pseudospin Dynamics" (Title)

**Internal evidence.** Two measured sets exist: (i) static magnetic and structural order-parameter-like quantities against temperature (Groups B, C), and (ii) magnetic XPCS decays (Group D). The paper does not connect them: no measurement varies the structural criticality while observing the dynamics, no structural dynamics are measured, and the dynamics are measured far from TN for the (1 2 0) (100 K) and 5-25 K below T3D for the (3 2 4̄). The paper's own picture is that the lattice distortion "inherits" the magnetic criticality (C-09), so the structure is slaved to the magnetism, which makes "structural criticality" a consequence and not an independent driver. "Heterogeneous" rests on D-02/D-03 (partially supported) and "criticality" in the XPCS on D-08 (partially supported).

**Literature.** None establishes the claim.

**Alternatives.** Magnetic domain-wall dynamics set by interlayer coupling and defects (the authors' own Sec. V explanation), with lattice following; instrument or beam effects (D-05).

**Standard practice.** A causal claim of this kind needs an intervention or a comparison in which the driver is absent (P-6, P-8, P-12, P-14).

**Strongest reading.** In Sr2IrO4 the average structural distortions change near the Neel temperature (to be confirmed), and the magnetic speckle shows slow heterogeneous compressed decays. A causal relation between the two has not been investigated.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** E-07
- **Basis:** paper: Title, Sec. IV.B-IV.C (separate datasets), Sec. V, Sec. VI
- **Would settle it:** a measurement that tests a structural role in the dynamics, for example XPCS on a charge peak, comparison with a compound with weaker rotation or magnetoelastic coupling, or strain tuning.

### E-09: Spin-orbit coupling and local distortions as the mechanism

**Claim (verbatim).** "These findings suggest the role of spin-orbit coupling and local structural distortions as the possible mechanism orchestrating such heterogeneous magnetic dynamics." (Abstract)

**Internal evidence.** The sentence is hedged ("suggest", "possible"). No measurement varies spin-orbit coupling, no analysis isolates local distortions, and the mechanism proposed in Sec. V.1 is not calculated (E-02 to E-04). The claim cannot be tested as stated.

**Literature.** [C-007] (abstract only) points to local distortions as important for the electronic ground state, which motivates the idea but does not address dynamics.

**Alternatives.** See E-08.

**Standard practice.** A mechanism proposed as the possible source of dynamics should name a test (P-12).

**Strongest reading.** A speculation consistent with the known role of spin-orbit coupling and rotations in Sr2IrO4; the data do not bear on it. It is hedged in wording, but it is the abstract's statement of the mechanism and no narrower form of it is tested, so under the rubric rule for a headline claim that does not stand the severity is Critical.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** E-08
- **Basis:** paper: Abstract, Sec. V (no test), Sec. VI; C-007
- **Would settle it:** the dynamics measured as a function of a parameter that tunes spin-orbit strength or octahedral rotation.

### E-10: Quasi-2D critical fluctuations driven by XY anisotropy

**Claim (verbatim).** "Pronounced quasi-2D critical fluctuations persist well into the paramagnetic (PM) regime (T > TN), driven by strong XY anisotropy within the Jeff = 1/2 manifold (Fig. 1(e)) [24, 25]." (Introduction)

**Internal evidence.** Citation claim; no data of the paper bear on it.

**Literature.** [C-001] (opened) measures critical scattering to TN + 73 K and concludes that XY anisotropy "establishes the importance of XY anisotropy" in Sr2IrO4: support. [C-002] (opened) finds two-dimensional antiferromagnetic fluctuation with correlation length above 100 lattice spacings at 20 K above TN (support for quasi-2D fluctuations in the paramagnetic regime) but finds "isotropic isospin correlation that is well described by the two-dimensional S = 1/2 quantum Heisenberg model". [C-001] states that its result "contrasts with an earlier study" [24]. So [24] supports the first half and is opposed to "driven by strong XY anisotropy".

**Alternatives.** Not applicable.

**Standard practice.** Cite each source for what it shows.

**Strongest reading.** Quasi-2D critical fluctuations persist above TN [24, 25]; XY anisotropy is the conclusion of [25] only.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001; C-002
- **Would settle it:** citing [25] alone for the XY anisotropy.

### E-11: Novelty statement

**Claim (verbatim).** "its manifestation within equilibrium thermodynamics, highlighting how the resulting structural and magnetic criticality transform the underlying microscopic pseudospin fluctuation landscape to dictate the dynamics of mesoscopic domain boundaries in a spin-orbit Mott insulator, remains unexplored." (Introduction)

**Internal evidence.** None possible: a statement of absence. The related literature cited includes an ultrafast non-equilibrium study [C-003] (a different regime).

**Literature.** A search of the arXiv API for "photon correlation" together with Sr2IrO4 (run in this review) returned only the paper under review. That is not an exhaustive search of the literature and cannot establish absence.

**Alternatives.** Not applicable.

**Standard practice.** A priority claim is supported by a stated search.

**Strongest reading.** No earlier XPCS study of Sr2IrO4 domain dynamics was found in a limited search; a stronger statement cannot be checked from the material available.

- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Introduction; C-003 (non-equilibrium work exists)
- **Would settle it:** a systematic literature search by a specialist.

## Group E summary

- Verdicts: 0 Supported, 2 Partially Supported, 8 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: E-07, E-08
- Registry changes made in this phase: none
