# Phase 5: Methods deep-dive

## Topic 1: Sample growth and characterization

**What the paper does.** Crystals are grown from Bi flux (Dy:Pt:Sb:Bi = 1:1:1:15, 1100 C for 48 h, cooled at 2 C/h to 700 C, centrifuged), with 10 % extra Sb in the arc-melted precursor (Sec. II). Characterization is by Laue diffraction (orientation and quality) and one EDS composition, Dy:Pt:Sb = 31.3:35:33.7 (p. 2; Fig. S1). Crystals are about 1 mm.

**What standard practice requires.** For a low-carrier compound whose carrier density (10^17-10^18 cm^-3) is set by defects, phase purity, stoichiometry with uncertainty, lattice parameter from diffraction and exclusion of Bi flux inclusions are normally shown; atomic disorder has been reported for the related HoPtSb (C-013, abstract only).

**Assessment.** Gap. The EDS value is Dy-deficient and Pt-rich relative to 1:1:1, with no uncertainty. No powder or single-crystal refinement and no check for flux (a semimetal) is given. The carrier densities, the semiconductor-like resistivity and the Drude weight all depend on this.

**Claims affected.** B-01, B-02, B-09, D-03, D-12, E-01.

**What would close it.** Powder or single-crystal XRD with the lattice parameter, a statement of EDS uncertainty and spot count, and resistivity ratio or Hall data on crystals from more than one batch.

## Topic 2: Magnetization and heat capacity

**What the paper does.** SQUID magnetization (Fig. 1a-c) gives T_N = 2.2 K, a Curie-Weiss fit above 100 K with mu_eff = 10.41 mu_B and theta_P = -14 K, and M(B) to 7 T. Heat capacity (Fig. 1d, with the field-dependent T_N) is compared with the Dulong-Petit limit.

**What standard practice requires.** Fit window and uncertainty of the Curie-Weiss parameters; M(B) and its derivative over the field range used in the later transport argument.

**Assessment.** Largely sound for the zero-field magnetic transition: T_N and the negative theta_P are consistent with antiferromagnetism, and the recomputed Dulong-Petit limit (74.8 J/mol K) matches the heat capacity near 200 K. Gaps: the free-ion value is 10.65 mu_B by Hund's rules (the paper gives 10.48), and my read of the 300 dpi plot gives about 9.8-10.0 mu_B for the slope, against the printed 10.41; no uncertainty or fit range is given. The decisive gap is that dM/dB is shown only to 2 T (maximum at 0.8 T) and M is still rising at 7 T (about 5.6 mu_B), so no magnetization evidence exists at the 4 T field that the interpretation rests on.

**Claims affected.** A-03, F-01, F-02.

**What would close it.** dM/dB and C(B) from 2 to 9 T at 2 and 4 K, and the Curie-Weiss fit with its range and uncertainty.

## Topic 3: Electrical transport geometry and processing

**What the paper does.** Four-probe AC measurements in a PPMS with a rotator to 9 T, silver-epoxy contacts on (001) crystals; MR symmetrized and Hall antisymmetrized (Sec. II). Fig. 2 shows rho(T), TMR, LMR and Hall.

**What standard practice requires.** Contact configuration, current density, sample dimensions (hence the uncertainty of absolute resistivity), and a statement of how many crystals were measured.

**Assessment.** Partly sound: symmetrization and antisymmetrization are the standard steps and the raw polar plots are shown. Gaps: sample dimensions, current and number of crystals are not given, and the geometry is labelled differently in the text (B in the (010) plane), the Fig. 3 caption (B in the (001) plane) and Fig. S4 (I along [100], B in the (100) plane); these are equivalent by cubic symmetry but should be consistent. The dc resistivity at 2 K, about 4.3 mOhm cm, is used in the recomputation of B-11 with no stated uncertainty.

**Claims affected.** B-01 to B-07, C-01 to C-06.

**What would close it.** A table of crystals, geometry, contact configuration and current, and one consistent geometry label.

## Topic 4: Multiband Hall analysis

**What the paper does.** A three-band fit of the Hall conductivity at 2 K and two-band fits at 4, 8, 30 and 50 K (Fig. S3), with parameters in the figure or SI text and no uncertainties.

**What standard practice requires.** The fitted parameters must reproduce the zero-field conductivity sigma_xx = e sum n_i mu_i, and the number of bands should be justified by a fit quality criterion and, ideally, a joint fit of rho_xx(B) (P-23, P-24; C-016, record only, unverified).

**Assessment.** Gap, and the one place where my recomputation contradicts the paper. At 2 K the printed parameters give sigma_xx(0) = 1536 S/cm against a measured value of about 233 S/cm, a factor of 6.6; at 4-50 K the ratio is 1.5-2.2. The net hole density from the fit (1.54 x 10^18) agrees with the 9 T Hall slope (1.34 x 10^18), so the carrier count is of the right order while the mobilities are not constrained. The change from three bands (2 K) to two bands (4 K and above) is a choice of model that coincides with T_N and is then read as a Fermi-surface change.

**Claims affected.** B-09, B-10, B-11, B-12, B-13, F-01, F-03.

**What would close it.** A joint fit of rho_xx(B) and rho_xy(B) at each temperature with the sigma_xx constraint, the same number of bands at 2, 2.5, 3 and 4 K, and parameter uncertainties.

## Topic 5: Angular magnetoresistance harmonic analysis

**What the paper does.** rho(theta) at fixed field is fitted with two-fold and four-fold terms (Eq. 2; Fig. S4); amplitudes C2 and C4 are plotted against field at 2 and 4 K.

**What standard practice requires.** Definition of the angle origin and phases, fit residuals over the whole field range, and amplitudes with uncertainties so that a sign change can be read (P-32, unverified judgement).

**Assessment.** The data and the four-fold sign change of C4 near 4.1 T (between points at 3, 4 and 5 T) are visible in the raw polar plots, which is sound. Gaps: the two-fold amplitude does not change sign (it stays between -0.085 and -0.145 mOhm cm), in conflict with the abstract; the fits miss structure at 7-9 T at 2 K; the 4 T feature also exists at 4 K above T_N, so it is not an AFM to polarized crossover.

**Claims affected.** C-01 to C-06, F-01, F-02.

**What would close it.** Fits with phases and higher harmonics, uncertainties on the zero crossing, and an orbital-MR model with a saturating magnetic term for comparison.

## Topic 6: Infrared reflectivity and Drude-Lorentz analysis

**What the paper does.** Reflectivity from about 130 cm^-1 to the UV, Kramers-Kronig transformation and a Drude-Lorentz fit with one Drude term, a broad Lorentz term L1 and two phonons (Figs. 4, 5; Eq. 3). The optical sigma_dc = eps0 omega_p^2 / gamma is compared with the transport value.

**What standard practice requires.** The low- and high-frequency extrapolations, epsilon_inf and the full parameter table with uncertainties; a null result measured in the same window as the positive comparison (P-26 to P-28; C-001).

**Assessment.** Mostly sound as a description of a damped plasma edge: the plotted parameters reproduce the optical sigma_dc through Eq. 3 (138 S/cm at 5 K and 163 S/cm at 295 K), and the optical and transport values agree within 8-29 %. Gaps: the lowest measured frequency is about the Drude width (gamma about 255 cm^-1 at 5 K); epsilon_inf is not given (the plotted values imply about 27); the Drude and L1 terms overlap in the window where [46] saw its linear term; gamma rises by 70 % on cooling, unexplained; and the Drude weight trend is compared with a T^2 law whose regime of validity (mu against k_B T) is not stated (C-002).

**Claims affected.** D-01 to D-12, E-07.

**What would close it.** Measurements below 100 cm^-1 or a stated extrapolation, a full parameter table with uncertainties and a Drude-subtracted sigma_1 with an upper bound on a linear term.

## Topic 7: First-principles calculations

**What the paper does.** VASP with GGA and MBJGGA, GGA+U with U_eff = 8 eV on Dy 4f, SOC, 600 eV cutoff, 16 x 16 x 16 k-mesh, geometry-optimised lattice (Sec. II, IV). Nonmagnetic and ferromagnetic states are shown at the equilibrium lattice and with 1 % reduction; three magnetization directions in Fig. 7.

**What standard practice requires.** The magnetic state of the experiment (here AFM), convergence of 4f occupation with U, and band order shown against functional and lattice parameter (P-30, P-31; C-008, full text).

**Assessment.** The parameters stated are clear enough to repeat the main runs, and the dependence on functional and lattice constant is openly shown, which is sound. Gaps: no AFM calculation, no test of U, no Fermi surface or transport calculation (Section S6, "Fermi surfaces", holds only GGA band plots), and the lattice parameter is not compared with a measured one. The 27 meV gap changes tenfold with a 1 % lattice change.

**Claims affected.** E-01 to E-07, F-05, F-06.

**What would close it.** Calculations for the AFM ground state, U scans, a computed Fermi surface and sigma_1, and the measured lattice parameter.

## Topic 8: Statistics, data and supplementary material

**What the paper does.** No uncertainties are stated for derived quantities and no number of crystals is given. No data or code availability statement exists. The supplement (6 pages) is bound into the PDF; the arXiv page lists no ancillary files.

**What standard practice requires.** Stated uncertainties and sample counts, and a data availability statement.

**Assessment.** Gap. The supplement is available and was used. Sign changes and coincidences of fields (4 T) are argued without uncertainties, and the choice of fitted model order is not disclosed as a choice.

**Claims affected.** C-02, C-05, F-02, B-09, B-13.

**What would close it.** A data statement, repeated measurements on more than one crystal, and uncertainties on the characteristic fields.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability stated | departs | Topic 8 |
| P-2 | Analysis repeatable (fits, DFT) | departs | Topics 4, 6, 7 |
| P-3 | Uncertainty for each quantity | departs | Topic 8; claims A-03, C-02 |
| P-4 | Uncertainty carried to derived values | departs | Topics 4, 6; claim D-12 |
| P-5 | Calibration described | not enough detail to tell | Topic 3, 6 |
| P-6 | Control where effect absent | departs | claims C-04, F-01 |
| P-7 | Interpretations tested, not argued | departs | claims B-06, E-06, F-01 |
| P-8 | Processing steps repeatable | departs | Topics 5, 6 |
| P-9 | Raw next to processed data | complies | Topic 3; Fig. 3, 4a |
| P-10 | Robustness to fit and processing choices | departs | Topics 4, 5 |
| P-11 | Tier-3 claims exclude ordinary explanations | departs | claims F-01, F-03 |
| P-12 | Independent measurements for headline claims | departs | claims F-01, F-02 |
| P-13 | Conclusions stated no stronger than results | departs | claims C-03, F-03 |
| P-14 | Values outside established limits remarked | departs | claims D-05, B-06 |
| P-15 | One value per quantity across the paper | departs | Topic 3; claims C-03, A-03 |
| P-16 | Derived numbers recomputable | departs | Topic 4; claim B-11 |
| P-17 | Figures match text | departs | Topic 3; claim C-03 |
| P-18 | Separate panels show different data | complies | Fig. 3, S3 |
| P-19 | Number of independent samples | departs | Topic 8 |
| P-20 | Effect sizes with uncertainties | departs | claims C-02, C-05 |
| P-21 | Analysis choices disclosed | departs | Topic 4; claim B-13 |
| P-22 | Scatter consistent with measurement | not enough detail to tell | claim B-06 (four points per curve) |
| P-23 | Hall band number justified, constrained | departs | claims B-10, B-11 |
| P-24 | Parameters evolve continuously | departs | claims B-12, B-13 |
| P-25 | HLN applied in its regime | departs | claim B-06 |
| P-26 | Lowest frequency versus Drude width | departs | claims D-06, D-12 |
| P-27 | Optical dc versus measured dc, eps_inf given | departs | claims D-03, D-12 |
| P-28 | Null result tested in same window | departs | claims D-06, D-07 |
| P-29 | Drude-weight trend vs valid model regime | departs | claims D-09, D-10 |
| P-30 | DFT models actual magnetic state, 4f converged | departs | claims E-05, E-06 |
| P-31 | Band order versus functional, lattice | departs | claims E-01, E-03 |
| P-32 | AMR harmonic conventions and fit quality | departs | claims C-01, C-03, C-06 |

## Effect on verdicts

No verdict changed.
