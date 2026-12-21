# Group E: Theory and model arguments

The model arguments of Secs. III and V. SM Secs. II and III were read for the derivations.

### E-01: Landau minimisation gives strain proportional to M squared

**Check.** SM Sec. II minimises over strain and gets epsilon = -lambda M^2/C_EL, so N = -lambda/C_EL, and an effective quartic coefficient (b - lambda^2/C), which I rechecked. This is a standard result for a scalar strain with biquadratic coupling. It does not by itself apply to an octahedral rotation, which is a structural order parameter with its own expansion (see claim C-08).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### E-02: Magnetostriction is highly anisotropic in Sr2IrO4

**Claim (verbatim).** "In Sr2 IrO4 , the tight coupling between the Jeff = 1/2 magnetic moments and the tetragonal lattice symmetry makes this magnetostriction highly anisotropic [27, 30]." (Sec. III, p. 3)

**Internal evidence.** The paper measures zero-field temperature dependences of a and c only, with no field-induced strain and no anisotropy measure. The Landau treatment in Eq. 1 uses a single strain.

**Literature.** The abstract of C-030 reports a giant magnetoelectric effect and magnetic anomalies in single-crystal Sr2IrO4; it does not mention magnetostriction. [30] (Goldenfeld, a book on phase transitions) was not opened. Judgement rests on an abstract and on recollection of the field, so confidence is Low.

**Alternatives.** Not applicable.

**Standard practice.** A cited magnetostriction measurement.

**Strongest reading.** Sr2IrO4 has strongly anisotropic structure and magnetism; anisotropic magnetostriction is plausible and not shown here or in the abstract opened.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-030; paper: Sec. III
- **Would settle it:** Cite or measure field-induced anisotropic strain (as in C-035 for another compound).

### E-03: Eq. 4: linear response gives the cross-correlation

**Check.** SM Sec. III expands the cross-susceptibility to first order in g and gives the structure of Eq. 4, a fluctuation-dissipation prefactor times Im chi_SS and chi_uu. As a formal statement it holds. It contains no model for the two response functions and no estimate of g, so it does not by itself predict any timescale or exponent (see claims E-04 and E-05).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### E-04: Eq. 4 is a rigorous foundation for interpreting the XPCS dynamics

**Claim (verbatim).** "This formalism provides a rigorous theoretical foundation for interpreting the dynamics resolved via steady-state XPCS measurements, mapping the relative weight of competing structural and magnetic modes to their temporal evolution via characteristic timescales" (Sec. V.1, p. 9)

**Internal evidence.** XPCS measures the speckle-intensity autocorrelation g2(tau), from which, for Gaussian speckle, the normalised spin-spin autocorrelation at the chosen Q follows (Siegert relation, g2 - 1 = contrast x |ISF|^2). Eq. 4 is a cross-correlation between a spin density and a displacement at lowest order in g, so it is not the quantity measured; the spin autocorrelation would follow from the spin response with its O(g^2) correction, a step the paper does not take. No response function, coupling value or timescale is calculated or compared with Fig. 4(i,j).

**Literature.** [56] (Kubo) and [57] (a textbook chapter) were not opened; no cited source is claimed to give such a link.

**Alternatives.** Not applicable.

**Standard practice.** A calculation that yields an ISF or at least a predicted timescale and exponent for comparison (P-12, P-14).

**Strongest reading.** Eq. 4 is a formal first-order cross-correlation; it is not shown to bear on the measured ISFs.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. 4; paper: SM Sec. III; paper: Fig. 4
- **Would settle it:** Model the two response functions and compute the predicted ISF or timescale with an estimate of g.

### E-05: g = 0 forces gamma = 1; independent channels give gamma < 1

**Claim (verbatim).** "In the uncoupled limit (g = 0), the subsystems fluctuate independently via classical thermodynamics, mathematically restricting the decay profile to the classical Brownian/Debye limit (γ = 1) [56], whereas independent parallel relaxation pathways yield a stretched-exponential line shape (γ < 1) [58]." (Sec. V.1, p. 9)

**Internal evidence.** Eq. 4 concerns the coupled cross-correlation and says nothing about the form of the uncoupled autocorrelation. A purely magnetic domain system can show gamma > 1 without lattice coupling in principle; the cited gamma = 1.5 systems are controlled by internal stress, not shown to require spin-lattice coupling. The two-channel model of Fig. 4 itself is a parallel sum of two terms with gamma of 1.3-2.45, which the paragraph says should give gamma < 1.

**Literature.** The abstract of C-013 explains a compressed exponent in a spiral antiferromagnet by stress release in a jammed domain-wall network, with no reference to spin-lattice coupling. [56] and [58] were not opened.

**Alternatives.** Domain-wall jamming or internal stress without spin-lattice coupling.

**Standard practice.** A derivation of the uncoupled autocorrelation (P-14).

**Strongest reading.** A purely Debye uncoupled limit is a model assumption, not a result; the argument that gamma > 1 requires g > 0 is not established.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. V.1; paper: Eq. 4; C-013
- **Would settle it:** Derive the uncoupled ISF within the model, or cite a source that does.

### E-06: g > 0 creates elastic dipoles and a jammed collective network

**Claim (verbatim).** "Conversely, when g > 0, localized microscopic spin reorientation act as elastic dipoles that generate long-range elastic strain fields, creating a jammed, collective network." (Sec. V.1, p. 9)

**Internal evidence.** The step from Eq. 4 to dipoles, long-range strain fields and jamming is asserted. The measured strain changes are about 10^-3 or smaller (about 0.0020 A over 1.96 A in Ir-O1, about 1 per mille), and no estimate shows that spin reorientations at the lattice scale produce stresses relevant to domain-wall motion.

**Literature.** C-006 (full text) models random force dipoles in a single elastic medium and obtains 3/2 and 5/4 in different regimes; it does not involve magnetic coupling.

**Alternatives.** Domain-wall pinning by defects, or dipolar fields, without spin-lattice coupling.

**Standard practice.** A calculation or a measured coupling constant (P-12, P-14).

**Strongest reading.** If spin reorientations act as elastic force dipoles, the model of C-006 would predict compressed relaxation; that they do here is not shown.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. V.1; C-006
- **Would settle it:** Estimate g from the measured magnetostriction and test whether the resulting stress scale can drive the observed rates.

### E-07: Cipelletti-Bouchaud model forces gamma about 1.5

**Claim (verbatim).** "According to the canonical Cipelletti-Bouchaud model for stressed networks, the collective, ballistic-like relaxation and dissipation of internal structural stresses across the heterogeneous domain network mathematically force the system into a compressed exponential profile (γ > 1) with the characteristic signature of γ ≈ 1.5 for strongly cooperative dynamics [48, 51, 59–63]." (Sec. V.1, p. 9)

**Internal evidence.** Measured gamma is 1.3-2.45 with mean 1.8 (claim D-08), so 'about 1.5' is not what is observed in most channels. [62] (PRE 66, 011405) resolves in Crossref to a different article (Gotze and Sperl, 'Logarithmic relaxation in glass-forming systems'), and [63] gives the same journal location as [49] (PRL 121, 177601), whose article is by Kukreja et al., not El Shawish et al.

**Literature.** C-006 (full text): gamma = 3/2 at early times, 5/4 at intermediate and linear in q at long times, and 'an effective exponent somewhat larger than 3/2 can be observed'. The abstract of C-027 reports mu about 1.5 for a gel.

**Alternatives.** Not applicable.

**Standard practice.** Correct bibliographic records (P-18).

**Strongest reading.** Relaxation by internal stress in an elastic medium gives compressed exponents with 3/2 as a characteristic value and larger effective values in some regimes.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-006; C-027; C-005; paper: Fig. 4(j)
- **Would settle it:** Correct references [62] and [63].

## Group E summary

- Verdicts: 2 Supported, 1 Partially Supported, 4 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-04, E-06
- Registry changes made in this phase: none
