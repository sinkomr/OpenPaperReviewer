# Group D: Weak antilocalization and the Rashba parameter

Claims D-01 to D-12. Verbatim texts are in `02_claims_registry.md`.

### D-01: A pronounced WAL effect

**Claim (verbatim).** "Furthermore, low-field magnetoresistance measurements exhibit a pronounced weak antilocalization (WAL) effect." (Abstract; Sec. III.B, pp.7-8; Figs. 4, 5(a), S8)

**Internal evidence.** Size check. Fig. 5(a), 22.3 nm film, 2 K: Delta sigma at 5 T is about -5e2 S/um, i.e. 5e8 S/m. The zero-field conductivity from Table S1 (rho0 = 8.98e-8 ohm cm) is 1.1e9 S/m (1.1e3 S/um), so the field-induced change is about 45 percent of sigma0. For a film of t = 22.3 nm this is a sheet-conductance change of about 11 S, which is 9e5 times e^2/(pi h) (1.23e-5 S). A WAL correction in a 2D conductor is of the order of e^2/(pi h) (the HLN prefactor alpha is of order 1). The paper's own fitted prefactor, alpha of about 1e6, is the same discrepancy. The field-dependent conductance in Fig. 5(a) and S8 is therefore a classical magnetoconductance (the MR of 100 to 1200 percent, Fig. 4), not a weak-localisation correction; the fit simply uses the HLN functional form with a huge, free amplitude. No low-field cusp is separated from the classical background (the curves in Fig. 5(a) are smooth, quadratic-like from zero field), no temperature scaling of the amplitude, no angular dependence (perpendicular versus parallel field), and no gate or thickness analysis is offered to show a quantum correction.

**Literature.** [30] (C-001, full text) analyses WAL in STA films 8.6 to 25 nm thick on an insulating substrate, in units of e^2/(pi h), with l_in larger than thickness; the quantum correction there is expressed per 2D channel. [28] (C-002) reports linear MR up to nearly 40,000 percent in STA/STO and does not interpret it as WAL; [43] (C-004) reports an extremely large linear MR (150 000 percent) in SrNbO3/SrTiO3 and ascribes it to mobility-driven classical effects.

**Alternatives.** (a) Classical orbital magnetoresistance of a multi-band system with a high-mobility channel (the MR at 2 K is 100 to 1200 percent). (b) Linear MR of the type in [28], [43]. (c) Elliott-Yafet spin-orbit scattering within bulk STA would also yield WAL-like curvature but at the scale of e^2/h. Nothing in the paper separates (a) or (b) from a small WAL term.

**Standard practice.** A WAL claim shows the correction in conductance units of order e^2/h per channel after subtraction of the classical term, its temperature and field-direction dependence, and checks l_phi larger than the thickness (P-24, P-25). (checklist: P-8, P-11, P-12, P-15, P-24, P-25)

**Strongest reading.** The MR at low temperature has a V-shaped low-field feature on a large positive background; a quantum-interference (WAL) contribution is not separated from the classical MR, and the fitted amplitude is a million times that of a WAL correction.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Sec. III.B (alpha ~ 1e6); Fig. 5(a) axis scale; Table S1 rho0; C-001; C-002
- **Would settle it:** The magnetoconductance below about 0.5 T in units of e^2/h per square after subtracting the classical background, together with its dependence on field direction.

### D-02: alpha of 1e6 explained by many parallel channels

**Claim (verbatim).** "We estimated α (∼ 106 ) to be a large magnitude commonly observed in multi-channel 3D conductors due to the contributions of numerous parallel conduction channels." (Sec. III.B, p.8)

**Internal evidence.** In HLN, alpha is the number of independent coherent 2D channels (one for ordinary WAL with strong spin-orbit scattering, up to order 1). The film is 22.3 nm thick, about 56 unit cells of 4.0 A. To get alpha of 1e6, 1e6 independent channels would have to fit within 56 unit cells. When the same quantity is computed unit-consistently, 5e2 S/um across t = 22.3 nm is 11 S, or 9e5 times e^2/(pi h) (see D-01), so alpha of order 1e6 is what is needed to force the formula onto a classical magnetoconductance. The paper also says l_phi exceeds the film thickness (Fig. 5e), which makes the film two-dimensional for phase coherence, so the 3D correction (which scales differently with field) would not apply either.

**Literature.** No source is cited for 'commonly observed'. [30] (C-001) uses the 2D theory with normalised amplitude on films with l_in larger than t.

**Alternatives.** The amplitude absorbs a classical MR. The paper itself describes a Lorentz-force term DB^2, but a quadratic term cannot absorb the non-quadratic part of a classical multi-band MR.

**Standard practice.** Fix alpha near its theoretical value (1/2 or 1 depending on convention) or show that the fitted alpha is meaningful (P-24). (checklist: P-15, P-24)

**Strongest reading.** The HLN functional form fits the curves with a huge free prefactor; the prefactor has no physical interpretation as a channel count.

- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Sec. III.B (alpha ~ 1e6; l_phi larger than thickness; t = 22.3 nm)
- **Would settle it:** A fit with alpha fixed at its theoretical value, in sheet-conductance units.

### D-03: Quality of the HLN fits

**Check.** Fig. 5(a) and S8 show red curves overlaying the data to 5 T at all temperatures; the visual agreement is good. The expression has four free parameters (alpha, B_phi, B_so, D) and the data are smooth and monotonic, so a good fit does not discriminate between mechanisms (D-01, D-02). No residuals, parameter uncertainties or fit-range tests are given.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(a); Fig. S8

### D-04: B_SO and B_phi comparable to LAO/STO

**Check.** The paper's own values read from Fig. 5(b,c) are B_phi about 0.13 to 3.7 T (3.7 T at 50 K for one film) and B_so about 1.1 to 10.1 T, matching the text. The comparison ranges quoted from [55]-[57] were not checked: of the three, only [56] (C-008) was opened in this run and its text does not give a range I could extract; [55] and [57] were checked at the record level only. The comparison is also not like-for-like in temperature (50 K values against 1.5 K), and the field scales depend on fits whose validity is in question (D-01).

- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Fig. 5(b,c)
- **Would settle it:** The B_so and B_phi values in [55]-[57] at matching temperature.

### D-05: B_SO above B_phi, l_so below l_phi, below 50 K

**Check.** Fig. 5(b,c): at 2 to 30 K, B_phi is about 0.13 to 0.75 T and B_so about 1.1 to 5 T (10 T near 10 K for 11.4 nm), so B_so is 2 to 70 times larger. At 50 K B_phi is 1.8 to 3.7 T and B_so is 1.6 to 2.7 T, so B_so does not exceed B_phi for three of the four films. The companion text that l_so is 'substantially shorter than' l_phi 'at temperatures below 50 K' fails at 50 K too (Fig. 5e,f: l_phi about 6.5 to 10 nm, l_so about 7.8 to 10.3 nm). The statements are right up to about 30 K.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** D-02
- **Basis:** paper: Fig. 5(b,c,e,f)

### D-06: Dephasing exponent p = 1/2 and electron-electron dephasing

**Claim (verbatim).** "Above 10 K, the phase coherence length (lϕ ) exhibits a power-law temperature dependence, lϕ ∝ T −p , with an extracted exponent of p = 1/2 [see Fig. 5(e)]. This scaling … electron-electron (e–e) scattering, rather than electron-phonon (e–ph) scattering, is the dominant dephasing mechanism" (Sec. III.B, p.8; Fig. 5(e))

**Internal evidence.** Fig. 5(e) shows l_phi falling from about 30 to 35 nm at 10 K to 7 to 10 nm at 50 K, with about four points per film and a curve labelled T^-0.5. No exponent uncertainty is given, no fit range test, and the fit uses l_phi from HLN parameters that are not trustworthy (D-01, D-02). Below 10 K l_phi falls, which is not discussed. In a film whose l_phi is comparable to thickness, the 2D exponent p = 1/2 for e-e dephasing is not guaranteed to be the one that applies.

**Literature.** [58] was not opened (record only), so the claim 'p = 1/2 means e-e in 2D' is not verified in this run; it is standard but treated as recalled.

**Alternatives.** A different exponent within the scatter (for example 0.6 to 0.8); a classical-MR amplitude changing with temperature mimicking l_phi(T).

**Standard practice.** Exponents carry uncertainties from several decades or a clear power-law range; the e-e dephasing exponent depends on dimensionality. (checklist: P-3, P-8, P-21)

**Strongest reading.** l_phi derived from the fits falls roughly as T^-0.5 between 10 and 50 K; attributing this to electron-electron dephasing is conditional on the fits describing WAL.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** D-02
- **Basis:** paper: Fig. 5(e)
- **Would settle it:** A weak-localisation analysis that passes D-01, with exponent uncertainty.

### D-07: l_phi larger than thickness means exceptional quality

**Claim (verbatim).** "The observation that lϕ exceeds the physical thickness of the STA film confirms the exceptional structural and electronic quality of our epitaxial films." (Sec. III.B, p.8; Fig. 5(e))

**Internal evidence.** l_phi is a dephasing length set by inelastic scattering and spin flips; a value of 30 to 35 nm at 10 K is not by itself a measure of structural quality, and lphi is below thickness for the 32.5 and 41.2 nm films (35 nm against 41.2 nm). It rests on fits that do not show WAL (D-01).

**Literature.** None cited and none needed.

**Alternatives.** l_phi values of this size are typical of disordered oxide films; nothing is compared.

**Standard practice.** A quality claim needs a comparison with other films or the elastic mean free path. (checklist: P-8, P-14)

**Strongest reading.** l_phi from the fits is about 30 nm at 10 K, comparable to the film thickness.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** D-02
- **Basis:** paper: Fig. 5(e)
- **Would settle it:** Comparison with l_phi of other films and with the mean free path.

### D-08: alpha_R = 1.2e-12 eV m from l_SO

**Claim (verbatim).** "Using the extracted spin-orbit length, we estimated the Rashba coupling parameter … The calculated value … is αR = 1.2 × 10−12 eV · m" (Sec. III.B, p.8; Fig. 5(f))

**Internal evidence.** (1) The spin-orbit length comes from HLN fits whose amplitude is 1e6 times too large (D-01, D-02). (2) The relation needs an effective mass, which the paper does not state, and does not state which film, temperature or l_so value was used: Fig. 5(f) gives l_so from 4 to 12 nm (11 to 12 nm at 2 K for all four films, 4 nm at 12 K for the 11.4 nm film). With hbar^2/(2 m_e) = 3.81e-20 eV m^2, l_so = 11.3 nm gives 1.2e-12 eV m only if m is 2.8 m_e, the value used in [30]; with the free-electron mass the result would be 3.4e-12 eV m, and with the free-electron mass and l_so = 4 nm (the 12 K value) it would be 9.5e-12 eV m. The number therefore spans a factor of about 8 depending on unstated choices. (3) The relation is for a 2D Rashba band with D'yakonov-Perel relaxation. [56] (C-008) gives tau_so = hbar^4/(4 alpha^2 m^2 2D), i.e. l_so = sqrt(D tau_so) = hbar^2/(2 sqrt(2) alpha m); the paper's relation gives alpha larger by sqrt(2) for the same l_so. (4) DP is not tested against Elliott-Yafet (EY) relaxation. [56] and [59] (C-008, C-007) show how: tau_so inversely proportional to the momentum scattering time for DP, proportional for EY. Ta is a 5d element, so ionic SOC (EY) is expected to be strong. (5) The film conducts mainly in a bulk-like channel of n of about 2e21 cm^-3 (E-03, E-07), where a single 2D Rashba band is not the relevant band. (6) No uncertainty is given.

**Literature.** [30] (C-001): STA films on insulating LSAT, alpha_R = 8.8e-13 to 1.7e-12 eV m using m = 2.8 m_0 'reported for SNO'. [59] (C-007): alpha_R about 1e-12 eV m for SrNbO3, with the D'yakonov-Perel mechanism verified from tau_so versus tau_p. The paper's value is of the same size as these, and uses the same relation; [30] extracted it on a substrate with no STO interface.

**Alternatives.** Elliott-Yafet or impurity spin-orbit scattering; classical MR (D-01); bulk or surface SOC of the STA film.

**Standard practice.** State m, l_so, T and film; use DP versus EY test; give uncertainties; check consistency with D'yakonov-Perel relation (P-26, P-27). (checklist: P-2, P-3, P-4, P-26, P-27)

**Strongest reading.** If the HLN fit were valid, the l_so of about 11 nm at 2 K and an effective mass of order 3 m_e would give alpha_R of order 1e-12 eV m, as in [30]; the paper's value is not reproducible from what it states.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** D-01, D-02
- **Basis:** paper: Sec. III.B (no m stated; Fig. 5(f) l_so 4 to 12 nm); C-001; C-008
- **Would settle it:** A WAL fit with physical amplitude, the stated mass and temperature, a DP-versus-EY test, and uncertainties.

### D-09: Comparable to SrNbO3

**Check.** [59] (C-007, full text) reports alpha_R 'on the order of 1x10^-12 eV m' for SrNbO3; the exact 1.0e-12 value was not located but the comparison is correct to the order. [30] (C-001) is about SrTaO3, not SrNbO3, so citing it for the SNO value is a citation slip. The statement also means the present value is not above SrNbO3.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-007; C-001

### D-10: Ranking among the highest for oxide heterointerfaces

**Claim (verbatim).** "ranking among the highest reported for oxide heterointerfaces … establishing that STA thin films host one of the largest αR values observed among oxide interfaces to date" (Abstract; Sec. III.B, p.8; Fig. 5(d))

**Internal evidence.** Fig. 5(d) is the paper's own benchmark. Its values for oxide interfaces read: AlOx/KTO about 7e-3 eV nm, EuO/KTO about 8e-3, CaZrO3/STO about 1.2e-2, LaAlO3/STO about 2e-3, SrNbO3/STO about 9e-4, SrTaO3/STO (this work) 1.2e-3, SrIrO3/STO about 5e-5. Four of the five other oxide interfaces shown lie above this work (by 1.7 to 10 times). Only SrNbO3 and SrIrO3 are below it. The semiconductor points (GaSe, InSb, InAlAs) are higher still.

**Literature.** [30] (C-001) obtained 8.8e-13 to 1.7e-12 eV m for STA on insulating LSAT and describes it as 'much larger than those reported for other metallic oxide thin films' and 'comparable to' LAO/STO; that statement is about metallic oxide films, not about interfaces. The present paper's introduction says its value 'exceeds values reported in other metallic oxide thin films' while it is equal to [30]'s.

**Alternatives.** The claim might be re-based on 'metallic oxide thin films', as in [30]; as written it concerns heterointerfaces.

**Standard practice.** A benchmark claim should be consistent with the benchmark chart in the same paper. (checklist: P-14, P-16, P-18)

**Strongest reading.** The value is of the same order as the other oxide interfaces in Fig. 5(d) and equal to that of STA on LSAT in [30]; it is not among the highest of the compared oxide interfaces.

- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** D-08
- **Basis:** paper: Fig. 5(d); C-001
- **Would settle it:** Restate against the data in Fig. 5(d) (or add the missing values) and say whether the comparison is for films or interfaces.

### D-11: The Rashba parameter is interfacial

**Claim (verbatim).** "yields a giant interfacial Rashba spin-orbit coupling parameter" (Abstract; Intro p.2; Sec. III.B)

**Internal evidence.** The WAL signal is the total magnetoconductance of the film plus substrate. By the paper's own three-carrier fit the interfacial channel carries a sheet conductance of e n mu of 0.014 to 0.05 S (n = 0.3 to 1e14 cm^-2, mu = 3000 cm2/Vs; Fig. 6c,d), against 32 S for the 11.4 nm film at 2 K (t/rho0, Table S1): 0.04 to 0.15 percent. A 3D film of 11 to 41 nm with n of about 2e21 cm^-3 carries nearly all the current. l_so is also nearly thickness-independent (11 to 12 nm at 2 K for 11.4 to 41.2 nm, Fig. 5f); a signal from one interface would be diluted as the parallel bulk grows, and none of the series analysis addresses this. No gate dependence, no angular dependence, no separation of channels.

**Literature.** [30] (C-001): STA films on insulating LSAT, where 'interface conduction' is excluded by design, give alpha_R of 8.8e-13 to 1.7e-12 eV m, the same as here. A Rashba parameter of that size is therefore attainable from STA films without an STO interface, so a value on STO does not point to the interface. [28] (C-002) states the STA/STO conduction is shared between the film, an interfacial 2DEG and the substrate.

**Alternatives.** Bulk or surface spin-orbit scattering in the 5d film (Elliott-Yafet); the reduced STO substrate; the STA surface; a classical signal (D-01).

**Standard practice.** Attribution to an interface is normally shown by gating, by comparison with a film on an insulating substrate, or by thickness scaling (P-29, P-6). (checklist: P-6, P-8, P-12, P-13, P-25, P-29)

**Strongest reading.** A spin-orbit scattering length of order 10 nm is extracted from the total film response; its attribution to the STA/STO interface is not shown.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** D-01, D-08
- **Basis:** paper: Fig. 6(c,d); Table S1; Fig. 5(f); C-001
- **Would settle it:** The same analysis on STA grown on an insulating substrate, and gate or thickness dependence.

### D-12: Rashba spin splitting observed

**Claim (verbatim).** "we report the observation of giant Rashba spin splitting" (Abstract; title)

**Internal evidence.** No measurement of a spin splitting is reported (no ARPES, no Shubnikov-de Haas beating, no spin-resolved or spin-pumping measurement, no gating). The paper does not even compute the energy splitting 2 alpha_R k_F from its alpha_R. What is reported is an inferred alpha_R (D-08). 'Observation of ... spin splitting' is stronger than that.

**Literature.** [30] (C-001) computes splittings from alpha_R and k_F and calls them 'deduced', not observed.

**Alternatives.** See D-08 and D-11.

**Standard practice.** A Rashba splitting is observed by ARPES or SdH, or deduced from WAL with the caveats of D-08. (checklist: P-12, P-13)

**Strongest reading.** A Rashba parameter of order 1e-12 eV m is inferred from WAL-type fits (D-08); this is not an observation of spin splitting.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** D-08
- **Basis:** paper: Abstract and Sec. III.B (no splitting measured); C-001
- **Would settle it:** An independent measurement of the splitting.

## Group D summary

- Verdicts: 2 Supported, 2 Partially Supported, 5 Unsupported, 2 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-01 and D-02 feed D-03 to D-08, D-10, D-11 and D-12; D-08 feeds F-01
- Registry changes made in this phase: none
