# Group E: Theory, literature context and the coupled-dynamics claims

Passages re-read before judging: Sec. V, Sec. VI, Eq. 4, SM Sec. III (Eqs. 15-28), Fig. 4(j), Sec. IV.C.1, and the Phase 4 files for [50] (C-007), [48] (C-003) and [61] (C-004).

### E-01: Eq. 4 shows that finite coupling generates correlated fluctuations

**Check.** SM Sec. III derives a cross-correlation between the pseudospin and lattice variables in linear response, with the fluctuation-dissipation theorem for each subsystem and a coupling g; the algebra of Eqs. 15-28 was followed and the cross term is proportional to g times the product of the two susceptibilities, as stated. The sentence claims only that a finite coupling produces a correlation whose frequency dependence is set by the two response functions; that is a property of the equations and it holds.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### E-02: Eq. 4 is a "rigorous theoretical foundation for interpreting" the XPCS dynamics

**Claim (verbatim).** "This formalism provides a rigorous theoretical foundation for interpreting the dynamics resolved via steady-state XPCS measurements" (Sec. V, p. 9)

**Internal evidence.** Eq. 4 is a cross-correlation between two subsystems in linear response. XPCS here measures only the resonant magnetic speckle, so no lattice or cross-correlation observable is measured; the equation is not evaluated with any susceptibility, no predicted g2 or tau is compared with the data, and no value of g is estimated. The linear-response form also presupposes equilibrium and stationarity, which the paper does not test (D-09). **Alternatives.** The measured decay can be described without a lattice term. **Standard practice.** P-8, P-13, P-14: a model is a foundation for interpretation if it makes a prediction that the data can test. **Strongest reading.** A general linear-response statement of how a coupling would correlate two fluctuating subsystems, which the XPCS data neither test nor need.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. 4; SM Sec. III; Fig. 4
- **Would settle it:** a quantitative prediction of the ISF shape or tau from Eq. 4 with independently measured susceptibilities, tested against the data.

### E-03: uncoupled subsystems restrict the decay to gamma = 1

**Claim (verbatim).** "In the uncoupled limit (g = 0), the subsystems fluctuate independently via classical thermodynamics, mathematically restricting the decay profile to the classical Brownian/Debye limit (γ = 1) [56], whereas independent parallel relaxation pathways yield a stretched-exponential line shape (γ < 1) [58]." (Sec. V, p. 9)

**Internal evidence.** Eq. 4 contains no information on the shape of a relaxation function. Independence of two subsystems does not fix the time dependence of either: the shape is set by each subsystem's own dynamics. A classical system in equilibrium with inertial (ballistic) motion has a Gaussian correlation, gamma = 2, with g = 0 (the ideal-gas intermediate scattering function is the standard case), and critical dynamics gives other forms. The statement that coupling is what lifts gamma above 1 is therefore a premise of the paper, not a derived result, and none of the cited references ([56], [58]; not opened) was shown to contain it. **Alternatives.** Stress-driven or ballistic dynamics in a single subsystem (D-10). **Strongest reading.** For a single overdamped relaxation mode the correlation is exponential and for a distribution of such modes gamma is at most 1; this is not a restriction on all independent classical dynamics.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. 4; SM Sec. III; Sec. V
- **Would settle it:** a derivation in which coupling g, and only g, changes the exponent from 1 to a value above 1, and a check against the data.

### E-04: the Cipelletti-Bouchaud model forces gamma > 1 with gamma of about 1.5

**Claim (verbatim).** "According to the canonical Cipelletti-Bouchaud model for stressed networks, the collective, ballistic-like relaxation and dissipation of internal structural stresses across the heterogeneous domain network mathematically force the system into a compressed exponential profile (γ > 1) with the characteristic signature of γ ≈ 1.5" (Sec. V, p. 9)

**Internal evidence.** The paper's own average, 1.8, and the (3 2 -4) values near 2 are not at 1.5 (E-05, D-04). **Literature.** [61] (C-004, abstract and text) gives a (q tau)^(3/2) form at early times, (q tau)^(5/4) at intermediate times and a q^(3/2) tau scaling at long times for the relaxation of dipolar elastic sources, so the model produces compressed exponentials in a regime and with a family of exponents, not a single "forced" 1.5. The model is for soft matter (gels, foams, glasses), and its use for an antiferromagnet is an analogy; [48] (C-003) reports gamma near 1.5 for Cr below 100 K. Two of the cited sources, [62] and [63], do not resolve to the cited works (Phase 1), and [59], [60], [51] were not opened. **Strongest reading.** A stress-relaxation picture gives compressed exponentials with exponents of about 1.5 in a regime; it does not force them, and the paper's gamma values are not at 1.5.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium

### E-05: average gamma of about 1.8

**Check.** Reading the ten fitted exponents from Fig. 4(j) gives, at 100 K, fast Q1 2.45, fast Q2 1.27, fast Q3 1.33, slow Q1 1.52, slow Q2 1.66, slow Q3 2.15, and for (3 2 -4) 1.946, 1.967, 1.716, 2.090 (SM Fig. 11); the unweighted mean is 1.81, as stated. The mean mixes reflections and temperatures and is unweighted while the 100 K values for fast Q1 and slow Q3 carry error bars of about +/-0.7 and +/-1 (so that gamma is unconstrained for them), a point that bears on the weight of the number, not on its arithmetic.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### E-06: consistent with time-resolved RIXS (faster 2D recovery than 3D)

**Check.** Dean et al. [50] (C-007) report that photoexcited Sr2IrO4 recovers its two-dimensional in-plane correlations within a few picoseconds and its three-dimensional order on a timescale of hundreds of picoseconds; the sentence reports the ordering (2D faster than 3D) correctly. It is a non-equilibrium, pump-probe observation, 12 or more orders of magnitude away from the 10-1000 s of this paper, so the consistency is of ordering only.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### E-07: dynamic landscape "closely aligns" with time-resolved and ultrafast results

**Claim (verbatim).** "This multicomponent and correlated dynamic landscape closely aligns with time-resolved resonant X-ray scattering (trREXS/tr-RIXS), magneto-optical, and ultrafast reflectivity measurements, which resolve a fast electronic recovery alongside a highly bottlenecked spin-lattice equilibration channel near the transition [23, 50, 64]." (Sec. V, p. 9)

**Check.** The cited measurements are pump-probe experiments with picosecond to nanosecond recovery; the XPCS time window here is 1 s to 1800 s in equilibrium and no spin-lattice equilibration is measured. "Closely aligns" has no quantitative content beyond the existence of more than one timescale in each experiment. [50] (C-007) does not describe a spin-lattice bottleneck in the abstract; [23] and [64] were not opened.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High

### E-08: octahedral distortions "structurally locked" to canting and "dynamically imprinting" critical magnetic fluctuations (headline)

**Claim (verbatim).** "We demonstrate through static and time-resolved measurements that local octahedral distortions are structurally locked to the canting of pseudospins, dynamically imprinting critical magnetic fluctuations onto the lattice framework." (Sec. VI, p. 9)

**Internal evidence.** There are three parts. (1) The structural data are static powder refinements (Fig. 2, Fig. 3); no time-resolved lattice measurement exists in the paper, and the "time-resolved" label can refer only to XPCS, which here records the resonant magnetic speckle at fixed temperature. (2) Locking to the canting is not measured: no canting angle, weak ferromagnetic moment or (0 0 l) intensity is reported; the statement is taken from [14, 20, 40]. (3) "Dynamically imprinting critical magnetic fluctuations onto the lattice" would need either a lattice-sensitive dynamic probe (off-resonant XPCS of a charge Bragg peak, inelastic scattering of phonons) or a test that structural and magnetic dynamics share a time dependence; there is none. The static exponent comparison offers only an overlap in range (C-01, C-07), and the critical slowing down claimed for the magnetic speckle is four points (D-05). The paper therefore contains no measurement of how the lattice moves. **Literature.** [14], [20], [40] establish the static canting-rotation correspondence in earlier work, which the present paper takes as given. **Alternatives.** A magnetic dynamic that is independent of any lattice motion; a static lattice change that follows the thermal average of the order parameter. **Standard practice.** P-6, P-8, P-12, P-13, P-14. **Strongest reading.** The lattice shows a static anomaly near the magnetic transition and the magnetic speckle fluctuates on long timescales; no measurement connects the lattice to those fluctuations.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** none (judged on its own evidence)
- **Basis:** paper: Sec. II; Fig. 2; Fig. 3; Fig. 4; Sec. VI
- **Would settle it:** a lattice-sensitive dynamic measurement (off-resonant XPCS on a charge peak, or inelastic scattering of the octahedral modes) across 200-230 K, and a measured canting angle on the same specimen.

### E-09: spin-orbit coupling and local distortions as the "possible mechanism orchestrating" the dynamics (headline)

**Claim (verbatim).** "These findings suggest the role of spin-orbit coupling and local structural distortions as the possible mechanism orchestrating such heterogeneous magnetic dynamics." (Abstract; title; Sec. VI)

**Internal evidence.** The sentence is hedged ("suggest", "possible"), but the title says "Driving" and the Abstract presents it as the conclusion. No measurement varies or isolates spin-orbit coupling, and no local-structure measurement (a pair distribution function is mentioned in the Methods, but none is shown) is related to the dynamics; the XPCS dynamics were measured at 100 K and 200-220 K and the structure refined at other temperatures on a different specimen. The inputs it depends on are partial: the structural anomaly resembles the magnetic exponents only in range (C-01, C-07), the Q-dependent split of the dynamics rests on an unestablished 2D/3D decomposition (D-11, B-02), and the interpretation of gamma above 1 is not tested against alternatives (D-10). **Literature.** The role of spin-orbit coupling in the physics of Sr2IrO4 is established in earlier work; the claim here is about the origin of a specific dynamic heterogeneity. **Alternatives.** Magnetic domain-wall pinning by defects (the narrow (1 2 0) component is attributed to defect scattering in [25], C-001), sample strain, and beam effects. **Standard practice.** P-8, P-13, P-14. **Strongest reading.** Sr2IrO4 has strong spin-orbit coupling and rotation-canting coupling, and the authors observe a slow, heterogeneous speckle decay and a static lattice anomaly; these data are not linked to the mechanism.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Abstract; Sec. IV.B; Sec. IV.C; Sec. VI
- **Would settle it:** a measurement that tunes the coupling (strain or doping), or a local-structure analysis whose temperature dependence tracks the fluctuation time.

### E-10: slow-jammed fluctuations from discrete domain-wall rearrangements

**Claim (verbatim).** "The observed dynamics shows slow-jammed fluctuations possible originating from discrete domain-wall rearrangements within the coupled pseudospin-octahedral network, rather than the spatially homogeneous, continuous motion characteristic of independent fluctuations." (Sec. VI, p. 10)

**Check.** The only evidence is gamma above 1 (D-10). Discrete rearrangement events would show as intermittency, for example fluctuations of the two-time correlation or of the variance of g2, which are not computed; the intermittency and the "coupled pseudospin-octahedral network" are not measured. The sentence is hedged ("possible"), and the compressed exponent is also expected of drifting or stress-driven motion.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High

## Group E summary

- Verdicts: 3 Supported, 1 Partially Supported, 6 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01 (E-02, E-03); E-08 and E-09 (synthesis); E-05 (none)
- Registry changes made in this phase: none
