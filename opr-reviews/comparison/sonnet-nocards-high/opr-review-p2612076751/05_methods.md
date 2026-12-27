# Phase 5: Methods deep-dive

Ten topics. Quantities and fits are the paper's own unless a calculation is named; recomputations are listed in `07_verification.md`, Section 2. "Unverified judgement" marks a standard that rests on the reviewer's own derivation and not on an opened source.

## Topic 1: Sample growth and characterization

**What the paper does.** Bi-flux single crystals; Laue patterns and EDS at several points on one crystal, giving Dy:Pt:Sb = 31.3:35:33.7 (Sec. II.A; Fig. S1). No powder or single-crystal diffraction refinement, no lattice parameter, no check for Bi inclusions or site disorder. The DFT section uses a lattice parameter from geometry optimization whose value is not stated.

**What standard practice requires.** Structure and disorder are normally established by diffraction with refinement, because half-Heusler rare-earth compounds are prone to antisite disorder; a neighbouring compound, HoPtSb, was reported to show "significant atomic disorder" [C-008] (abstract only).

**Assessment.** Gap. The Dy deficiency (-2.0 at.%, about 6% of the Dy site) is at the level that could matter for a low-carrier material with n of about 1e18 cm^-3, and no uncertainty is given.

**Claims affected.** A-01, F-03; indirectly all transport claims (B-group, C-group).

**What would close it.** Powder or single-crystal XRD with refinement of site occupancies, an EDS error estimate over several crystals, and the lattice parameter used in the DFT.

## Topic 2: Magnetization and heat capacity

**What the paper does.** SQUID magnetization (Curie-Weiss fit 100-300 K, M(B) to 7 T, dM/dB) and PPMS heat capacity from 0.5 K with field (Sec. III.A; Fig. 1; Figs. S1-S2). TN is read from a cusp in chi at about 2.2-2.3 K and a lambda peak in C near 2.0-2.1 K.

**What standard practice requires.** A Curie-Weiss moment must follow from the plotted fit; a free-ion comparison uses the Hund's-rule moment of the ion (g sqrt(J(J+1)) = 10.65 muB for Dy3+) and a saturation moment of g J = 10 muB; a phase boundary should be located by more than one measurement (unverified judgement, general practice).

**Assessment.** Mixed. Sound: two independent probes (chi and C) agree on the ordering near 2 K (A-02, A-07), the broad hump near 8 K is plausibly crystal-field and the paper cites a precedent [C-005]. Gap: the plotted fit line in Fig. 1(b) corresponds to about 9.7 muB, not 10.41 muB (A-03), and the free-ion comparison quotes 10.48 muB where 10.65 (Hund) or 10 (saturation) is the relevant number (A-05); 5.7 muB at 7 T is described as approaching saturation; no hysteresis or temperature-dependent M(B) is shown to settle the nature of the 0.8 T crossover (A-06). The fields at which order is suppressed are given as about 3 T in one place and 4-5 T in another (A-09).

**Claims affected.** A-02 to A-09; the 0.8 T scale matters for B-11 and the 3-5 T scale for C-07.

**What would close it.** Show the fit with its range and uncertainty, state which moment was used for the comparison, add M(B) at several temperatures with both field sweep directions, and give the field at which C(T) order disappears with its criterion.

## Topic 3: Resistivity, magnetoresistance and Hall measurements: geometry and normalization

**What the paper does.** Four-probe measurements from 2 to 300 K in fields to 9 T for rho(T), TMR, LMR and the Hall effect (Sec. II; Sec. III.B; Fig. 2). The text calls the behavior semiconductor-like. MR is stated to be symmetrized and Hall data antisymmetrized; sample dimensions, current, contact geometry and the uncertainty of the absolute resistivity are not given.

**What standard practice requires.** Absolute resistivity needs a stated sample geometry and its uncertainty (unverified judgement, general practice).

**Assessment.** Mixed. Sound: the measured MR features are as the text says (B-04, B-05, B-06, B-10): a rise to about 1 T, a fall, and an upturn above about 4 T confined to 2-2.5 K. Gap: rho(T) has a maximum near 35 K and falls on cooling below it, so "semiconductor-like" holds above 35 K only (B-02); no activation fit is given (B-03). The weak-antilocalization fit uses four field points and two free parameters per curve, with alpha near 1e6 (B-07), inside the field range of the metamagnetic crossover. The chiral-anomaly alternative is argued against with the data themselves (B-08).

**Claims affected.** B-01 to B-10.

**What would close it.** State sample dimensions, current and contact geometry; fit rho(T) over a stated range; fit the low-field MR over a range that stays below the 0.8 T crossover with the number of points stated.

## Topic 4: Multiband Hall analysis

**What the paper does.** Two- and three-band Drude fits to the Hall conductivity sigma_xy only, at 2-300 K, with band count 3 at 2 K and 2 at higher temperatures (Sec. III.B; Sec. S3; Fig. S3). Fit parameters are listed in the supplement.

**What standard practice requires.** A carrier decomposition should reproduce the zero-field conductivity and the field dependence of sigma_xx and sigma_xy (or rho_xx and rho_xy) together; the number of bands should be justified by a fit-quality comparison; and in a magnetic material an anomalous Hall contribution is considered (unverified judgement, P-22 and P-23).

**Assessment.** Gap. Recomputing from the S3 parameters (Section 2 of `07_verification.md`): the zero-field resistivity is 0.65 mOhm cm against 4.3 mOhm cm measured at 2 K (factor 6.6), and the model MR at 9 T is about +520% against about -2% measured; the model sigma_xy at 9 T does match Fig. S3 (B-12). The single-band Hall slope gives n of about 1.3e18 cm^-3 and mu_H of about 1100 cm^2/Vs, consistent with the plotted Hall data (B-14, Supported). The low-field Hall dip coincides with the 0.8 T metamagnetic field (B-11) and the change from three bands to two between 2 and 4 K is not tested (B-13, blocked by B-12).

**Claims affected.** B-11, B-12, B-13, B-14; F-01 through the multiband claim.

**What would close it.** Fit rho_xx, rho_xy and sigma_xx, sigma_xy jointly with common parameters; compare two and three bands by a stated fit measure; add a magnetization-proportional anomalous term using the measured M(B).

## Topic 5: Angular magnetoresistance: geometry, symmetry and harmonic fitting

**What the paper does.** Polar and Cartesian plots of rho(theta) at several fields at 2 and 4 K (Fig. 3; Figs. S4-S5), fitted with a constant plus two- and four-fold terms with phases (Eq. 2). The abstract states that both components change sign near 4 T.

**What standard practice requires.** The current direction, rotation plane and crystal axes should be stated unambiguously; harmonics allowed by the symmetry for that geometry should be identified before interpretation; the sign of a harmonic amplitude is not meaningful unless the phase is fixed, since a negative amplitude is the same as a pi shift (unverified judgement: the reviewer's own symmetry argument, not a cited source).

**Assessment.** Gap. The plane is called (010) in the text, (001) in the Fig. 3 caption and differs again in Figs. S4-S5 (C-02). For a cubic crystal with the field rotated in a plane perpendicular to the current, a two-fold term is expected to be forbidden (own derivation, "unverified judgement"), so its presence is itself a finding that the paper does not discuss (C-01). The fits are good at 4 K but miss extra peaks at 2 K above 4 T (C-06). Fig. S4(c) shows C4 changing sign near 4 T at 2 K (C-03, Supported) while C2 stays negative at every field, contradicting the abstract's "both" (C-04). The 4 T coincidence with the MR upturn is within about 1 T and is absent at 4 K (C-08).

**Claims affected.** C-01 to C-08; B-09; F-01.

**What would close it.** State the geometry once and identically, report the phases with their uncertainties, repeat on a second crystal with the current along another axis, and compare the angular dependence above and below TN.

## Topic 6: Infrared reflectivity, Kramers-Kronig analysis and Drude-Lorentz fitting

**What the paper does.** Reflectivity from 130 to 18000 cm^-1 at temperatures between about 5 and 295 K (Figs. 4-5); Kramers-Kronig transformation with a stated high-frequency extension (the low-frequency extrapolation is not stated) to obtain sigma1; a Drude-Lorentz fit that gives plasma frequency and scattering rate; Eq. 3 relating sigma_dc to these; a loss-function analysis and a T^2 test of the Drude weight (Sec. III.D; Figs. 4-5; Fig. S6).

**What standard practice requires.** The low-frequency window must reach below the energy scales used in the interpretation (the Drude width, the Pauli-blocking edge 2 mu) before a linear or power-law sigma1 is excluded; the reference method and extrapolation choices should be stated; scaling tests of the Drude weight are made in the regime where they apply [C-001, C-002, C-003, C-004].

**Assessment.** Mixed. Sound: the reflectivity and the screened plasma frequencies (29 and 34.5 meV, equal to 234 and 278 cm^-1) are as stated (D-01, D-03, D-04), and the opposite trend to GdPtBi is correctly reported (D-07). Gap: GdPtBi shows a linear sigma1 only with the chemical potential near the node and a very small Drude weight [C-001], whereas for DyPtSb the Drude weight implies a Fermi energy of about 20 meV (own estimate, Section 2 of `07_verification.md`), so the absence of linearity above about 400 cm^-1 does not exclude band crossings (D-05, D-06). The T^2 law applies for T above the chemical-potential scale [C-002, C-003], here about 240 K, so a test over 5-295 K cannot discriminate (D-10). Eq. 3 reproduces the plotted optical sigma_dc, but the optical decrease between 295 and 35 K (21%) is smaller than the transport one (46%) and the low-temperature upturn is missed (D-08). The "narrow-gap" comparison references were available as abstracts only (D-13, Cannot Evaluate), and Fig. S6 puts the gap at about 2.5 eV, not 27 meV (D-12).

**Claims affected.** D-01 to D-13; F-01.

**What would close it.** Extend the window to below 50 cm^-1 (or add THz measurements), show the extrapolation sensitivity of sigma1 and the Drude-Lorentz fit with parameter uncertainties, and compare with the sigma1 computed from the band structure.

## Topic 7: Electronic-structure calculations

**What the paper does.** VASP calculations with GGA, MBJ and GGA+U (Ueff = 8 eV) for the nonmagnetic and ferromagnetic states (Sec. IV; Figs. 6-8; Fig. S7). The antiferromagnetic ground state that was measured is not calculated.

**What standard practice requires.** The band order of half-Heuslers is sensitive to the functional and the lattice parameter, so results are presented as a range [C-009, C-010] (abstracts only); the magnetic state calculated should be the state measured, or the difference should be stated; the treatment of the Dy 4f electrons should be given (unverified judgement, general practice).

**Assessment.** Mixed. Sound: the computed results are reported as computed and the GGA inversion and MBJ gap are both shown (E-01, E-03, E-04). Gap: no measured gap selects between the 27 meV (MBJ), zero (GGA) and 0.25 eV (1% strain) outcomes (E-02, F-02); the FM-phase band shifts are not connected to the angular transport (E-05 Supported as a calculation, E-06 Unsupported as an explanation); a calculated sigma1 is not provided for the comparison with optics (E-07); only one Ueff is shown (E-08).

**Claims affected.** E-01 to E-09; F-02, F-04.

**What would close it.** State the lattice parameter and the 4f treatment in the nonmagnetic calculation; calculate the AFM state; compute sigma1 and the Fermi surface cross-sections for the measured geometry.

## Topic 8: Statistics and uncertainty

**What the paper does.** Almost no uncertainty is reported: none on TN, mu_eff, theta_P, EDS composition, the Hall and HLN fit parameters, the C2 and C4 amplitudes or the sample dimensions; the optical parameters in Fig. 5(b) carry error bars. The number of crystals behind each measurement is not stated. Fits are chosen by eye (two versus three bands, harmonic truncation).

**What standard practice requires.** Fit parameters with uncertainties, the number of independent samples, and a stated fit-quality measure for model choice (unverified judgement, general practice; the core cards C-UNCERTAINTY and C-STATISTICS).

**Assessment.** Gap. It does not by itself falsify a result, but it removes the means to judge three of the headline claims (the 4 T sign change, the three-band choice, and the optics-transport agreement).

**Claims affected.** A-03, B-07, B-12, B-13, C-03, C-06, D-08.

**What would close it.** Give uncertainties from the fits and a second crystal, and show the effect of the fit range on the key parameters.

## Topic 9: Consistency between techniques

**What the paper does.** Compares scales across magnetization, heat capacity, transport, optics and DFT.

**What standard practice requires.** The same quantity should have the same value wherever it appears, and independent probes should agree in scale.

**Assessment.** Mixed. Agrees: TN from chi and C (A-02), the optical and transport sigma_dc at room temperature to within the same order (26% below, Section 2 of `07_verification.md`), and the single-band Hall estimate against the plotted Hall data. Disagrees: mu_eff against Fig. 1(b) (A-03), the sign-change statement against Fig. S4(c) (C-04), the 2.5 eV and 27 meV gaps (D-12), the measured and S3-model resistivity (B-12), the geometry labels (C-02), and the 3 T and 4-5 T suppression fields (A-09). The 4 T scale appears in C(T), TMR and C4(B) at 2 K, but at 4 K the angular crossover has no MR upturn (C-08), and no probe sensitive to the electronic structure is used (C-07).

**Claims affected.** A-03, A-09, B-12, C-02, C-04, C-07, C-08, D-08, D-12.

**What would close it.** A single table of every shared quantity with source figure, and a measurement that probes the Fermi surface directly (quantum oscillations, field-dependent Hall in the AMR geometry, or ARPES).

## Topic 10: Availability of data, code and supplementary material

**What the paper does.** No data or code availability statement; supplementary material is provided (Sections S1-S6) and was read.

**What standard practice requires.** The data behind the main figures and the analysis inputs (fit parameters, KK extrapolation, DFT inputs) should be obtainable (core card C-AVAILABILITY).

**Assessment.** Gap. Fit equations and parameters are given for the Hall analysis (S3) and the optics (Eq. 3), which allowed recomputation; the DFT inputs, the Kramers-Kronig extrapolation and the harmonic-fit phases are not given.

**Claims affected.** B-12 (recomputable); C-03, D-08, E-01 (not recomputable).

**What would close it.** A data availability statement and a deposit of the raw curves behind Figs. 2, 3, 4 and S3-S4.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability stated | departs | Topic 10 |
| P-2 | Analysis repeatable from description | departs | Topics 5, 6, 7, 10; B-12, D-08, E-01 |
| P-3 | Uncertainty on reported quantities | departs | Topic 8; A-03, C-03 |
| P-4 | Uncertainty propagated to derived quantities | departs | Topics 4, 8; B-12, D-08 |
| P-5 | Calibration and geometry factor | departs | Topic 3; B-01 (dimensions and contacts not given) |
| P-6 | Comparison where effect should be absent | departs | Topics 4, 5; B-09, C-07 (no non-magnetic analogue, no T above TN angular scan beyond 4 K) |
| P-7 | Ordinary alternatives tested | departs | Topics 3, 4; B-09, B-11, C-07 |
| P-8 | Processing steps described | departs | Topics 3, 6; B-07, D-04 |
| P-9 | Raw next to processed data | complies | Topic 6: R(omega) and sigma1 are both shown (D-01, D-04); B-04 |
| P-10 | Robustness to processing choices | departs | Topics 4, 5, 6; B-07, C-06, D-10 |
| P-11 | More than one independent probe per headline claim | departs | Topic 9; C-07, F-01 |
| P-12 | Abstract matches specific results | departs | Topic 5; C-04, B-11, F-01 |
| P-13 | Values beyond established limits | complies | Topic 2: no reported value exceeds the Dy3+ saturation moment (10 muB) or an established limit (A-05); the free-ion value is misquoted, which is a consistency matter |
| P-14 | Same value wherever it appears | departs | Topic 9; A-03, A-09, C-02, D-12 |
| P-15 | Derived numbers recomputable | departs | Topics 2, 4, 6; A-03, B-12; D-08 (Eq. 3 recomputes) |
| P-16 | Figures show what the text says | departs | Topic 5; C-04, A-03 |
| P-17 | Separate figures show different data | not enough detail to tell | Topic 5; C-02 (Fig. 3 and Fig. S4 appear to show the same data in two forms; not stated explicitly) |
| P-18 | Number of independent samples | departs | Topic 8; not stated |
| P-19 | Effect sizes with uncertainties | departs | Topic 8; B-13, B-07, C-03 |
| P-20 | Disclosure of exclusions and comparisons | departs | Topic 8; fields and temperatures shown are a selection (C-08) |
| P-21 | Scatter consistent with the stated measurement | departs | Topics 3, 5; B-07 (four-point fits), C-06 |
| P-22 | Multiband Hall: joint fit and anomalous term | departs | Topic 4; B-11, B-12 |
| P-23 | Band count justified, parameters smooth | departs | Topic 4; B-13 |
| P-24 | AMR geometry and symmetry-allowed harmonics | departs | Topic 5; C-01, C-02 |
| P-25 | Window below 2 mu for linear sigma1 | departs | Topic 6; D-05, D-06 |
| P-26 | T^2 Drude-weight test in the right regime | departs | Topic 6; D-10 |
| P-27 | DFT functional dependence, magnetic state, 4f | departs | Topic 7; E-02, E-05, E-08 |

## Effect on verdicts

No verdict changed.
