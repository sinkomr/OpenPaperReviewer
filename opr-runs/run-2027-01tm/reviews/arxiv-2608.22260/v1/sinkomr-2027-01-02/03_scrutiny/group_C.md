# Scrutiny, group C: Neutron domains under stress

### C-01: q1 domain suppressed

**Claim (verbatim).** "These results unambiguously indicate that the application of the compressive uniaxial stress along [111] completely suppresses the q1 -domain." (Sec. II C; Fig. 4(a))

**Internal evidence.** Fig. 4(a): a difference peak of about 300 at h = 1.5 (q2) and at most about 45 near h = 0.5 (q1). For equal populations I estimate the q1 peak should be at least comparable (dipole form factor ratio about 1.1, moment-geometry factors 0.57 for q1 and 0.70 for q2 averaged over the allowed m, Lorentz factor favouring smaller angle; tabulated form-factor coefficients recalled, not checked), so q1 is reduced by roughly a factor of 5 or more. A difference feature of about 140 near h = 2.52 is not discussed in the main text, where the region is noisy. There is no zero-stress scan of this crystal in this geometry.

**Alternatives.** Initial imbalance from mounting (acknowledged by the paper, which argues from another study's sample); extinction or absorption specific to the positions.

**Standard practice.** The same scan before loading, on the same mounted crystal (P-7).

**Strongest reading.** Under 30 MPa the q1 population is strongly suppressed relative to q2.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(a)
- **Would settle it:** The same difference scan at zero stress on this crystal, with fitted intensities and upper limits.
- **Summary:** Strong suppression is visible; 'completely' lacks a zero-stress reference and an upper limit.

### C-02: Stress aligns the domain state

**Claim (verbatim).** "we reveal by neutron experiments that applying compressive uniaxial stress aligns the magnetic domain state" (Abstract)

**Internal evidence.** Only q1 and one of the three other q families lie in the scattering plane; only [111] stress was studied with neutrons; m domains were not probed. Table I is an expectation, not a measurement.

**Alternatives.** Redistribution among q domains without single-m alignment.

**Standard practice.** Domain populations before and after, for each stress direction used in transport (P-6, P-7).

**Strongest reading.** Compressive stress along [111] strongly depopulates the q domain parallel to it.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. II C, Fig. 4(a), Table I
- **Would settle it:** Neutron domain populations, including all q families and moment directions, under both stress axes and at zero stress.
- **Summary:** Only suppression of one q family under one stress axis is measured.

### C-03: 14 % enhancement attributed to the neutron-observed alignment

**Claim (verbatim).** "leading to the strong resistivity enhancement of 14 % while eliminating the conductive magnetic domain walls." (Abstract; Conclusion)

**Internal evidence.** The 14 % belongs to stress along [1-10] (Fig. 5(a); read 39.8 against 34.7 mOhm cm at 2.2 K). The neutron experiment used stress along [111], for which the resistivity rises 7 % (37.1 mOhm cm). No domain populations were measured under [1-10], where no q vector is parallel to the stress; the paper's expectation for that case (Sec. II D, Table I: q perpendicular to the stress survive) is a symmetry argument, not a measurement. Elimination of walls is not observed in either case.

**Alternatives.** See D-04.

**Standard practice.** Quote the resistivity change for the configuration in which the domains were measured.

**Strongest reading.** Under [111] stress, q1 is depleted (neutrons) and rho below TN is 7 % higher (transport, a separate sample mounting).

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4(a), Fig. 5(a), Sec. II D
- **Would settle it:** Neutron domain populations under [1-10] stress, or quoting 7 % for the neutron-characterised case.
- **Summary:** The 14 % comes from a stress direction with no neutron data; the characterised direction gives 7 %.

### C-04: Size of the TN shift

**Check.** There is no zero-stress neutron curve, so Fig. 4(c) shows a transition near 3.45 K but not a shift. Resistivity midpoints move by about 0.30 K ([111]) and 0.24 K ([1-10]); magnetization shifts by roughly 0.1 to 0.2 K with 0.1-0.2 K point spacing (all read from Figs. 4 and 5). The sign and order of magnitude hold.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4(c), Fig. 5
- **Would settle it:** TN with uncertainty from each probe, with zero-stress data for each.
- **Summary:** TN rises, by about 0.1-0.3 K depending on probe; neutrons alone show no shift.

### C-05: TN shift excludes anisotropy mechanism

**Claim (verbatim).** "TN markedly increases by approximately 6 %, implying that the mechanism is not due to magnetocrystalline anisotropy [46]" (Sec. II C)

**Internal evidence.** A TN shift shows that stress couples to the ordering energy; it does not show that stress does not also select domains through anisotropy.

**Literature.** The cited MnTe study (preprint) reports strain detwinning "without altering the altermagnetic phase-transition temperature" [C-011]: an example of alignment without a TN shift, not a demonstration that a shift excludes an anisotropy mechanism.

**Alternatives.** Both mechanisms acting together.

**Strongest reading.** Stress also changes the ordering energy scale.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II C; C-011
- **Would settle it:** A model giving domain energies from both terms, compared with the measured shift.
- **Summary:** A TN shift does not exclude anisotropy-driven domain selection.

### C-06: Surviving domains under [111] stress

**Claim (verbatim).** "Thus, for σ//[111], there remain magnetic domains with m//(111) and three propagation vectors q//(1̄1̄1), q//(1̄11̄), and q//(11̄1̄), as listed in Table I." (Sec. II D; Table I)

**Internal evidence.** m domains are not measured. The paper's own magnetization (Fig. 5(b)) is a test: if stress left only moments along [111], the susceptibility below TN should differ from the four-domain average. For field along [111] the mean of cos^2(angle between m and H) goes from 1/3 to 1; for field along [1-10] under [1-10] stress, from 1/3 to 2/3. Since chi = chi_par cos^2 + chi_perp sin^2, M must change unless chi_par and chi_perp are equal. At 2.1 K all three curves read 0.035 muB (+/- 0.002). The field direction in Fig. 5(b) is not stated.

**Literature.** The moment direction assumed conflicts with the cited refinement (B-10) [C-001].

**Alternatives.** Stress changes q populations but not m; or moments are not along <111>; or chi_par and chi_perp happen to be close at these temperatures.

**Standard practice.** Measure the m-domain populations (P-6).

**Strongest reading.** A symmetry expectation that the data neither show nor, on their face, agree with.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(b), Table I; C-001
- **Would settle it:** M(T) under stress with field direction stated, against the predicted change, or refinement of domain populations.
- **Summary:** No m-domain measurement; magnetization below TN does not change with stress as single-m alignment would suggest.

## Group C summary

- Verdicts: 0 Supported, 4 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-02, C-06
- Registry changes made in this phase: none
