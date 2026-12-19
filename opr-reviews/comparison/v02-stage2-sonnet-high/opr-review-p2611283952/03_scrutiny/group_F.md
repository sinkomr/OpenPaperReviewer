# Phase 3: Group F, theory and the reading of the exponents

### F-01: A coupled-subsystem model gives correlated fluctuations set by the response functions

**Check.** SM Sec. III (Eqs. 15-28) derives, to first order in the coupling g, a cross-correlation between the spin and distortion variables, χ_Su = g χ_SS χ_uu, using the fluctuation-dissipation theorem. The steps are internally consistent as read and the result is the standard one for linearly coupled Gaussian fields. The claim is restricted to the statement that cross-correlations are set by the response functions, which the derivation does give. What it does not give is any decay shape, which is treated in F-02 and F-03.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The linear-response result is derived consistently at first order in g and says only what the claim says.

### F-02: The formalism is a rigorous foundation for interpreting steady-state XPCS

**Claim (verbatim).** "This formalism provides a rigorous theoretical foundation for interpreting the dynamics resolved via steady-state XPCS measurements" (Sec. V)

**Internal evidence.** The derivation produces a spin-distortion cross-correlation spectrum, χ_Su. XPCS measures the intensity autocorrelation of magnetic speckle, which is a spin-spin quantity (|F(Q,τ)|² from S-S), and no step connects χ_Su to it, to the speckle contrast or to a relaxation function F(Q,τ). The formalism is linear and Gaussian, with a perturbative coupling, so it cannot yield a non-exponential (compressed) F(Q,τ) from its own content. The word "rigorous" is not supported: no comparison of the model to a measured quantity is made, and no parameter (g, response times) is estimated from the data.

**Literature.** [56] (Kubo, on the fluctuation-dissipation theorem) and [57] (a many-body textbook) are general references on linear response and are not about XPCS. No source is cited that links a coupled-field spectrum to a compressed XPCS decay.

**Alternatives.** The compressed form can be explained without a spin-lattice coupling (stress relaxation in a soft network, drift), so the model is not required by the data.

**Standard practice.** A model offered as the basis for interpreting data is normally tested by a prediction compared with a measurement (P-32). None is made.

**Strongest reading.** A linear-response model for two coupled subsystems is derived in the supplement, with no link to the measured XPCS quantity.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** F-01
- **Basis:** paper: Sec. V, Eq. 4, SM Sec. III
- **Would settle it:** A derivation of the spin-spin decay F(Q,τ), including its shape, with a fit of g to the data.
- **Summary:** The model gives a spin-distortion cross-spectrum, not the XPCS spin-spin decay, so "rigorous theoretical foundation" is not shown.

### F-03: With no coupling the decay must be exponential, with parallel pathways stretched

**Claim (verbatim).** "In the uncoupled limit (g = 0), the subsystems fluctuate independently via classical thermodynamics, mathematically restricting the decay profile to the classical Brownian/Debye limit (γ = 1) [56], whereas independent parallel relaxation pathways yield a stretched-exponential line shape (γ < 1) [58]." (Sec. V)

**Internal evidence.** SM Sec. III derives a cross-correlation at order g and contains no result about decay shape, at g = 0 or otherwise. So "mathematically restricting" is asserted, not derived. It is also not general: independence of two subsystems does not fix the shape of either one's decay, since a single medium with elastic stress relaxation gives γ > 1 with no second subsystem [C-005, C-006]. The statement is used to read γ > 1 as evidence of spin-lattice coupling.

**Literature.** [56] and [58] were not opened. The sources opened for compressed decays [C-005], [C-006] attribute them to stress relaxation in one medium, not to coupling between two subsystems.

**Alternatives.** γ > 1 is produced by a single subsystem with ballistic or elastic relaxation, with no second subsystem present.

**Standard practice.** A necessity claim ("mathematically restricting") needs a derivation (P-32). None is given.

**Strongest reading.** For a single Debye process γ = 1, and for a distribution of rates γ < 1; a compressed decay needs further physics, not necessarily a coupling.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** F-01
- **Basis:** paper: Sec. V, SM Sec. III; C-005; C-006
- **Would settle it:** A derivation of the decay profile for the coupled model at g = 0 and g > 0.
- **Summary:** The decay shape is asserted, not derived, and single-medium stress relaxation gives γ > 1 with no coupling at all.

### F-04: Ballistic stress relaxation forces gamma to about 1.5

**Claim (verbatim).** "the collective, ballistic-like relaxation and dissipation of internal structural stresses across the heterogeneous domain network mathematically force the system into a compressed exponential profile (γ > 1) with the characteristic signature of γ ≈ 1.5 for strongly cooperative dynamics [48, 51, 59–63]." (Sec. V)

**Check.** The sources opened do not say it that way. For an elastic gel with random force dipoles, [C-006] gives log g2 proportional to (qτ)^(3/2) only in an early regime, (qτ)^(5/4) at intermediate times and q^(3/2) τ asymptotically, so 1.5 is regime-dependent and not a forced value. [C-005] reports about 1.5 in an aging laponite gel, read as ballistic motion with τ proportional to 1/q. [C-004] finds a shared exponent near 1.5 in a Cr spin-density wave below 100 K. So 1.5 is a typical experimental value and one theoretical limit, in soft-matter and spin-density-wave systems. The paper's own exponents are 1.7-2.1 (E-10) and an average of 1.8, which are not 1.5. Two of the cited references do not match their records: [62] (Phys. Rev. E 66, 011405) is a paper by Götze and Sperl [C-015] and [63] (Phys. Rev. Lett. 121, 177601) is a paper by Kukreja et al. that the paper cites also as [49] [C-014].

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** F-03
- **Basis:** paper: Sec. V, ref. list [62], [63]; C-004; C-005; C-006; C-014; C-015
- **Would settle it:** Corrected references [62] and [63], and a statement of the regime in which 1.5 holds.
- **Summary:** 1.5 is a regime-dependent value, not forced, and two cited references do not match their records.

### F-05: Mean gamma about 1.8

**Check.** The ten γ values in Fig. 4(j) average to 1.81 on recomputation from the plotted points, so the quoted 1.8 is correct. The mean pools different reflections, temperatures and channels with errors up to 0.6, so it is a summary of the figure and not a physical quantity.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The mean recomputed from the points in Fig. 4(j) is 1.81.

### F-06: The dynamics align with time-resolved and ultrafast measurements

**Check.** Only [50] was opened [C-003]; it supports the ordering of 2D before 3D recovery (E-13). [23] and [64] were not opened. The cited methods probe photo-excited recovery at picosecond to nanosecond times, while the paper's decays run from 10 s to above 1000 s, and "closely aligns" is no more than a shared qualitative picture of multi-component dynamics. No quantitative comparison is made.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** E-04
- **Basis:** paper: Sec. V; C-003
- **Would settle it:** A statement limiting the comparison to the ordering of timescales.
- **Summary:** The comparison holds for the order of two timescales in one source, over about thirteen orders of magnitude in time.

## Group F summary

- Verdicts: 2 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-02 (G-01), F-03 (G-02)
- Registry changes made in this phase: none
