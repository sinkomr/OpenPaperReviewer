# Phase 5: Methods deep-dive

## Topic 1: Sample growth and characterization

**What the paper does.** Bi-flux growth, EDS composition Dy:Pt:Sb = 31.3:35:33.7, Laue pattern along [001] (Sec. II.A; Fig. S1).

**What standard practice requires.** Diffraction confirmation of a single half-Heusler phase with a lattice parameter, composition with uncertainty over several spots, and a statement of the number of crystals measured. The carrier density here is about 10^18 cm^-3, so a deviation of 1-2 at.% from stoichiometry or Bi-flux inclusions could set it.

**Assessment.** Gap. The crystal growth is clearly described and the Laue pattern confirms single-crystal quality and orientation. Phase purity, lattice parameter and composition uncertainty are missing, and the EDS is 6 % Dy-poor and 5 % Pt-rich in relative terms (A-01). Which crystals were used for which measurement is not stated.

**Claims affected.** A-01, B-08, B-12, E-01, E-08.

**What would close it.** Powder or single-crystal diffraction with a refined lattice parameter, multi-spot EDS with uncertainties, and the sample dimensions for each measurement.

## Topic 2: Magnetization and heat capacity

**What the paper does.** MPMS and PPMS measurements, Curie-Weiss fit, M(B), C(T) in field (Sec. III.A; Fig. 1).

**What standard practice requires.** Sample mass and normalization, fit uncertainties, a phonon (nonmagnetic) reference for C, magnetic entropy, and for CEF claims a CEF fit or spectroscopy.

**Assessment.** Mostly sound for what is claimed. T_N from two probes (A-02, A-07), a metamagnetic maximum at 0.8 T (A-05), a Schottky hump (A-08) and suppression of the AFM anomaly by about 3 T (A-09) are shown and supported. Gaps: the fitted moment does not agree with the plotted slope (A-03), the free-ion value quoted is 10.48 instead of 10.65 muB and the comparison for the 6 muB magnetization is with the effective moment, not the 10 muB saturation moment (A-04, A-06), and no entropy or CEF analysis.

**Claims affected.** A-03, A-04, A-06.

**What would close it.** Fit parameters with uncertainties and normalization, magnetic entropy, magnetization along other axes.

## Topic 3: Resistivity, magnetoresistance and Hall measurements

**What the paper does.** Four-probe AC transport on a (001) crystal with silver epoxy contacts, field to 9 T, symmetrized MR and antisymmetrized Hall data (Sec. II.A, III.B).

**What standard practice requires.** Sample and contact geometry, a statement of the number of samples, current density, and for Hall data, a check of the antisymmetrization with the raw data where hysteresis or an anomalous Hall term is possible.

**Assessment.** Gap in reporting; the data themselves are clear and large. Symmetrization and antisymmetrization are stated. Sample dimensions, contact arrangement and the number of crystals are not. Raw (unsymmetrized) data are not shown. The low-field Hall sign change coincides with the metamagnetic field (A-05, B-07, B-08).

**Claims affected.** B-01 to B-08, B-11, B-12.

**What would close it.** Sample geometry and raw data, and the same set on a second crystal.

## Topic 4: Multiband Hall analysis and weak-antilocalization fits

**What the paper does.** Three-band Drude fit of sigma_xy at 2 K and two-band fits at 4-50 K (Sec. III.B; Sec. S3; Fig. S3); HLN fits to Delta sigma_xx at four fields per temperature (Sec. S2; Fig. S2).

**What standard practice requires.** A multiband fit that also reproduces sigma_xx(0) and, where possible, the magnetoresistance; parameter uncertainties; a consideration of anomalous Hall terms in a magnetic compound; HLN fits over a broad field range with physical parameters and units.

**Assessment.** Gap, and the main methodological weakness of the paper. The fits describe the sigma_xy curve visually, but the 2 K parameters predict a zero-field resistivity of 0.65 mOhm cm against 4.3 measured (factor 6.6) and +520 % magnetoresistance against about -2.5 % measured (B-09). No uncertainties are given and the 3-band versus 2-band choice is made only by goodness of fit, between data below and above T_N (B-10). The HLN prefactor is given without unit and fitted to four points (B-05). An anomalous Hall term is not considered although the family is known for it and the paper cites this (B-08).

**Claims affected.** B-05, B-08, B-09, B-10, F-03, F-05, F-06.

**What would close it.** A joint fit of sigma_xx(B) and sigma_xy(B), with M(B)-proportional Hall term included, parameter uncertainties, and Hall data on a fine temperature grid across T_N.

## Topic 5: Angular magnetoresistance

**What the paper does.** AMR at 2 and 4 K for several fields; fitted with two harmonics with free phases (Eq. 2); amplitudes C2 and C4 versus field (Sec. III.C; Fig. 3, S4, S5).

**What standard practice requires.** An unambiguous geometry and angle origin, enough harmonics to describe the data, reported phases, residuals and uncertainties, and a check on misalignment.

**Assessment.** Gap. The AMR data are of good quality and show a clear evolution with field. The geometry is described four different ways (C-06). The Eq. (2) fits fail at 2 K for 7 and 9 T (C-02). The abstract says both C2 and C4 change sign at 4 T while Fig. S4(c) shows only C4 doing so (C-03, C-04); with free phases the sign of C4 is not a physical quantity unless the phases are reported. The same 4 T scale appears at 4 K above T_N (C-07). Fig. S5 shows a second geometry that the main text never discusses.

**Claims affected.** C-01 to C-08, F-03.

**What would close it.** Correct geometry statement, extended fits with phases and uncertainties, and a discussion of Fig. S5.

## Topic 6: Optical spectroscopy and Drude-Lorentz analysis

**What the paper does.** Reflectivity 130-18000 cm^-1 at selected temperatures, KK analysis, one Drude, two phonons and three Lorentz oscillators (L1-L3) plus L4* (Sec. II.A, III.D; Fig. 4, 5).

**What standard practice requires.** The KK extrapolations, tabulated fit parameters with uncertainties, and a check that the Drude parameters are determined when the edge (about 230-280 cm^-1) is near the lowest measured frequency (130 cm^-1) and overlaps phonon lines.

**Assessment.** Mixed. The reflectivity, the loss-function peak and the screened plasma frequency are shown and agree with Fig. 5(b) after unit conversion (D-02). Eq. (3) applied to the plotted omega_p and gamma reproduces the plotted optical sigma_dc (135 against 133 S/cm; D-07). The optical sigma_dc is within about 10-26 % of transport but its temperature variation is much weaker (D-07, D-13). The scattering rate rises on cooling by 70 %, unusually, with no uncertainty (D-08). The comparison with GdPtBi is quantitatively wrong (D-09) and, more importantly, the absence of a linear sigma_1 is used to infer no nodes (D-06) although the Drude weight (five times that of GdPtBi) and a Hall E_F estimated at about 74 meV would block such transitions in the window.

**Claims affected.** D-01 to D-13, E-07.

**What would close it.** Table of Drude-Lorentz parameters with uncertainties and alternative extrapolations; a computed sigma_1 with Pauli blocking at the estimated E_F.

## Topic 7: Electronic-structure calculations

**What the paper does.** VASP with GGA, MBJ-GGA and GGA+U (Ueff = 8 eV on Dy 4f), SOC, optimized lattice parameter, 16^3 k mesh; nonmagnetic and ferromagnetic states; results at the optimized lattice constant and at -1 % (Sec. II.B, IV; Fig. 6-8, S7).

**What standard practice requires.** The lattice parameter against experiment, the treatment of f electrons, convergence data, the magnetic ground state (AFM here), and an explicit statement of sensitivity to functional.

**Assessment.** Mixed. The calculations are plausibly done and the sensitivity to functional and lattice parameter is honestly displayed (Fig. 6b, S7). Gaps: no lattice parameter, f-electron treatment and 'nonmagnetic' meaning unstated, no AFM calculation, the 15 meV FM gap is not readable, and no Fermi-surface or transport calculation is shown although it is used to explain the AMR (E-01, E-04, E-06). The gap value of 27 meV is not a firm prediction (tenfold change with 1 % lattice change).

**Claims affected.** E-01 to E-08, F-04.

**What would close it.** Inputs and lattice parameter, an AFM calculation, a Fermi-surface and conductivity calculation with the measured geometry.

## Topic 8: Consistency between techniques

**What the paper does.** Compares optical and dc conductivity (Fig. 5a), Hall densities with optical weight (Sec. III.D), band structure with transport.

**What standard practice requires.** Quantities derived by different techniques should agree in scale and units, with the differences discussed.

**Assessment.** Partly sound. My checks: the high-field Hall slope gives 1.3e18 cm^-3 (agrees with the SI); the optical weight gives m* of about 0.066 m_e for the net hole density (my estimate; the paper does not state m*), which is plausible for linear bands; the optical sigma_dc agrees with transport within about 26 %. The three-band parameters fail the resistivity check (B-09); the measured Curie-Weiss slope disagrees with the stated moment (A-03); the geometry of the AMR is inconsistent (C-06); the SI calls a 2.4 eV band the gap while the main text gives 27 meV (D-12).

**Claims affected.** A-03, B-09, C-06, D-07, D-12.

**What would close it.** A single table of derived quantities from each technique, with uncertainties.

## Topic 9: Statistics, uncertainty, replication and availability

**What the paper does.** Reports no uncertainties on any fitted value, one crystal implied, no data or code statement.

**What standard practice requires.** Uncertainties on fitted parameters, a statement of the number of samples, and a data availability statement.

**Assessment.** Gap. The conclusions rest on fits to single curves with no uncertainties; the 4 T scale rests on six field values per temperature; no data or code availability is given.

**Claims affected.** B-05, B-09, C-04, C-05, D-08.

**What would close it.** Parameter uncertainties, a second crystal, and deposit of the data behind Figs. 2-5, S3 and S4.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs (no statement) | Topic 9; E-01 |
| P-2 | Analysis detail | departs (fits and DFT inputs incomplete) | Topic 4, 6, 7; B-09, E-08 |
| P-3 | Uncertainty stated | departs | A-01, A-03, B-09, C-04, D-08; Topic 9 |
| P-4 | Uncertainty carried through | not enough detail to tell | D-08, D-11 |
| P-5 | Calibration described | not enough detail to tell | Topic 2, 3 (standard instruments, none described) |
| P-6 | Control comparison | departs (no nonmagnetic analogue) | B-02; Topic 3 |
| P-7 | Alternatives tested | departs | B-02, B-04, B-06, B-08, C-07, D-06, F-03 |
| P-8 | Processing steps described | departs (KK extrapolations, AMR fits) | D-01, C-02; Topic 6 |
| P-9 | Unprocessed data shown | departs | C-01, D-01; Topic 3 |
| P-10 | Robustness to processing | departs | B-05, C-02, D-01 |
| P-11 | Evidence strength against claim size | departs for the Fermi-surface hypothesis | F-03 |
| P-12 | Independent lines of evidence | departs (4 T scale: one dataset) | A-01 to A-08, B-08, C-07, F-03 |
| P-13 | Conclusions matched to results | departs | F-05, F-06 |
| P-14 | Values beyond established limits | complies | none found; carrier density, mobilities and plasma frequencies are within ordinary ranges (comparison with GdPtBi in D-09) |
| P-15 | Same quantity, same value | departs | C-03, C-06, A-04, D-12 |
| P-16 | Numbers recomputable | departs for B-09, A-03; complies for Eq. (3), Hall density, ωpscr values | A-03, A-04, B-09, B-12, D-02, D-07, D-09 |
| P-17 | Figures show what text says | departs in part | A-03, B-03, B-07, C-03, C-06 |
| P-18 | Separate panels show different data | complies | no repeated panels seen; polar plots and Cartesian plots of the same measurement are labelled as such |
| P-19 | Number of independent samples | departs (one crystal implied, not stated) | Topic 9 |
| P-20 | Effect sizes with uncertainty | not enough detail to tell | B-05, C-04 |
| P-21 | Analysis choices disclosed | departs | B-05, B-09, B-10, C-04, C-05 |
| P-22 | Scatter fits measurement | complies for data; departs for the fits at 2 K, 7-9 T | C-02, B-09 |
| P-23 | Drude-Lorentz parameters tabulated, extrapolations stated | departs | D-01, D-08 |
| P-24 | Chemical potential relative to nodes before using absence of linear sigma_1 | departs | D-06 |
| P-25 | DFT lattice constant, f treatment, functional dependence | departs for first two, complies for the third | E-01, E-08 |
| P-26 | Multiband fit checked against sigma_xx(0), MR; AHE considered | departs | B-08, B-09, B-10 |
| P-27 | AMR geometry, harmonics, phases, residuals | departs | C-02, C-03, C-04, C-06 |

## Effect on verdicts

No verdict changed.
