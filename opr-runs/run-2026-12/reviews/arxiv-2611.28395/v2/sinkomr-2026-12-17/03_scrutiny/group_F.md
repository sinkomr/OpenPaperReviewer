# Group F: Interpretation, mechanism and title claims

Citation ids used: C-001 Vale et al. 2015 [25]; C-003 Shpyrko et al. 2007 [48]; C-004 Bouchaud and Pitard 2001 [61] (full text read, arXiv cond-mat/0107465); C-009 Dean et al. 2016 [50] (abstract read in Phase 7).

### F-01: slow channel with 3D order, fast channel with 2D XY-like order

**Claim (verbatim).** "A slow relaxation channel (∼ 103 s) predominantly associated with 3D magnetic correlations, whereas a faster channel (∼ 101 s) is likely associated with correlations exhibiting 2D XY -like critical behavior." (Introduction, p. 2; Sec. IV C 1, p. 8; Sec. V, p. 9)

**Internal evidence.** The only support is the change of the fast fraction across Q1 to Q3 at 100 K (E-03) with the assumption that these regions are 3D-weighted to 2D-weighted (E-04, not quantified). The paper writes that the assignment "remains highly suggestive rather than definitive" (p. 8), because the timescales "are inherently convoluted by the magnetostructural coupling", yet the Discussion and Conclusions treat the heterogeneity as established ("Such dynamical heterogeneity is consistent with…", p. 9). The 2D channel is resolved only at 100 K, where T/TN is 0.42, so any "critical behaviour" of the 2D component cannot be tested; at 205 K the (1 2 0) g2 curves are at the noise level and at 200 K the ISFs are noisy with fitted exponents uncertain by 0.7 to 1.9 (SM Fig. 6; the paper says the fits are less reliable above 200 K, p. 8). The 2D XY-like character of the narrow component is itself only partly supported (B-06), and an extrinsic origin of that component is not excluded (B-04, B-11). The 3D label for the slow channel rests on the same overlapping ROIs.

**Literature.** The abstract of [50] (C-009, read in Phase 7) reports recovery of 2D correlations in a few picoseconds and of 3D order in a few hundred picoseconds after photo-excitation, a different regime from an equilibrium series of 1800 s. C-001 attributes a sharp central component near TN to defects.

**Alternatives.** (a) Two populations that are not 2D and 3D, such as crystal blocks with different pinning, or a region with defects; (b) a drift or vibration contribution that varies across the detector; Neither is tested.

**Standard practice.** Show a quantitative mapping between component fractions and channel amplitudes, a second crystal, and a stability control (P-6, P-8, P-27).

**Strongest reading.** At 100 K the ISF has a fast and a slow component whose weights change across the (1 2 0) peak in the direction expected if Pk1 contributes more to the fast one; the identification of the channels with 2D XY-like and 3D correlations is suggestive.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-04, E-08
- **Basis:** paper: Fig. 1g; Fig. 4c to 4g; p. 8 ("highly suggestive rather than definitive"); p. 9; SM Fig. 6
- **Would settle it:** the Pk1 and Pk2 intensity fractions in each ROI against the fast amplitudes, repeated on a second crystal with a stability control.
- **Summary:** a qualitative trend across overlapping regions at one temperature, stated as a result in the Conclusions.

### F-02: slow-jammed fluctuations from domain-wall rearrangements in a coupled pseudospin-octahedral network

**Claim (verbatim).** "The observed dynamics shows slow-jammed fluctuations possible originating from discrete domain-wall rearrangements within the coupled pseudospin-octahedral network" (Conclusions, p. 10)

**Internal evidence.** The measurements are speckle at two magnetic reflections; no structural dynamics is measured (F-08), so the "octahedral network" part has no observable. Domain-wall rearrangements are not imaged. Elastic dipole models (C-004) predict a rate scaling with Q and a specific exponent; neither is tested (Q span of a few 10^-3 Å^-1), and the data have γ = 1.7 to 2.1, above 1.5 (F-05). The wording "possible" marks it as speculation, but it is carried into the Conclusions as a finding about "coupled" dynamics.

**Literature.** C-003 argues elastically coupled blocks of spins from the compressed exponent in Cr, with a stability control; C-004 is a model of force dipoles in a gel.

**Alternatives.** Drift and vibration (E-08); thermally activated domain-wall motion without lattice involvement.

**Standard practice.** An observable of the lattice dynamics, or a Q-dependence of the rate (P-12, P-30).

**Strongest reading.** The ISFs are compressed; a domain-wall origin is a hypothesis.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** E-08
- **Basis:** paper: Conclusions p. 10; Fig. 4; Sec. II p. 2; C-003; C-004
- **Would settle it:** the rate against Q over a wide range, and a structural (charge) reflection under the same conditions.
- **Summary:** no observable for the lattice dynamics or for domain walls.
- **Phase 7 note:** severity lowered from Major to Minor (see 07_verification.md, section 5): the sentence is already hedged ("possible"), so after a caveat that no lattice or domain-wall observable was measured every conclusion stands as written.

### F-03: Eq. (4) as "a rigorous theoretical foundation"

**Claim (verbatim).** "This formalism provides a rigorous theoretical foundation for interpreting the dynamics resolved via steady-state XPCS measurements" (Sec. V, p. 9)

**Internal evidence.** Eq. (4) (SM Sec. III) is the first-order cross-correlation of pseudospin and structural-coordinate fluctuations, obtained by multiplying two unspecified response functions with a scalar coupling g. SM Eq. (28) agrees with Eq. (4). The XPCS observable is the time correlation of the speckle intensity from the magnetic Bragg amplitude at Q, which is not the spin-lattice cross-correlation; no step connects them. Eq. (4) contains no decay time or exponent, the response functions are not modelled, no value of g or of χ is estimated, and nothing is compared with τF or γ. "Mapping the relative weight of competing structural and magnetic modes" would need a structural signal, absent here (F-08). The derivation is a standard linear-response step; the claim of foundation for the interpretation is not supported by it.

**Literature.** [56] (Kubo) and [57] (a textbook) are the general sources; their record checks match; the application is not in them.

**Alternatives.** Not applicable.

**Standard practice.** A theory offered as support should predict a measured quantity (P-8, P-12).

**Strongest reading.** Eq. (4) is a valid first-order expression for a cross-correlation that is not measured here.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eq. (4); p. 9; SM Sec. III
- **Would settle it:** a calculation of the ISF, or of τF and γ, from Eq. (4) with parameters from independent data.
- **Summary:** a generic expression with no connection to the measured speckle correlations.

### F-04: the uncoupled limit gives γ = 1

**Claim (verbatim).** "In the uncoupled limit (g = 0), the subsystems fluctuate independently via classical thermodynamics, mathematically restricting the decay profile to the classical Brownian/Debye limit (γ = 1)" (Sec. V, p. 9)

**Internal evidence.** Neither the main text nor SM Sec. III derives a decay profile; Eq. (4) has no γ. The next clause of the same sentence says independent parallel pathways give γ < 1, so uncoupled subsystems do not "mathematically" give γ = 1. Moreover, steady drift of uncoupled objects gives a Gaussian (γ = 2), which the paper does not consider. The argument that g > 0 produces compressed exponents is asserted, not derived.

**Literature.** [56] and [58] were not opened for this; the claim is not in the sources as an equation.

**Alternatives.** Not applicable.

**Standard practice.** Derive the relation between g and γ or drop it.

**Strongest reading.** γ = 1 is the single-Debye limit; the relation between g and γ is not derived.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** F-03
- **Basis:** paper: p. 9; SM Sec. III
- **Would settle it:** a derivation of the ISF shape with and without coupling.
- **Summary:** asserted as mathematics; not derived, and contradicted by its own next clause.

### F-05: the Cipelletti-Bouchaud model forces γ > 1 with γ ≈ 1.5

**Claim (verbatim).** "the collective, ballistic-like relaxation and dissipation of internal structural stresses across the heterogeneous domain network mathematically force the system into a compressed exponential profile (γ > 1) with the characteristic signature of γ ≈ 1.5 for strongly cooperative dynamics" (Sec. V, p. 9)

**Internal evidence.** The measured γ are 1.27 to 2.45, mean 1.8, with the (3 2 4̄) values at 1.7 to 2.1; they exceed 1.5 and the paper does not discuss this.

**Literature.** C-004 (Bouchaud and Pitard, force dipoles in an elastic medium): "the logarithm of the structure factor behaves as (qτ)^(3/2)" at early times, "(qτ)^(5/4)" at intermediate times, and at long times a behaviour "q^(3/2) τ", i.e. an exponential (γ = 1). So 1.5 is the early-time value, an exponent of 1.25 follows, and the late-time limit is simple exponential; the model does not force γ > 1 at all times. C-003 reports "approximately 1.5" at low temperature in Cr. The model is for a soft gel with a specific Q scaling that is not tested.

**Alternatives.** Not applicable (a statement about a model).

**Standard practice.** State the regime of the model and compare with the Q dependence.

**Strongest reading.** In the early-time regime of the force-dipole model the exponent is 3/2; the paper's values are higher and the model's later regimes give lower exponents.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-004; C-003; paper: Fig. 4j
- **Would settle it:** the rate against Q and the exponent in the same time window as the model's regime.
- **Summary:** 3/2 is the model's early-time exponent only; the measured exponents are larger.

### F-06: SOC and local distortions as the possible mechanism

**Claim (verbatim).** "These findings suggest the role of spin-orbit coupling and local structural distortions as the possible mechanism orchestrating such heterogeneous magnetic dynamics." (Abstract)

**Internal evidence.** The paper's evidence for a link is static: rotation and canting are locked (cited work [14, 20, 40]; the rotation anomaly onset near TN, Fig. 3a) and the lattice follows the order-parameter exponent (D-04). No measurement ties the dynamics to either: the dynamics are measured at magnetic reflections only, no lattice dynamics, no variation of SOC, no comparison with an iso-structural reference. The role of local structural distortions is also invoked as a possible origin of the 2D component (B-11). The claim is hedged ("suggest", "possible"); the Conclusions go on to "demonstrate" (F-08) and to say the findings give "a framework for understanding" the dynamics.

**Literature.** C-001 and C-005 support the static locking of spin direction to the rotation.

**Alternatives.** Domain-wall pinning by defects, thermal domain-wall activation, drift; each explains slow dynamics without a lattice-driven mechanism.

**Standard practice.** A dynamic structural observable, or a comparison between samples (P-6, P-8, P-12, P-13).

**Strongest reading.** As a suggestion, the static spin-lattice locking in Sr2IrO4 (earlier work, and the rotation anomaly of Fig. 3a) makes a lattice contribution to the domain dynamics plausible; that the dynamics are orchestrated by it is not tested, and the weaker form is what stands.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-04, F-01, F-02
- **Basis:** paper: Fig. 4; Sec. II; Conclusions p. 10; C-001
- **Would settle it:** XPCS at a structurally allowed reflection (lattice dynamics) at the same temperatures, with the magnetic result.
- **Summary:** plausible from static locking; no measurement of lattice dynamics or test of alternatives.

### F-07: the title

**Claim (verbatim).** "Intertwined Magneto-Structural Criticality Driving Heterogeneous Collective-Pseudospin Dynamics in Sr2 IrO4" (Title)

**Internal evidence.** The title asserts a cause: critical magneto-structural coupling drives heterogeneous collective dynamics. (a) The static critical-like behaviour is at 150 to 245 K and the effective exponents are not shown to be critical (B-07, D-03, D-04). (b) The heterogeneous (two-channel) dynamics are resolved only at 100 K (Fig. 4e to 4g), where the system is at 0.42 TN and far from any critical region. (c) Where the temperature is near the transition (200 to 220 K), the dynamics are measured only for (3 2 4̄), a single channel (Fig. 4h), and the (1 2 0) curves at 200 K (exponents uncertain by 0.7 to 1.9) and 205 K (noise level) are too poorly determined to show a channel structure (SM Fig. 6). (d) No lattice dynamics are measured (F-08). (e) "Collective" rests on γ > 1 (E-08). Heterogeneity at 100 K cannot be the product of criticality at about 240 K on this evidence.

**Literature.** Not applicable.

**Alternatives.** A pinned, heterogeneous domain texture with activated dynamics, independent of the critical region; the title's causal link is untested.

**Standard practice.** A claim of causation between two phenomena needs both measured under the same conditions (P-6, P-8, P-12, P-13).

**Strongest reading.** The paper reports (i) a rotation anomaly that follows an exponent near that of the order parameter, and (ii) slow, compressed-exponential XPCS dynamics with two channels at 100 K and one channel near T3D. A causal connection between them is not shown.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** D-03, D-04, E-11, F-01, F-02
- **Basis:** paper: Fig. 4e to 4h; Fig. 4i; SM Fig. 6; Sec. II p. 2; Conclusions p. 9
- **Would settle it:** the two-channel dynamics measured at several temperatures up to and through TN, with the lattice dynamics at an allowed reflection.
- **Summary:** the heterogeneous dynamics are measured at 0.42 TN, so criticality cannot be shown to drive them.

### F-08: dynamic imprinting of magnetic fluctuations on the lattice

**Claim (verbatim).** "We demonstrate through static and time-resolved measurements that local octahedral distortions are structurally locked to the canting of pseudospins, dynamically imprinting critical magnetic fluctuations onto the lattice framework." (Conclusions, p. 9)

**Internal evidence.** The XPCS series are recorded at (1 2 0) and (3 2 4̄), which have h + k + l odd, so they are forbidden for the body-centred structure and carry magnetic scattering only, at resonance (Sec. II, p. 2; Fig. 4b). A time-resolved structural measurement would need a structurally allowed reflection; none is reported. The powder diffraction (Rietveld, 5 K steps) is static. The "locked" part rests on earlier work ([14], [20], [40]) and on the static rotation anomaly. "Dynamically imprinting critical magnetic fluctuations onto the lattice" therefore has no measurement behind it, although the sentence says it is demonstrated.

**Literature.** C-005 shows the spin direction tracks the rotation in the static structure.

**Alternatives.** Not applicable: the quantity is not measured.

**Standard practice.** Measure the lattice dynamics at an allowed reflection (P-6, P-12, P-14).

**Strongest reading.** The static octahedral rotation changes below TN and the spin canting is locked to it in earlier work; the dynamics of the lattice are not measured.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** D-03, F-02
- **Basis:** paper: Sec. II p. 2; Conclusions p. 9; Fig. 4; Fig. 3
- **Would settle it:** XPCS or time-resolved diffraction at a structurally allowed reflection under the same conditions.
- **Summary:** both XPCS reflections are magnetic; no lattice dynamics is measured.

## Group F summary

- Verdicts: 0 Supported, 3 Partially Supported, 5 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none (final interpretive group)
- Registry changes made in this phase: none
