# Phase 3: Scrutiny, group E: Weak antilocalization and the Rashba parameter

Re-read for this group: Sec. III.B (pp. 7-9), Eq. 2, Fig. 5, Fig. S8. The amplitude argument assumes that the axis unit S/um in Fig. 5(a) means 1e6 S/m (stated in E-01).

### E-01: Low-field MR shows a pronounced weak antilocalization effect

**Claim (verbatim).** "Furthermore, low-field magnetoresistance measurements exhibit a pronounced weak antilocalization (WAL) effect." (Abstract; Sec. III.B, p. 7; Fig. 4 caption; Fig. 5(a))

**Internal evidence.** A zero-field cusp is visible in all four films (Fig. 4). Whether it is WAL depends on its size. Fig. 5(a) gives a magnetoconductance of -5e2 S/um at 5 T for the 22.3 nm film at 2 K; with 1 S/um = 1e6 S/m (the unit reading that makes the axis dimensionally a conductivity; an assumption) this is 5e8 S/m, or a sheet conductance of 11.2 S, which is 9.0e5 times e2/(pi h) = 1.23e-5 S. A WAL or WL correction in a 2D channel is of the order of e2/(pi h) times a prefactor near one. The film's sheet conductance at 2 K is 24.8 S (rho = 9e-8 ohm cm, 22.3 nm), so the 'correction' is 45 % of sigma, while (e2/pi h) R_sq is only 5e-7 of sigma. A change of conductance of that size is classical, not a quantum correction. The fit itself needs a prefactor of about 1e6 (E-02). The fit range extends to 5 T while the transport field of a channel with mean free path of 0.3-0.5 um (the fitted 2DEG, n 0.3-1e14 cm-2, mu 3000) is only about 1-4 mT, far below the field range, so the diffusive-regime formula does not apply to most of the fitted data.

**Literature.** [55] and [56] fit the same Maekawa-Fukuyama/HLN form in units of e2/(pi h) with prefactors near one, and [56] checks that the diffusive, perturbative regime holds (MR and MC equal in magnitude up to 4 T) [C-006, C-005]. [30] finds WAL amplitudes of about 0.1-0.3 e2/(pi h) in STA films [C-002]. Large linear MR with a low-field cusp has also been attributed to mobility-driven classical effects in SrNbO3/SrTiO3 [C-010].

**Alternatives.** (i) Classical, mobility-driven, linear MR of a very high-mobility conductor [C-010]; the Hall angle is about 20 (D-07) so the orbital MR is large and non-quadratic at low field. (ii) A WAL contribution from a 2D channel may exist but would be of order 1e-5 S, undetectable against 25 S of classical MR. (iii) Hall-geometry mixing in a sample with a 1200 % MR. Nothing in the paper excludes (i) or (iii); none is tested (no angle dependence of the cusp, no gate).

**Standard practice.** WAL claims normally show angle dependence (2D scaling with the normal field), a prefactor near one, and Bso, Bphi, alpha with uncertainties, in the diffusive regime (P-23, P-25). The paper shows a perpendicular field only.

**Strongest reading.** A sharp zero-field cusp exists in the MR of these films; that it is weak antilocalization is not established, and the amplitude points to a classical origin.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 5(a); Eq. 2 text (alpha about 1e6); C-005; C-006; C-002
- **Would settle it:** MR and MC of the same films at several field angles (2D scaling), with the cusp fitted at fields below the transport field and with the classical background modelled separately.

### E-02: HLN prefactor alpha about 1e6 is 'commonly observed in multi-channel 3D conductors'

**Claim (verbatim).** "Although the HLN formulation was originally derived for a strict 2D system, it is routinely adapted to 3D systems, with an enlarged effective α parameter. We estimated α (∼ 106 ) to be a large magnitude commonly observed in multi-channel 3D conductors due to the contributions of numerous parallel conduction channels." (Sec. III.B, p. 8; Eq. 2)

**Internal evidence.** The paper states alpha = -1 for WAL, per channel, and fits alpha about +1e6 (sign and magnitude both differ). 1e6 parallel channels is not a physical channel count; the amplitude in Fig. 5(a) is 9e5 e2/(pi h) (E-01). The paper also says l_phi (35 nm) exceeds the thickness (22 nm), the 2D regime where alpha should be of order one, which conflicts with the 3D justification (and with the 2D dephasing exponent used at E-09).

**Literature.** [56] and [55] use prefactors of order one for LAO/STO [C-005, C-006]; [30] gets amplitudes of 0.1-0.3 in units of e2/pi h for STA films [C-002]. None of the opened sources reports a prefactor of about 1e6. The HLN paper [45] could not be opened [C-015].

**Alternatives.** A prefactor of 1e6 is what a classical magnetoconductance of a 25 S-per-square conductor looks like when fitted with a function whose natural scale is 1e-5 S.

**Standard practice.** In the HLN literature the prefactor is itself a diagnostic: values near one validate the picture, and values far from it invalidate it (P-23).

**Strongest reading.** A fit with free alpha of 1.7e6 describes the curves; the number is not physically a count of channels and marks the failure of the 2D quantum-correction model.

- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Eq. 2 text (alpha = -1 for WAL versus alpha about 1e6); Fig. 5(a); Sec. III.B (l_phi exceeds thickness); C-002; C-005; C-006
- **Would settle it:** Fit in units of e2/(pi h) with alpha bounded near one, with a separately modelled classical background and field range below B_tr.

### E-03: HLN fit accurately reproduces the MC below 50 K

**Check.** In Fig. 5(a) the red fit curves pass through the data at all temperatures from 2 to 50 K, and Fig. S8 shows the same for three more films. The fit has four free parameters (alpha, B_phi, B_so, D) for a smooth, monotonic curve, so agreement does not discriminate between models, and no residuals or parameter uncertainties are given. The statement concerns only the fit quality.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### E-04: Fitted B_so and B_phi comparable to LAO/STO [55-57]

**Check.** Fig. 5(b,c) shows B_phi 0.15-0.2 T at 2-10 K rising to 0.6-0.75 T at 30 K and to 1.8-3.8 T at 50 K, and B_so about 1.2-2.5 T with peaks of 5 to 10 T in two films near 10-12 K. [55] and [56] report LAO/STO values of this order at 1.5 K [C-006, C-005] (and [57] a B_phi of 1-2 T [C-008]); the paper's low-temperature values overlap with them but its B_phi at 50 K (up to 3.8 T) does not, and the ranges differ in temperature. The comparison is of fit parameters that depend on diffusion constants and model validity (E-01) and does not validate the analysis.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium

### E-05: B_so exceeds B_phi below 50 K, so spin-orbit scattering dominates

**Check.** At 2-30 K Fig. 5 gives B_so about 1.2-2.5 T against B_phi 0.15-0.75 T (B_so exceeds B_phi), but at 50 K B_phi is 1.8-3.8 T against B_so about 1.6-2.5 T, so the statement does not hold up to 50 K. 'Dominates the relaxation rate' is an interpretation that holds only if the HLN model applies (E-01).

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium

### E-06: B_so roughly temperature-independent, apart from a rise near 10 K

**Check.** Fig. 5(c): for 22.3 and 41.2 nm B_so is 1.2-2.5 T at all temperatures, but for 11.4 nm it rises from 2 T to 10 T at 12 K and for 32.5 nm to 5 T at 7-12 K, a factor of 4-8. In Fig. 5(f) l_so falls from about 11 nm to 4-6 nm over the same window. The 'rise' is acknowledged but not explained, and it is a variation of a factor of 8 in the quantity that determines alpha_R (E-10).

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High

### E-07: l_phi about 35 nm at 10 K, falling to about 10 nm at 50 K

**Check.** Fig. 5(e): l_phi is 29-35 nm at 2-12 K and 6.5-9.5 nm at 50 K. Recomputation from B_phi: l = sqrt(hbar/4eB) gives 35 nm at 0.134 T and 10 nm at 1.65 T, consistent with the B_phi values in Fig. 5(b) of about 0.15 T at 10 K and 1.8 T at 50 K. These are outputs of the fit and carry no uncertainties; their physical meaning depends on E-01.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### E-08: l_phi above film thickness confirms exceptional structural and electronic quality

**Claim (verbatim).** "The observation that lϕ exceeds the physical thickness of the STA film confirms the exceptional structural and electronic quality of our epitaxial films." (Sec. III.B, p. 8)

**Internal evidence.** l_phi is set by inelastic scattering (electron-electron and electron-phonon), which depends on temperature and dimensionality, not directly on crystalline defects; it also appears in this paper as a fit parameter of a model whose applicability is doubtful (E-01). The paper's own text attributes its temperature dependence to e-e scattering. l_phi of 35 nm at 10 K is not unusually long for oxide 2D channels; the paper gives no comparison value. In the same paragraph, l_phi above the thickness means 2D behavior, which conflicts with the 'enlarged 3D alpha' argument (E-02).

**Literature.** [56] (opened) takes l_phi from the inelastic scattering rate in its fits [C-005]. [58] was not opened and no statement here rests on it [C-016].

**Alternatives.** Any metallic film at 2-10 K can have l_phi of tens of nm.

**Standard practice.** Quality claims rest on structural probes (rocking curve, TEM, mobility), not on a phase length (P-13).

**Strongest reading.** l_phi from the fit is 35 nm at 10 K; it is not a measure of crystalline quality.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III.B p. 8 (l_phi attributed to e-e scattering); Fig. 5(e); C-005
- **Would settle it:** A defect-sensitive probe (TEM, residual resistivity on an insulating substrate).

### E-09: l_phi proportional to T^-1/2 indicates electron-electron dephasing [58]

**Check.** Fig. 5(e) shows l_phi falling by a factor of about 3.5 over 10-50 K with a T^-0.5 line, and a plateau below 10 K; the exponent range is narrow (a factor of five in T). An exponent of 1/2 is the textbook value for 2D electron-electron (Nyquist) dephasing; this is stated from general knowledge and was not checked against [58], which was not opened (C-016). Meanwhile the same section describes the film as a 3D conductor (alpha about 1e6), for which the electron-electron exponent differs; the paper does not reconcile this. Confidence is low because the dependence is a fit output and [58] was not opened.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low

### E-10: alpha_R = 1.2e-12 eV m from l_so

**Claim (verbatim).** "The calculated value is αR = 1.2 × 10−12 eV · m, which is comparable to the αR = 1.0 × 10−12 eV · m reported for epitaxial films of the isostructural oxide SrNbO3 [30, 59]." (Sec. III.B, p. 8; Fig. 5(d), (f))

**Internal evidence.** The effective mass m is not given. Recomputed: hbar^2/(2 m l_so) with m = 2.8 m0 (the SrNbO3 value used by [30] and [59], an assumption) gives 1.36e-12 eV m at l_so = 10 nm and 1.24e-12 at 11 nm; 1.2e-12 needs l_so = 11.3 nm, the low-temperature plateau of Fig. 5(f); with m = m0, 31.7 nm would be needed. Over the l_so range of Fig. 5(f) (4-12 nm) the formula gives 3.4e-12 to 1.1e-12 eV m, a factor of three, and l_so varies by film and temperature (E-06); the paper states neither the film nor the temperature behind 1.2e-12 and gives no uncertainty. The relation assumes a Dyakonov-Perel mechanism with a stated kF and mean free path; none of these is verified (no independent mean free path, which is about 0.3 um for the fitted 2DEG and exceeds l_phi). In [59] the authors check the fitted lengths against independent kF and resistivity and reject a model that failed this [C-003]; no such check is made here. The value of l_so itself comes from the fit whose amplitude is non-quantum (E-01, E-02).

**Literature.** [30] reports 0.88-1.7e-12 eV m for STA on an insulating substrate from a 2D fit with amplitudes of 0.1-0.3 e2/(pi h) and m = 2.8 m0 [C-002]; [59] 1.0e-12 for SrNbO3 with independent checks of l_so and mean free path [C-003]. The reviewed number lies within the range of [30], an STA value, so it does not extend it.

**Alternatives.** Elliott-Yafet spin relaxation in the heavy-Ta film (also yields short l_so without a Rashba term); bulk spin-orbit scattering in a 3D film; Rashba splitting of the reduced STO channel, which has its own alpha_R of order 1e-12 (as in LAO/STO [C-005, C-006]).

**Standard practice.** A Rashba parameter from WAL needs the mechanism (DP versus EY) tested, m and kF stated, and independent lengths (P-24); here none is.

**Strongest reading.** With an assumed m = 2.8 m0 and the 2 K plateau of l_so (11 nm), the stated relation gives 1.2e-12 eV m; the number is not a measurement of an interfacial Rashba parameter.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** E-01, E-02
- **Basis:** paper: Fig. 5(c), (d), (f); Sec. III.B p. 8 (m not stated); C-003; C-002
- **Would settle it:** State m and kF, give l_so and alpha_R with uncertainties at one stated temperature and film, and check D and l_e against independent transport.

### E-11: HLN analysis yields a giant interfacial alpha_R of 1.2e-12 eV m

**Claim (verbatim).** "Analysis of the WAL data using the Hikami-Larkin-Nagaoka model yields a giant interfacial Rashba spin-orbit coupling parameter of αR ≈ 1.2×10−12 eV·m" (Abstract; Introduction p. 2; Conclusions)

**Internal evidence.** Four separate conditions fail. (1) The HLN model does not apply to the data (E-01, E-02): amplitude 1e6 e2/(pi h), fit range far above the transport field. (2) alpha_R depends on an unstated mass and varies threefold with the chosen l_so (E-10). (3) 'Interfacial' is not shown: the MC is that of the whole film plus substrate, while the paper's own three-channel fit gives the 2DEG a conductance of about 1.6e-2 to 3.0e-2 S out of 35.6 S (under 0.1 %), so an interface contribution of that size cannot set the magnetoconductance (D-07). The l_so values also do not vary with thickness as an interface parameter would (Fig. 5f, similar for 11-41 nm). (4) 'Giant' is not shown: 1.2e-12 eV m is within [30]'s range for STA, comparable to SrNbO3 [C-002, C-003], and lies below LAO/STO and KTO interfaces in the paper's own Fig. 5(d) (F-02). No direct probe of the spin splitting (ARPES, gate dependence, angle dependence, spin-pumping) is shown.

**Literature.** [56] and [55] extract alpha_R from true 2D diffusive fits with gate control, which is the form of evidence for an interfacial value [C-005, C-006]. [30] reports STA on LSAT with a 2D analysis of 8.6-25 nm films, which the present paper's own analysis does not reproduce [C-002]. [45] could not be opened [C-015].

**Alternatives.** Bulk or surface spin-orbit scattering of a Ta-containing film (Elliott-Yafet); classical MR; Rashba splitting of the substrate channel. None is tested.

**Standard practice.** Giant Rashba values at interfaces are supported by gate-tunable WAL in the proper regime, or ARPES (P-12).

**Strongest reading.** The authors fit a magnetoconductance with a function whose parameters give l_so of 4-12 nm; a value of the Rashba parameter for an interface is not established.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** E-01, E-02, E-10
- **Basis:** paper: Fig. 5(a), (c), (d), (f); Eq. 2 text; C-002; C-003; C-005; C-006
- **Would settle it:** Gate- or angle-dependent WAL in the proper regime on a film with an independent interface-only channel, or ARPES.

## Group E summary

- Verdicts: 2 Supported, 4 Partially Supported, 4 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01 and E-02 block E-10 and E-11; E-10 and E-11 block F-01 and F-03
- Registry changes made in this phase: none
