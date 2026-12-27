# Group D: Weak antilocalization and the Rashba parameter

### D-01: A pronounced WAL effect

**Claim (verbatim).** "low-field magnetoresistance measurements exhibit a pronounced weak antilocalization (WAL) effect" (Abstract; Sec. III.B, p. 7; Fig. 4, Fig. 5a)

**Internal evidence.** Evidence: the low-field cusp in Fig. 4 and HLN fits of Delta sigma in Fig. 5a and S8. Scale: Delta sigma(5 T, 2 K) for the 22.3 nm film is about -5e2 S/µm (Fig. 5a), i.e. -5e8 S/m, while sigma(0) = 1/rho0 with rho0 = 9.0e-8 Ohm cm (Table S1) is 1.1e9 S/m: Delta sigma/sigma0 is about -45%. In sheet units Delta sigma x t (22.3 nm) is about 11 S, compared with the WAL scale e^2/(pi h) = 1.2e-5 S, a factor of 9e5. A WAL correction is of order e^2/h per coherent layer and at most a fraction of a percent of a 20-30 S metallic film's conductance. MR for this film is 180% at 9 T and of order 100% at 5 T (Fig. 4b), the same scale. Delta sigma is therefore classical magnetoresistance, with any WAL contribution hidden in it. The fit prefactor alpha of about 1e6 (D-02) records this scale. The cusp is a V-shape in MR; mobility-driven linear MR also gives a V-shaped low-field cusp.

**Literature.** [59] (C-002, full text) fits Delta sigma/sigma0 with sigma0 = e^2/(pi hbar) per sheet and a prefactor of order one; it also reports that for its thinnest films the HLN form gave a momentum scattering length two orders of magnitude off, and used the D'yakonov-Perel (ILP) form instead. [43] (C-005) attributes a linear MR in SrNbO3/STO to mobility alone, with no WAL.

**Alternatives.** (i) Classical multiband MR, linear at low field because of a mobility spread (the authors' D B^2 term does not remove it); (ii) linear MR of a high-mobility metal [43]; (iii) a conducting substrate in parallel. A real WAL signal would be tested by tilted-field or in-plane-field measurements, which are absent (field only perpendicular), by a gate sweep, or by the temperature dependence of the cusp at weak fields.

**Standard practice.** Quantum-transport card item 4 (P-30): formula validity regime (dimensionality, diffusive, field range), free parameters and alternative explanations. The regime check fails here: film thickness 11-41 nm is comparable to l_phi, magnitude of correction is far beyond perturbative, and field range 0-6 T extends to Bso ~10 T.

**Strongest reading.** A low-field MR cusp exists; that it is weak antilocalization is not shown.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 4, Fig. 5a, Table S1; Sec. III.B (alpha ~ 1e6); C-002
- **Would settle it:** Tilted-field and in-plane-field MR; cusp at fields below the classical MR scale; bare-substrate control.

### D-02: HLN prefactor of about 1e6

**Claim (verbatim).** "We estimated α (∼ 106 ) to be a large magnitude commonly observed in multi-channel 3D conductors due to the contributions of numerous parallel conduction channels." (Sec. III.B, p. 8; Eq. 2)

**Internal evidence.** Eq. 2 is the HLN expression with a prefactor alpha ('alpha = -1 for WAL' for a single 2D channel in the paper's wording). The text states alpha was found to be about 1e6, 'commonly observed in multi-channel 3D conductors due to ... numerous parallel conduction channels'. The film is 11-41 nm thick and l_phi is 10-35 nm, so the number of phase-coherent layers is of order one, not a million. The number 1e6 matches the ratio of the fitted Delta sigma x thickness (about 11 S) to e^2/(pi h) (1.2e-5 S) given in D-01. Delta sigma/sigma0 is about 45%, outside the weak-correction regime where HLN applies.

**Literature.** [59] (C-002, full text) normalises Delta sigma by sigma0 = e^2/(pi hbar) per sheet with a prefactor of order one, the same quantity and form used here. [45] (HLN) is cited for the formula; the record matches (C-009) but the paper was not opened, so its validity conditions are not cited here.

**Alternatives.** A free prefactor and a free D B^2 term can reproduce any monotonic negative magnetoconductance; a large fitted alpha is the signature of a classical, not a quantum, correction.

**Standard practice.** Quantum-transport card item 4 (P-30): channel count from the prefactor should be supported by independent measurement. Model-fitting items 1, 6 (P-47, P-52): free and fixed parameters.

**Strongest reading.** alpha of 1e6 shows the fitted correction is about 1e6 times the WAL scale; it is not a channel count.

- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Sec. III.B (alpha ~ 1e6), Fig. 5a, Table S1, Fig. 4; C-002
- **Would settle it:** Fit sheet conductance with sigma0 = e^2/(pi h), show alpha of order 1, and restrict to weak fields.

### D-03: HLN expression fits the data

**Claim (verbatim).** "The complete expression accurately fits the experimental MC data at all temperatures below 50 K, as highlighted in Fig. 5(a)." (Sec. III.B, p. 8; Fig. 5a, S8)

**Internal evidence.** Fig. 5a overlays fit lines on Delta sigma(B) for the 22.3 nm film at 2-50 K, and Fig. S8 shows 11.4, 32.5 and 41.2 nm. The overlay is good. No residuals, no fit range (6 T shown), no parameter uncertainties and no correlation matrix are shown (P-48 to P-50, P-53). Free: alpha, B_phi, B_SO, D; the shapes are smooth and monotonic, which four free parameters can fit; Fig. 5c shows B_SO rising to 10 T for 11.4 nm at about 10 K, an anomaly the text notes but does not explain; it coincides with the dip in l_SO (Fig. 5f) and the peak of n_2DEG (Fig. 6d) near 10-12 K, which suggests the fit parameters track one another.

**Literature.** None used.

**Alternatives.** Parameter degeneracy between alpha, B_phi, B_SO and D.

**Standard practice.** Residuals, uncertainties and a test of alternative models (P-50, P-51).

**Strongest reading.** The expression follows the curves; this does not show that the parameters carry physical meaning.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-02
- **Basis:** paper: Fig. 5a, Fig. S8
- **Would settle it:** Residual plots and parameter uncertainties.

### D-04: B_SO exceeds B_phi

**Claim (verbatim).** "Below 50 K, BSO significantly exceeds Bϕ , indicating that spin-orbit scattering dominates the overall relaxation rate in this regime." (Sec. III.B, p. 8; Fig. 5b, 5c)

**Internal evidence.** Fig. 5b gives B_phi = 0.15-3.7 T and Fig. 5c B_SO = 1-10 T (11.4 nm film) and 1-3 T for the others. B_SO exceeds B_phi at all temperatures below 50 K. This is the fit output; it is blocked by D-02, since the fit is not shown to be a quantum correction.

**Literature.** None used.

**Alternatives.** As D-01, D-02.

**Standard practice.** P-30, P-48.

**Strongest reading.** As parameters of the fit, B_SO > B_phi; their meaning as relaxation rates is not established.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-02
- **Basis:** paper: Fig. 5b-c
- **Would settle it:** See D-02.

### D-05: Phase-coherence length of about 35 nm

**Claim (verbatim).** "At T = 10 K, the extracted phase coherence length reaches lϕ ∼ 35 nm—comparable to the ∼ 22-nm film thickness—before declining sharply to ∼ 10 nm at 50 K." (Sec. III.B, p. 8; Fig. 5e)

**Internal evidence.** l_phi = sqrt(hbar/(4 e B_phi)): B_phi = 0.15-0.2 T gives 29-33 nm, 3.7 T gives 6.7 nm. This reproduces Fig. 5e (28-35 nm at low T, 7-10 nm at 50 K). The text says l_phi 'reaches about 35 nm' at 10 K; the data (Fig. 5e) are flat or slightly lower (about 29-33 nm) at 2-7 K, so l_phi does not keep rising on cooling. As arithmetic the numbers agree with the fits. For 32.5 and 41.2 nm films l_phi is below or about the thickness, so the 2D assumption fails for them.

**Literature.** None used.

**Alternatives.** As D-01.

**Standard practice.** P-21 (recomputed), P-30.

**Strongest reading.** The quoted lengths follow from the fitted fields; they are lengths of a fit, not shown to be phase-coherence lengths.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** D-02
- **Basis:** paper: Fig. 5b, 5e (recomputed)

### D-06: l_phi exponent and e-e dephasing

**Claim (verbatim).** "Above 10 K, the phase coherence length (lϕ ) exhibits a power-law temperature dependence, lϕ ∝ T −p , with an extracted exponent of p = 1/2 [see Fig. 5(e)]. This scaling indicates that electron-electron (e–e) scattering, rather than electron-phonon (e–ph) scattering, is the dominant dephasing mechanism in this temperature regime [58]." (Sec. III.B, pp. 8-9; Fig. 5e)

**Internal evidence.** Fig. 5e shows l_phi at five temperatures (10, 15, 20, 30, 50 K) and a T^-0.5 line; no exponent uncertainty is given and the points below 10 K lie below the extrapolated line. p = 1/2 is the 2D electron-electron (Nyquist) value; for a film thicker than l_phi (32.5 and 41.2 nm here) the 3D value is 3/4. Whether the low-temperature saturation is from heating or from the fit is not discussed.

**Literature.** [58] (C-010) is cited for the exponent; only its abstract was seen and it does not settle the statement (access abstract, unverified).

**Alternatives.** A temperature-dependent classical background absorbed into B_phi; heating.

**Standard practice.** P-53; fit uncertainties.

**Strongest reading.** B_phi rises with temperature and the fitted l_phi falls roughly as T^-1/2 between 10 and 50 K; assigning dephasing mechanism is not established.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** D-02
- **Basis:** paper: Fig. 5e; C-010
- **Would settle it:** Exponent with uncertainty over a wider range.

### D-07: l_phi above film thickness shows quality

**Check.** Fig. 5e: l_phi exceeds the thickness only for the 22.3 nm film near 10 K (about 35 nm versus 22 nm); for the 32.5 and 41.2 nm films it is at or below the thickness (about 30-35 nm versus 32.5 and 41.2 nm). The coherence length is set by inelastic scattering and does not by itself measure structural quality. It adds nothing to A-01. Unsupported as an inference.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** D-05
- **Basis:** paper: Fig. 5e

### D-08: alpha_R = 1.2e-12 eV m

**Claim (verbatim).** "The calculated value is αR = 1.2 × 10−12 eV · m" (Sec. III.B, p. 8-9; Fig. 5f)

**Internal evidence.** The relation alpha_R = hbar^2/(2 m l_SO) is quoted without the effective mass m, and no value is given for m. With hbar^2/(2 m0) = 3.81e-20 eV m^2 and l_SO = 10 nm, alpha_R = 1.2e-12 eV m needs m = 3.2 m0 (2.5 m0 for 12.8 nm, 8 m0 for 4 nm). So the headline number depends on an unstated mass between about 2.5 and 8 m0 and on l_SO (4-12 nm, Fig. 5f, different for each film and non-monotonic with T). No uncertainty is stated. l_SO is itself from the fit D-02.

**Literature.** [59] (C-002) obtains alpha_R by a different route: tau_so^-1 = (Delta_so/hbar)^2 tau_p/2 (D'yakonov-Perel), Delta_so = 2 k_F alpha_R, with m = 2.76 m0 from a cited source. The paper cites [59] as comparator without using its relation. The abstract of [30] (C-003) reports 9.9e-13 eV m for STA films, so the value 1.2e-12 is not a new magnitude.

**Alternatives.** A bulk or Elliott-Yafet origin of l_SO would give a different relation between l_SO and alpha_R.

**Standard practice.** Tier 3: the alpha_R must come with its mass, its uncertainty, and a test that D'yakonov-Perel scaling holds (tau_so versus tau_p) as in [59] (P-2, P-3, P-30).

**Strongest reading.** alpha_R in the 1e-12 eV m range is what the relation gives for m about 3 m0 and l_SO about 10 nm; the inputs are not given and the l_SO is not validated.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** D-02, D-09
- **Basis:** paper: Sec. III.B (no effective mass), Fig. 5f; C-002; C-003
- **Would settle it:** Effective mass, tau_so versus tau_p, and uncertainties.

### D-09: Interfacial Rashba parameter from WAL

**Claim (verbatim).** "Analysis of the WAL data using the Hikami-Larkin-Nagaoka model yields a giant interfacial Rashba spin-orbit coupling parameter of αR ≈ 1.2×10−12 eV·m" (Abstract; Sec. III.B)

**Internal evidence.** The WAL fit is applied to a film of 11-41 nm in parallel with a substrate. By the paper's own Hall fit (Fig. 6c-d) the interfacial channel has n_2DEG x mu_2DEG x e = 1.6e-19 x 3.2e13 x 3050 = 1.6e-2 S at 2 K for 11.4 nm, against a measured sheet conductance of about 32 S (rho0 3.5e-8 Ohm cm, t 11.4 nm, Table S1): the interface would carry about 0.05% of the current. A WAL correction of 45% of the total conductance (D-01) cannot come from it. l_SO is almost independent of thickness (about 4-12 nm for 11.4-41.2 nm films, Fig. 5f), as expected for a bulk or film property as much as an interface one. No gating, tilted-field or spin-resolved data identify a Rashba (interfacial inversion-asymmetry) mechanism over bulk 5d spin-orbit scattering.

**Literature.** [30] (C-003, abstract) derives the Rashba parameter from WAL in STA films on 'insulator substrates' (the substrate is not named in the abstract); [59] (C-002) demonstrates a D'yakonov-Perel scaling to argue Rashba. This paper shows neither.

**Alternatives.** Elliott-Yafet or bulk D'yakonov-Perel scattering from strong Ta 5d spin-orbit coupling in the film; strain-induced bulk inversion asymmetry; the substrate.

**Standard practice.** Interface Rashba claims in oxides normally show gate tuning of alpha_R or l_SO, or a scaling of tau_so with tau_p (C-002); neither is present.

**Strongest reading.** A spin-orbit scattering length of the fitted film-plus-substrate conductance is claimed; assigning it to a Rashba interaction at the STA/STO interface is not shown.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** D-01, D-02, D-08
- **Basis:** paper: Fig. 5f, Fig. 6c-d, Table S1; C-002; C-003
- **Would settle it:** Gate or thickness dependence of l_SO; tau_so versus tau_p; comparison with a film on an insulating substrate.

### D-10: Observation of Rashba spin splitting

**Claim (verbatim).** "we report the observation of giant Rashba spin splitting" (Abstract; title)

**Internal evidence.** No measurement of a spin splitting is reported: no spin-resolved or angle-resolved photoemission, no Shubnikov-de Haas or beating pattern, no spin-torque or spin-pumping result. The only link is the WAL-derived alpha_R (D-08, D-09), from which a splitting 2 k_F alpha_R could be computed; the paper does not compute it, nor give k_F or the carrier density of the channel to which it applies.

**Literature.** None used.

**Alternatives.** No spin splitting at all: strong spin-orbit scattering in a heavy-element film.

**Standard practice.** Tier 3: a spin splitting is claimed to be observed; it needs a probe that measures it (P-16, P-17).

**Strongest reading.** Spin-orbit scattering is inferred, in a fit that is not validated; a spin splitting is not observed.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** D-09
- **Basis:** paper: Sec. III.B (no spin-splitting measurement)
- **Would settle it:** Spin- and angle-resolved photoemission or SdH beating on a film of the same kind.

### D-11: Among the highest alpha_R in oxide interfaces

**Claim (verbatim).** "ranking among the highest reported for oxide heterointerfaces" (Abstract; Sec. III.B p. 9; Fig. 5d)

**Internal evidence.** Fig. 5d plots alpha_R in eV nm: STA/STO (this work) about 1.2e-3; SrNbO3/STO about 9e-4; SrIrO3/STO about 5e-5; Al/KTO about 7e-3; EuO/KTO about 9e-3; CaZrO3/STO about 1.2e-2; LaAlO3/STO about 2e-3; and several semiconductor systems (up to 1e-2). Of the six oxide interfaces besides STA, four lie above STA in the paper's own figure. The text itself says the value is 'comparable' to the SrNbO3 value, and the abstract of [30] (C-003) already reports 9.9e-13 eV m for STA films, 'comparable to the LaAlO3/SrTiO3 interface'.

**Literature.** [30] (C-003, abstract): 'The Rashba parameter, reaching up to 9.9 x 10-13 eV m, is the highest among metallic oxides and is comparable to the LaAlO3/SrTiO3 interface'. That statement is about metallic oxide films, not interfaces.

**Alternatives.** Not applicable.

**Standard practice.** A superlative comparison needs a table with the same definition of alpha_R in every entry (P-19, P-22).

**Strongest reading.** alpha_R of the order of 1e-12 eV m is similar to that of other oxide films and interfaces and lower than several oxide interfaces shown in Fig. 5d.

- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** D-08
- **Basis:** paper: Fig. 5d; C-003

### D-12: Comparable to SrNbO3 value

**Check.** [59] (C-002, full text) reports Rashba parameters of order 1e-12 eV m for SrNbO3 films. [30] (C-003, abstract) reports 9.9e-13 eV m for SrTaO3 films, not SrNbO3, so '[30, 59] ... SrNbO3' misattributes [30]. The magnitude comparison is fair (9.9e-13, order 1e-12); the exact figure 1.0e-12 was not found in the part of [59] read.

- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** Medium
- **Blocked by:** D-08
- **Basis:** C-002; C-003

## Group D summary

- Verdicts: 0 Supported, 3 Partially Supported, 7 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-02, D-05, D-08, D-09, D-11
- Registry changes made in this phase: none
