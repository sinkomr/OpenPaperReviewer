# Phase 3, Group G: Interpretation of the dynamics and the proposed mechanism

Passages re-read before judging: Sec. IV.C.1-2 (pp. 7-8), Sec. V and V.1-2 (pp. 8-9), Sec. VI (pp. 9-10), Fig. 4, SM Sec. III (Eqs. 15-28) and SM Fig. 6. Sources opened for this group: [50] (C-009), [48] (C-005), [53] (C-006), [61] (C-007), [60] (C-008), [52] (C-022), [25], [14], [13]/[40]. Sources cited here and not opened: [47], [49], [51], [54], [55], [56], [57], [59], [62], [63], [64], [23], [38]; none of them is used for a negative verdict.

### G-01: slow channel is 3D, fast channel is 2D XY-like

**Claim (verbatim).** "A slow relaxation channel (∼ 103 s) predominantly associated with 3D magnetic correlations, whereas a faster channel (∼ 101 s) is likely associated with correlations exhibiting 2D XY -like critical behavior." (Introduction, p. 2; Sec. IV.C.1, p. 8)

**Internal evidence.** In Fig. 4(e-g) the weight of the fast (about 13 s) decay rises from 0.2 to 0.6 and the slow plateau falls from 0.8 to 0.37 from Q1 to Q3, and Fig. 4(c, d) places Q1 on the broad (3D-like) side of the profile and Q3 on the narrow-component side. The composition of each region is not quantified; the profile in Fig. 4(c) shows the broad component also fills the wings. The assignment is to "2D XY-like critical behavior", yet the data are at 100 K (0.4 TN), where nothing is critical. Above 200 K, where the 2D component should dominate (SM Fig. 6), the (1 2 0) g2 is flat within +/-0.004 and the fits are unconstrained, so the assignment cannot be tested where it should be easiest. The paper itself says the assignment "remains highly suggestive rather than definitive", because the times are "convoluted by the magnetostructural coupling".

**Literature.** Dean et al. [50] (C-009): after photoexcitation "the magnetism recovers its two-dimensional (2D) in-plane Néel correlations on a timescale of a few ps, while the three-dimensional (3D) long-range magnetic order restores over a far longer ... timescale of a few hundred ps"; same ordering, non-equilibrium and some thirteen orders of magnitude shorter (see G-02).

**Alternatives.** (1) Different mixtures of domain populations with different local pinning (strained or defect-rich against clean) would give two times independent of dimensionality; [25] (C-001) attributes a sharp component to defects. (2) A fast step from beam or instrument fluctuations whose relative amplitude depends on count rate (F-01). (3) Dependence of baseline and amplitude on the region (B-05).

**Standard practice.** A quantified Pk1/Pk2 composition per region, several temperatures up to TN, and a control from a structural reflection (P-6, P-7, P-11).

**Strongest reading.** At 100 K, toward the side of the (1 2 0) profile where the narrow component is relatively stronger, a decay of about 13 s gains weight and a decay of 10^3 s loses weight; assigning them to 2D XY-like and 3D correlations is a hypothesis.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Introduction, p. 2; Sec. IV.C.1, p. 8; Fig. 4(c-g); C-009
- **Would settle it:** Q-resolved XPCS with quantified Pk1/Pk2 composition of each region and at several temperatures up to TN, plus a structural-peak control.

### G-02: consistent with time-resolved RIXS on Sr2IrO4

**Claim (verbatim).** "This interpretation is consistent with previous time-resolved resonant inelastic X-ray scattering (RIXS) studies on Sr2IrO4, which revealed faster recovery timescales for (2D) in-plane correlations than (3D) long-range magnetic order [50]." (Sec. IV.C.1, p. 8; Sec. V, p. 9 (also [23, 64]))

**Internal evidence.** The only support is the citation.

**Literature.** [50] (C-009) does report faster recovery of 2D in-plane correlations than of 3D order, so the statement about the source is accurate. The experiment is a photo-doped, non-equilibrium recovery lasting picoseconds to hundreds of picoseconds, against the paper's seconds to 10^3 s equilibrium decorrelation; the ordering is the only thing in common. [23] and [64], cited at the end of Sec. V, were not opened.

**Alternatives.** Any system with weaker interlayer than intralayer coupling recovers its 2D correlations first.

**Standard practice.** Say what is compared (ordering, not magnitude) (P-11).

**Strongest reading.** The ordering of 2D faster than 3D agrees with [50]; the time scales and the process do not.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. IV.C.1, p. 8; Sec. V, p. 9; C-009
- **Would settle it:** An equilibrium measurement of recovery or fluctuation times of 2D and 3D correlations on comparable time scales.

### G-03: gamma > 1 means collective relaxation or pinning-induced jamming

**Claim (verbatim).** "A compressed exponential shape (γ > 1) represents collective relaxation or pinning-induced jamming behavior, where local magnetic stress fields or domain boundary constraints yield long-range spatial inhomogeneities [49, 51]." (Sec. IV.C.1, p. 8)

**Internal evidence.** Interpretation only; Fig. 4(j) supplies the gamma values (F-04, F-06), and nothing independent (q-scaling of tau, aging) tests the reading.

**Literature.** Shpyrko et al. [48] (C-005) read their compressed exponent in Cr domains as "elastically coupled dynamics between blocks of spins", similar to collective depinning, so the reading has precedent. [49] and [51] were not opened.

**Alternatives.** Steady drift of the sample, beam or temperature gives a Gaussian decay (gamma = 2); a distribution of velocities gives compressed forms; each is ruled out in published work by a static reference (C-005, C-006) and none is excluded here (F-01).

**Standard practice.** Static reference, q dependence and aging tests before assigning a mechanism (P-6, P-7, P-29, P-31).

**Strongest reading.** Compressed decays are commonly read as stress-driven collective relaxation; here that reading is one candidate among others.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. IV.C.1, p. 8; C-005; C-006
- **Would settle it:** A static-reference measurement and a q-scaling test of tau to separate stress-driven collective relaxation from drift or a velocity distribution.

### G-04: the uncoupled limit g = 0 gives gamma = 1

**Claim (verbatim).** "In the uncoupled limit (g = 0), the subsystems fluctuate independently via classical thermodynamics, mathematically restricting the decay profile to the classical Brownian/Debye limit (γ = 1) [56]" (Sec. V.1, p. 9)

**Internal evidence.** At g = 0 Eq. 4 gives zero cross-correlation; it says nothing about a relaxation function, and SM Sec. III (Eqs. 15-28) contains no such limit. The decay of the uncoupled pseudospin correlator is set by its own susceptibility, which can have any shape; gamma = 1 needs a single relaxation rate. The sentence's second clause (independent parallel pathways give a stretched form, [58]) is the textbook case of independent subsystems with a spread of rates, which is what the first clause says gives gamma = 1.

**Literature.** [56] is Kubo's review of the fluctuation-dissipation theorem; it relates correlations to dissipation and does not fix a line shape (general knowledge; the source was not opened).

**Standard practice.** Derive the relaxation function from the model and show the limit (P-34).

**Strongest reading.** A single exponential relaxation has gamma = 1; that uncoupled subsystems must show it is not derived.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. V.1, p. 9; SM Sec. III
- **Would settle it:** Derive a relaxation function (not a cross-correlator) from the model and show that gamma equals 1 at g = 0.

### G-05: g > 0 gives elastic dipoles and a jammed collective network

**Claim (verbatim).** "Conversely, when g > 0, localized microscopic spin reorientation act as elastic dipoles that generate long-range elastic strain fields, creating a jammed, collective network." (Sec. V.1, p. 9)

**Internal evidence.** Asserted. No strain field, coupling strength or relaxation function is calculated, and no measurement of strain around a reorienting domain wall is shown.

**Literature.** The elastic-dipole picture comes from soft-matter models in which force dipoles appear in a gel on micro-collapse (Bouchaud and Pitard [61], C-007); transferring it to spin reorientations in a crystal needs its own justification (P-12).

**Alternatives.** Domain-wall pinning at defects gives slow collective motion without any spin-lattice coupling.

**Standard practice.** An estimate of the strain field from the measured magnetostriction and a comparison with the pinning scale (P-12, P-34).

**Strongest reading.** An analogy with elastic-dipole models of soft glasses.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. V.1, p. 9
- **Would settle it:** A calculation of the strain field of a spin reorientation and of the resulting gamma, or a measurement that tests it.

### G-06: Eq. 4 as a rigorous theoretical foundation for the XPCS dynamics

**Claim (verbatim).** "This formalism provides a rigorous theoretical foundation for interpreting the dynamics resolved via steady-state XPCS measurements, mapping the relative weight of competing structural and magnetic modes to their temporal evolution via characteristic timescales (τF )." (Sec. V.1, p. 9; Eq. 4; SM Sec. III)

**Internal evidence.** Eq. 4 is the first-order, frequency-domain result for the spin-lattice cross-correlator <dS du>, derived in SM Sec. III by fluctuation-dissipation and linear response; the steps are internally consistent as far as they go. It contains no time-dependent relaxation function, no tau_F, no gamma and no amplitude weights, and the SM ends with a physical interpretation, not a mapping to data. XPCS at a magnetic Bragg peak measures the intensity autocorrelation of the magnetic scattering, that is spin-spin correlations; a cross-correlator with the lattice is not the measured quantity, and to first order in g the spin-spin correlator is unchanged. No fit or comparison with the data is made.

**Literature.** [56] and [57] (a Kubo review and a textbook) were not opened.

**Standard practice.** Show how the model yields the measured quantity and compare (P-12, P-34).

**Strongest reading.** A formally valid first-order expression for a spin-lattice cross-correlator that is not connected to the XPCS observables.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. V.1, p. 9; Eq. 4; SM Sec. III (Eqs. 15-28)
- **Would settle it:** A calculation that starts from Eq. 4 and yields a spin intensity autocorrelation with tau_F and gamma, compared with the data.

### G-07: Cipelletti-Bouchaud model forces compressed relaxation with gamma of about 1.5

**Claim (verbatim).** "According to the canonical Cipelletti-Bouchaud model for stressed networks, the collective, ballistic-like relaxation and dissipation of internal structural stresses across the heterogeneous domain network mathematically force the system into a compressed exponential profile (γ > 1) with the characteristic signature of γ ≈ 1.5 for strongly cooperative dynamics [48, 51, 59–63]." (Sec. V.1, p. 9)

**Internal evidence.** The paper's own average gamma is 1.8, and 1.72-2.09 for (3 2 -4) with printed uncertainties of 0.02-0.03, which is more than 10 quoted standard errors above 1.5; individual (1 2 0) values range from 1.27 to 2.45. No q dependence of tau, which the model requires, is shown.

**Literature.** Bouchaud and Pitard [61] (C-007) find the logarithm of the structure factor varying as (q tau)^(3/2) in an early-time regime, (q tau)^(5/4) in an intermediate regime, and in the asymptotic regime "a pure exponential" with a decay time proportional to q^(-3/2); they add that "an effective exponent somewhat larger than 3/2 can be observed" if tau/tau_q is not very small. Ramos and Cipelletti [60] (C-008) report "ultraslow ballistic motion" with a 1/q relaxation time. 3/2 is therefore a regime-specific result for elastic dipoles in an elastic gel, not a forced outcome of any collective relaxation. [59], [62] and [63] were not opened (the last two failed the Phase 1 record check).

**Alternatives.** Gaussian decay from drift gives 2.

**Standard practice.** Test the q dependence and regime (P-31).

**Strongest reading.** In a specific regime of an elastic-dipole model of gels the exponent is 3/2; the data average 1.8 and the model's other conditions are untested.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. V.1, p. 9; C-005; C-007; C-008
- **Would settle it:** A test of the 1/q scaling of tau that the model predicts, and of gamma against q.

### G-08: spin-orbit coupling and local distortions as the mechanism of the dynamics

**Claim (verbatim).** "These findings suggest the role of spin-orbit coupling and local structural distortions as the possible mechanism orchestrating such heterogeneous magnetic dynamics." (Abstract, p. 1; Sec. V, pp. 8-9; Sec. VI, p. 10)

**Internal evidence.** The evidence is the combination of Fig. 3 (static lattice response; E-03 and E-04 are not established as stated), Fig. 4 (magnetic speckle only) and Eq. 4 (G-06, not connected to the data). No measurement links the dynamics to the lattice or to spin-orbit coupling: no lattice dynamics, no strain, field or pressure dependence, no comparison material with weak spin-orbit coupling. The statement that the times are "convoluted by the magnetostructural coupling" is asserted. The three observed features, compressed shape, two times and a time rising toward T3D, each have ordinary explanations (pinning by defects, drift, critical dynamics) that are not excluded.

**Literature.** Shpyrko et al. [48] (C-005) report compressed, thermally activated domain dynamics (beta about 1.5 below 100 K) in chromium, an itinerant antiferromagnet with weak spin-orbit coupling, so compressed relaxation does not need spin-orbit coupling. [38], cited in the Conclusions for a "highly collective, coupled response", was not opened.

**Alternatives.** Domain-wall pinning by defects and disorder; drift; critical slowing down of the magnetic order itself.

**Standard practice.** An experiment that varies or isolates the proposed cause (P-6, P-7, P-11, P-12). The wording "suggest" and "possible" lowers the burden but not to zero: the sentence names a mechanism that nothing tests.

**Strongest reading.** Static magnetostructural coupling signatures (partly established) and compressed magnetic speckle decays are both reported; a role of spin-orbit coupling or local distortions in those decays is a hypothesis.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Abstract, p. 1; Sec. V, pp. 8-9; Sec. VI, p. 10; Figs. 3-4
- **Would settle it:** A measurement linking the dynamics to the lattice or to SOC: XPCS at a structural peak, strain or pressure dependence of tau, or a weak-SOC isostructural comparison.

### G-09: octahedral distortions locked to canting, imprinting critical fluctuations on the lattice

**Claim (verbatim).** "We demonstrate through static and time-resolved measurements that local octahedral distortions are structurally locked to the canting of pseudospins, dynamically imprinting critical magnetic fluctuations onto the lattice framework." (Sec. VI, p. 9)

**Internal evidence.** The paper's measurements are Fig. 3 (static lattice parameters and angles from powder diffraction) and Fig. 4 (resonant magnetic Bragg speckle). No canting angle is measured, and no structural quantity is measured as a function of time or in a speckle experiment. XPCS in this paper is a steady-state equilibrium measurement, not a time-resolved (pump-probe) one. "Locked to the canting" rests on the literature; "dynamically imprinting critical magnetic fluctuations onto the lattice" has no data behind it.

**Literature.** [14] (C-016) and [13]/[40] (C-017) establish the static locking of canting to the rotation. [38], cited for "highly collective, coupled response", was not opened.

**Alternatives.** The lattice follows slow magnetic fluctuations adiabatically in any magnetoelastic solid, but whether it carries an imprint of the 10^1-10^3 s dynamics was not measured; XPCS at a structural Bragg peak is possible with the same coherent beam and was not reported.

**Standard practice.** To show a dynamical imprint on the lattice, measure the lattice dynamics (P-6, P-7, P-11, P-12).

**Strongest reading.** Octahedral rotation and canting are statically locked (literature); the paper's static data show a rotation change below about 245 K; no lattice fluctuations were measured.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Sec. VI, p. 9; Sec. II, pp. 2-3; Fig. 3; Fig. 4; C-016; C-017
- **Would settle it:** An XPCS or time-resolved measurement of a structural reflection (or lattice dynamics) showing lattice fluctuations following the magnetic ones.

### G-10: compressed relaxation as a widely documented universal signature

**Claim (verbatim).** "A universal signature of such collective relaxation has been widely documented in soft and hard condensed matter systems [47–49, 52–54]." (Sec. IV.C.1, p. 8)

**Internal evidence.** The sentence rests on its six citations.

**Literature.** Shpyrko et al. [48] (C-005) document compressed relaxation (beta about 1.5) in Cr domains and call it "a universal value for dynamics of soft condensed matter systems in a jammed state". Chen et al. [53] (C-006) find the opposite: "the CDW domains are strikingly static, with no evidence of significant fluctuations up to 2 3/4 hours", a null result that is cited as support. Fluerasu et al. [52] (C-022) describe XPCS in laminar flow, where the decay combines diffusion, a shear-induced term proportional to q.v and a Gaussian transit factor: a non-exponential decay from uniform motion, not collective relaxation or jamming. [47], [49] and [54] were not opened.

**Strongest reading.** Compressed relaxation has been reported in several soft and hard condensed matter systems; it is not universal, and one cited source reports a null result.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV.C.1, p. 8; C-005; C-006
- **Would settle it:** A list of the cited systems with the exponents reported, including systems with null or stretched results.

## Group G summary

- Verdicts: 0 Supported, 5 Partially Supported, 5 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: G-08, G-09
- Registry changes made in this phase: G-04 was narrowed to its first clause before the group was judged (the second clause is a textbook statement, now listed as not registered); the registry was regenerated.

