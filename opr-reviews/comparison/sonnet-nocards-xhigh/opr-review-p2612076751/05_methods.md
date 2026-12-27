# Phase 5: Methods deep-dive

Ten topics. Page and figure locations follow the registry. No sub-agent was used; the same agent that wrote Phases 0-4 wrote this phase.

## Topic 1: Sample growth and characterisation

**What the paper does.** Bi-flux growth from an arc-melted precursor with 10% extra Sb, Dy:Pt:Sb:Bi = 1:1:1:15, 1100 C for 48 h, cooled to 700 C at 2 C/h, centrifuged (Sec. II.A, p. 2); EDS composition Dy:Pt:Sb = 31.3:35:33.7; Laue pattern along [001] (Fig. S1(b)); crystals about 1 mm (Fig. S1(d)).

**What standard practice requires.** For a low-carrier compound (n about 1e18 cm^-3) a diffraction check of phase purity and lattice parameter, a stated EDS accuracy, and site-order information. An isostructural rare-earth platinum antimonide (HoPtSb) was reported to have significant atomic disorder that dominates its transport [C-028] (abstract only).

**Assessment.** Gap. Composition and Laue orientation are shown and adequate for orientation and for "close to nominal" (A-01). No lattice parameter, powder diffraction, number of crystals or Bi-flux inclusion check is given, so the carrier densities and the 4 K to 2 K changes cannot be tied to a defined sample.

**Claims affected.** A-01 (stands), B-09, B-11, F-01, G-02 (indirectly).

**What would close it.** Powder or single-crystal XRD with lattice parameter and refinement, EDS with points, standards and accuracy, and the number of crystals per measurement.

## Topic 2: Magnetometry and heat capacity

**What the paper does.** MPMS chi(T) at 5 mT and 0.1 T with B parallel [001], Curie-Weiss fit over 100-300 K, M(B) to 7 T, relaxation heat capacity down to 0.5 K in field (Sec. II.A, III.A; Fig. 1).

**What standard practice requires.** Measurements along more than one axis for a cubic antiferromagnet with CEF anisotropy; a lattice reference to extract the magnetic heat capacity and entropy (as done in HoPdBi [C-011]); the saturation moment g*J as the benchmark for M(B) (P-41).

**Assessment.** Sound for the ordering temperature, Curie-Weiss moment, metamagnetic anomaly and the field suppression of T_N (A-02, A-03, A-05, A-07). Gaps: the effective moment is used as the saturation benchmark (A-04); the Schottky attribution has no lattice subtraction (A-06, optional); no M(B) or C(T,B) resolution near 4 T to place the AFM boundary (F-02). The field scales (0.8, about 3, about 4 T) are described in different places with different labels of the magnetic state.

**Claims affected.** A-04, A-06, F-02.

**What would close it.** M(B) along [001], [011], [111] at 2 K with dense fields through 3-5 T; heat capacity with a non-magnetic reference; neutron or magnetostriction data across 3-5 T.

## Topic 3: Transport measurement and geometry

**What the paper does.** Four-probe AC on (001)-surface crystals with silver epoxy and 50-micron wires, PPMS with rotator, 2-300 K, to 9 T; MR symmetrised and Hall antisymmetrised (Sec. II.A). The caption of Fig. 2 states I perpendicular to B parallel [001] for rho(T), TMR and Hall, and I parallel B for the LMR.

**What standard practice requires.** Sample dimensions, contact separation and geometric-factor uncertainty; current and frequency; the number of samples; alignment accuracy for angular work.

**Assessment.** Gap. The symmetrisation is described, which is the main correction needed. Sample dimensions, geometric-factor error, current density and the number of crystals are not given, so absolute resistivities (used in the optical comparison and in the check of the Hall parameters) carry an unstated error. A geometric-factor error of tens of per cent would not remove the factor 6.6 found in B-11 but would affect the 8-28% differences in D-04.

**Claims affected.** B-01, B-04, B-11, D-04.

**What would close it.** Report dimensions, contact geometry, geometric-factor uncertainty and the number of crystals; repeat on a second crystal.

## Topic 4: Multiband Hall and magnetoresistance analysis

**What the paper does.** sigma_xy = rho_xy/(rho_xx^2 + rho_xy^2) fitted with the semiclassical multiband sum (Eq. S2); two bands for 4-50 K, three bands at 2 K; the parameters are quoted (SM S3, Fig. S3). Nothing is fitted to sigma_xx or to the MR; the MR is discussed qualitatively (Sec. III.B).

**What standard practice requires.** Joint fit of rho_xx(B) and rho_xy(B) with one parameter set, with uncertainties and a justification of the number of bands; the zero-field conductivity must equal e*sum(n_i mu_i); a magnetisation-driven Hall term must be considered in a magnetic metal [C-026] (abstract only).

**Assessment.** Gap with a decisive internal inconsistency: the 2 K parameters give a zero-field conductivity about 6.6 times the measured value and MR(9 T) of about +520% against -3% measured (07_verification, calculations 1 and 2); the 4 K and 8 K values (read from Fig. S3(f), approximate) give 2.0 and 2.9 times the measured conductivity and positive MR where the measured MR is negative. The change from two to three bands between 4 K and 2 K is a model choice made by fit quality. No anomalous Hall term is considered although the compound has large Dy moments, a metamagnetic step and sister compounds with a large anomalous Hall effect [C-014], [C-018].

**Claims affected.** B-06, B-09, B-10, B-11, B-12, F-01, F-05, G-01, G-02.

**What would close it.** A joint rho_xx/rho_xy fit with uncertainties and a magnetic term, with M(B) at the same temperatures.

## Topic 5: Angular magnetoresistance

**What the paper does.** rho(theta) at 2 K and 4 K for 2, 3, 4, 5, 7, 9 T (polar plots, Fig. 3; Cartesian, Fig. S4), fitted with C_0 + C_2 cos(2 theta + phi_2) + C_4 cos(4 theta + phi_4); amplitudes in Fig. S4(c),(d); maps in Fig. 3(n),(o).

**What standard practice requires.** A single, consistent description of current, rotation plane and crystal axes; a symmetry check of the allowed harmonics; amplitudes and phases with uncertainties; field resolution fine enough to locate a reported field scale; a comparison in which the effect is absent.

**Assessment.** Gap. Text, caption and SM describe different planes and currents (C-01). For a cubic crystal with I along a cube axis and B rotating in the plane perpendicular to I, a 90-degree period (only 4n-fold harmonics) is expected by symmetry (recalled, not from an opened source); the strong two-fold term at 4 K (above T_N) is consistent with a plane that contains I, as the caption states, and in that case the two-fold amplitude would track the longitudinal-minus-transverse MR difference (C-08). The amplitudes show C_4 changing sign near 4 T but C_2 not (C-05, C-06). Six field values limit the position of the 4 T scale to plus or minus 1 T; the 4 K data show the same crossover above T_N (C-07).

**Claims affected.** C-01 to C-08, E-06, F-01, F-02, F-03.

**What would close it.** State the geometry for each dataset; amplitudes, phases and uncertainties at finer fields and several temperatures through T_N; scans with B perpendicular to and containing I.

## Topic 6: Weak antilocalization analysis

**What the paper does.** HLN fit of the longitudinal magnetoconductivity below 0.5 T at 2, 4, 8 and 15 K, with four points per temperature, giving alpha of about 1e6 and L_phi from about 100 nm to about 50 nm (SM S2, Fig. S2).

**What standard practice requires.** HLN is a two-dimensional formula with alpha of one half per channel; for a bulk crystal the thickness normalisation or a three-dimensional form must be stated; bulk-band contributions make the interpretation ambiguous [C-027] (abstract only), and the cited HoPdBi paper reports alpha of order 1e4 and attributes it to bulk conduction [C-011].

**Assessment.** Gap. The prefactor has no units, the fit range approaches the 0.8 T metamagnetic step and the MR maximum, and the cusp persists at higher temperatures. Magnetic scattering and classical orbital MR are not excluded (B-07).

**Claims affected.** B-07.

**What would close it.** Angle-dependent low-field MR, thickness normalisation, and a fit including a magnetic-scattering term.

## Topic 7: Infrared reflectivity, Kramers-Kronig analysis and Drude-Lorentz fits

**What the paper does.** Reflectivity 130-18000 cm^-1 with a gold reference, Kramers-Kronig analysis (Tanner routines [C-020]), Drude-Lorentz fits with RefFIT [C-021]; one Drude term, two phonons, Lorentz terms L1-L3 and L4*; sigma_dc from Eq. (3) compared with transport (Sec. II.A, III.D; Figs. 4, 5).

**What standard practice requires.** The low- and high-frequency extrapolations stated, since the plasma edge (233-278 cm^-1) lies close to the lowest measured frequency (130 cm^-1) and phonon modes (130-150 cm^-1); a fit-parameter table with epsilon_infinity and uncertainties; for a linear-sigma_1 test, Drude and phonon subtraction and the Pauli-blocking threshold, which for a doped Dirac system (n about 6e17 cm^-3) lies near 2000 cm^-1 [C-024], with the low-carrier GdPtBi benchmark measured over 50-800 cm^-1 [C-001].

**Assessment.** Mixed. Sound: the reference measurement is described, the plotted spectra are shown with the fit and its components (Fig. 4(b) inset), Eq. (3) reproduces the plotted optical sigma_dc from the plotted omega_p and gamma (135 against 133 S/cm at 5 K; 159 against 162 at 295 K), and the plasma frequencies in text and figure agree. Gaps: extrapolations, epsilon_infinity (implied 27) and parameters are not tabulated; one Drude term serves all temperatures although the Hall analysis needs several carrier types at 2 K; the comparison with GdPtBi mis-states magnitudes (D-06); Pauli blocking is not considered (D-08).

**Claims affected.** D-01, D-04, D-05, D-06, D-07, D-08, D-09, D-10, D-11, D-12.

**What would close it.** A parameter table, stated extrapolations, a two-Drude-term fit, and an estimate of 2E_F.

## Topic 8: First-principles calculations

**What the paper does.** VASP, GGA and MBJGGA, U_eff = 8 eV on Dy 4f, spin-orbit coupling, 600 eV cutoff, 16x16x16 k-mesh; nonmagnetic and ferromagnetic phases; 1% lattice compression; magnetisation along [001], [011], [111] (Sec. II.B, IV; Figs. 6-8, S7).

**What standard practice requires.** The lattice parameter and its comparison with experiment, since half-Heusler band order depends strongly on lattice parameter and functional [C-013], [C-015] (abstract only); the 4f treatment and occupations; the actual ground state (AFM); a calculated observable to compare with experiment.

**Assessment.** Gap. Results are reported for several functionals and lattice parameters and the paper states the sensitivity, which is a candid presentation (E-02, E-03, E-04). Missing: lattice parameter, AFM calculation, U dependence shown (E-07), the 4f treatment in the nonmagnetic phase, and any transport or Fermi-surface calculation (E-06, E-08).

**Claims affected.** E-01 to E-10, F-01.

**What would close it.** State lattice parameters; add the AFM structure and a U series; compute rho(theta) or Fermi-surface cross-sections.

## Topic 9: Statistics, uncertainty and consistency between techniques

**What the paper does.** No uncertainties appear on any fitted or derived quantity (T_N, mu_eff, theta_P, n, mu, C_2, C_4, omega_p, gamma, L_phi) except error bars on omega_p and omega_p^scr in Fig. 5(b); the number of crystals is not stated.

**What standard practice requires.** Uncertainties with their origin on every fitted quantity and propagation into derived values; consistency of the same quantity across text, figures and SM.

**Assessment.** Gap. Cross-technique checks that can be made from the paper's numbers give: transport and optical sigma_dc of the same order, differing by 8-28% (D-04); optical n/m* consistent with the Hall density for m* of about 0.1 m_e; Hall-fit conductivity and MR inconsistent with measured (B-11). Within-paper labels differ: the field scales (3, 4 T), the temperature of Hall linearity (120 K or about 100 K), the geometry, "450 K" for 4-50 K.

**Claims affected.** All fitted quantities; B-11, C-01, D-04.

**What would close it.** Uncertainties and a consistency table in the SM; correction of the inconsistent labels.

## Topic 10: Availability of data, code and supplementary material

**What the paper does.** No data or code statement. Reference [35] reads "Supplemental Material at [URL will be inserted by publisher]". The SM supplied with the PDF has Figs. S1-S7 and Eqs. S1-S2; the contents list names "Sec. S6 Fermi surfaces", which is not present.

**What standard practice requires.** A statement of where the data behind the main figures are; fit tables for the optical, Hall and AMR analyses; calculation inputs.

**Assessment.** Gap. Without tables, quantities such as C_2, C_4, phi_2, phi_4, the Drude-Lorentz parameters and the Hall-fit uncertainties can only be read from plots, so several checks in this review (B-11 at 4 K and 8 K, C-05, C-06) are approximate.

**Claims affected.** B-10, B-11, C-03 to C-06, D-04.

**What would close it.** A data-availability statement, a repository for the raw curves, and the missing SM section.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data behind main results available | departs | Topic 10 |
| P-2 | Analysis described enough to repeat | departs | Topics 4, 7, 8, 10 |
| P-3 | Uncertainty on each reported quantity | departs | Topic 9; claims A-01, A-03, B-11, C-03, D-01 |
| P-4 | Uncertainties carried into derived values | departs | Topic 9; claim D-04 |
| P-5 | Instrument calibration described | not enough detail to tell | Topic 3; claim B-01 |
| P-6 | Comparison where effect should be absent | departs | Topic 5; claims C-07, C-08 |
| P-7 | Ordinary alternatives tested by measurement | departs | claims B-05, B-06, C-08, F-01, F-03; Topics 4, 5 |
| P-8 | Processing steps fully described | not enough detail to tell | Topic 7 (extrapolations not stated) |
| P-9 | Raw data shown beside processed | complies | Fig. 4(a),(b); Fig. 2(d) with Fig. S3; Fig. 3 with Fig. S4 |
| P-10 | Features survive processing choices | departs | Topics 4, 6; claims B-07, B-10 |
| P-11 | Tier-3 evidence excludes alternatives | not applicable | no tier-3 claim was registered |
| P-12 | Independent measurement types per headline | departs | claims F-01, F-05, G-01 |
| P-13 | Conclusions match results | departs | claims C-04, G-01, G-02 |
| P-14 | Values beyond established limits | complies | claims A-03, A-04, B-09 (values ordinary for the class) |
| P-15 | Same value everywhere | departs | Topic 9; claims C-01, A-07, F-02 |
| P-16 | Derived numbers recomputable | departs | claims B-11, D-06 (recomputed in 07_verification) |
| P-17 | Figures show what text says | departs | claims C-06, B-05 |
| P-18 | Separate measurements are separate data | not enough detail to tell | claim C-01 (which scan is Fig. 3 or S4) |
| P-19 | Number of independent samples stated | departs | Topics 1, 3 |
| P-20 | Effect sizes with uncertainties | departs | Topic 9; claims C-05, D-10 |
| P-21 | Analysis choices disclosed | departs | claims B-10, C-08 |
| P-22 | Scatter fits measurement | departs | claim C-03 (misses at 7-9 T, 2 K) |
| P-23 | Multiband model constrained by all data | departs | Topic 4; claims B-10, B-11 |
| P-24 | Anomalous Hall term considered | departs | Topic 4; claim B-09 |
| P-25 | Model assumptions respected at 2 K | departs | claims B-10, F-05 |
| P-26 | Orbital MR checked against upturn | departs | claim B-06 |
| P-27 | Geometry stated once and consistently | departs | Topic 5; claim C-01 |
| P-28 | Harmonics allowed by symmetry | departs | Topic 5; claim C-01 |
| P-29 | C_0, C_2, C_4 and phases with uncertainties | departs | claims C-03, C-04, C-05, C-06 |
| P-30 | Field resolution locates 4 T | departs | claims C-05, C-08 |
| P-31 | Kramers-Kronig extrapolations stated | departs | Topic 7; claim D-01 |
| P-32 | Drude-Lorentz fit documented | departs | Topic 7; claims D-04, D-05 |
| P-33 | No linear sigma_1 tested quantitatively | departs | claims D-07, D-08 |
| P-34 | T^2 test valid at this doping | departs | claims D-09, D-10 |
| P-35 | Lattice parameter stated and compared | departs | Topic 8; claims E-01, E-02 |
| P-36 | Dy 4f treatment and robustness | not enough detail to tell | Topic 8; claims E-05, E-07 |
| P-37 | AFM ground state calculated | departs | Topic 8; claims E-01, E-04, E-09 |
| P-38 | Gap tied to an observable | departs | claims E-01, E-08 |
| P-39 | HLN applied within its regime | departs | Topic 6; claim B-07 |
| P-40 | Other low-field contributions excluded | departs | Topic 6; claim B-07 |
| P-41 | Moment comparison correct | departs | claim A-04 |
| P-42 | Schottky attribution supported | departs | claim A-06 (optional lattice subtraction) |
| P-43 | AFM structure and field transitions considered | departs | Topic 2; claims A-05, C-08, F-02 |
| P-44 | Phase purity and lattice parameter | departs | Topic 1 |
| P-45 | EDS accuracy and effect on carriers | departs | Topic 1; claim A-01 |

## Effect on verdicts

No verdict changed in this phase. The methods topics were used to set the verdicts in Phase 3; the numbers behind Topics 4 and 7 are recalculated in `07_verification.md`.
