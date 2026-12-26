# Phase 5: Methods deep-dive

Ten topics follow, then the checklist close-out and the effect on verdicts. Locations refer to the arXiv PDF (Sec. II is the experimental and computational description; S1-S6 and Figs. S1-S7 are the Supplement bound into the same PDF).

## Topic 1: Sample growth, composition and replication

**What the paper does.** Single crystals are grown from Bi flux (Dy:Pt:Sb:Bi = 1:1:1:15, 10% extra Sb, 1100 C for 48 h, cooled to 700 C, centrifuged); EDS gives Dy:Pt:Sb = 31.3:35:33.7; Laue diffraction checks quality and orientation (Sec. II.A, Fig. S1). The number of crystals and which crystal was used for which measurement are not stated.

**What standard practice requires.** For a low-carrier half-Heusler whose transport is set by stoichiometry and disorder, the number of crystals, the composition scatter and the sample-to-sample reproducibility of the key transport features are normally given. In the same family, disorder is known to change transport strongly (C-018, abstract: atomic disorder in HoPtSb affects the electrical transport).

**Assessment.** Gap. The EDS value (Dy 31.3, Pt 35, Sb 33.7) is within a few atomic percent of 1:1:1 but a Dy deficit or Pt excess of that size could set the 1e18 cm^-3 carrier density; no uncertainty is given and Bi inclusion is not discussed. Optics, transport and magnetization are not stated to come from one crystal.

**Claims affected.** A-01, C-05, E-04, G-03.

**What would close it.** The number of crystals measured, EDS uncertainty and a second crystal showing the 4 T feature and the Hall nonlinearity.

## Topic 2: Magnetization and heat capacity

**What the paper does.** SQUID magnetometry down to 1.8 K and up to 7 T with B along [001]; PPMS relaxation heat capacity with a He3 insert; Curie-Weiss fit over 100-300 K (Fig. 1b); metamagnetic anomaly from dM/dB; field dependence of the transition in C(T, B).

**What standard practice requires.** Curie-Weiss parameters come from a stated fit range with uncertainty and are checked against the plotted line; the magnetic entropy and the Schottky contribution are separated from the phonon background when a hump is assigned to the CEF (C-007 does the CEF fit for HoPdBi).

**Assessment.** Largely sound for the transition (two independent probes at 2.2 K: A-02, A-07). Gap in the quoted Curie-Weiss numbers: the slope of the plotted line gives about 9.75 mu_B and theta_P near -19 K against the quoted 10.41 mu_B and -14 K (A-03), and the "free-ion" comparison uses 10.48 mu_B where the free-ion effective moment is 10.65 mu_B (A-04). Magnetization at 7 T is about 5.7 mu_B and still rising (A-06).

**Claims affected.** A-03, A-04, A-06, G-01.

**What would close it.** Fit range and uncertainty for mu_eff and theta_P, and magnetization to higher field.

## Topic 3: Resistivity and magnetoresistance processing

**What the paper does.** Four-probe AC transport in a PPMS up to 9 T; silver epoxy and 50 um wires on the (001) surface; MR symmetrized and Hall antisymmetrized to remove contact misalignment (Sec. II.A). Sample dimensions, current density and geometric factor are not given.

**What standard practice requires.** The absolute resistivity requires the sample geometry; sign changes of MR and its extrema at the stated fields should be shown for more than one contact configuration in a cubic crystal with a low carrier density, where current-jetting can distort longitudinal MR (C-022 discusses this for DyPdBi).

**Assessment.** Mostly sound for the main features: the rho(T) shape, the MR maximum near 1 T and the upturn above 4 T are read directly from the figures (B-02, B-05, B-06). Gap: no current-jetting or geometry check, and no uncertainty on rho; this bears on the comparison of "comparable" transverse and longitudinal MR (B-09) and on the quantitative absolute conductivity used in the optics comparison (E-04).

**Claims affected.** B-05, B-06, B-09, E-04.

**What would close it.** Sample dimensions, a second contact set (including voltage contacts on the midline) and the effect of current density.

## Topic 4: Hall analysis and multiband fit

**What the paper does.** The Hall conductivity sigma_xy is fitted with a three-term Drude sum at 2 K (parameters given in S3) and with two terms at 4-50 K (read from Fig. S3f); the text says the 2 K data "could not be fitted" by two bands.

**What standard practice requires.** The same parameters should reproduce rho_xx(0), the transverse MR and rho_xy, as done in C-001 (full text: Hall and MR fitted simultaneously, electron parameters flagged as less reliable), and an anomalous Hall term should be considered in a magnetic compound whose relatives show large AHE (C-008, C-009, abstracts).

**Assessment.** Gap, with checked numbers. The 2 K parameters give sigma_0 = 1.54e3 S/cm (0.65 mOhm cm) against the measured 4.3 mOhm cm (a factor of 6.6), an orbital MR of +16% at 1 T to +519% at 9 T against a measured -10% to +14%, and rho_xy(9 T) of 2.1 against 4.2 mOhm cm (C-03). Six parameters fit one smooth curve. The Hall nonlinearity has its extremum near 0.8 T, the metamagnetic field, and no AHE term is considered. The statement that hole and electron carriers both contribute at low temperature stands in a limited form (C-02); the three-pocket parameters do not.

**Claims affected.** C-02, C-03, C-04, C-05, G-03.

**What would close it.** A simultaneous fit of sigma_xy, sigma_xx and MR with shared parameters and uncertainties, with and without a magnetization-proportional Hall term.

## Topic 5: Weak-antilocalization fit

**What the paper does.** An HLN expression is fitted to the low-field magnetoconductivity for B < 0.5 T at four fields per temperature (S2, Fig. S2); the prefactor alpha is quoted as "of the order of 10^6" without unit or sign.

**What standard practice requires.** A WAL assignment in a bulk magnetic crystal needs enough field points to fix two parameters, a field range free of magnetic transitions, an alpha of the expected magnitude and units, and a check of angle dependence (C-007: alpha of order 10^4 on sheet conductance, attributed to bulk and side-wall conduction, 1/2 expected for 2D; C-025: WAL with surface states in insulating TmPdSb).

**Assessment.** Gap. Four points per curve, a range ending before the 0.8 T metamagnetic feature, no angular test; the recomputed alpha is about -3.4e7 m^-1 (B-08).

**Claims affected.** B-07, B-08.

**What would close it.** Dense low-field data with angle dependence and a fit reported with units, sign and uncertainty.

## Topic 6: Angular magnetoresistance

**What the paper does.** B is rotated in a plane with I along [010] (the text, the Fig. 3 caption and the supplement name different planes: Sec. III.C, Fig. 3, S4, S5); rho(theta) is fitted with C0 + C2 cos(2 theta + phi2) + C4 cos(4 theta + phi4) (Eq. 2, Fig. S4).

**What standard practice requires.** The allowed harmonics from the crystal symmetry and geometry, the phases and sign conventions, a statement about misalignment and offsets, and fit residuals. For a cubic crystal with B perpendicular to a 4-fold current axis a two-fold term needs a symmetry-breaking source (misalignment, shape, contacts or magnetic anisotropy), which the paper does not discuss; the phases phi2 and phi4 are not reported, so a sign change of C2 or C4 cannot be separated from a pi shift.

**Assessment.** Mixed. The presence of two-fold and four-fold components and the C4 sign change near 3.8 T at 2 K are read from Fig. S4(c) (D-03, D-04); the C2 sign change claimed in the abstract is not seen (C2 stays negative: D-04). Residuals of the fit are as large as C4 at 2 K above 7 T (D-05). The same 4 T scale appears at 4 K above T_N (D-06, D-07).

**Claims affected.** D-01, D-04, D-05, D-07, G-01.

**What would close it.** Phases and uncertainties of C2 and C4, a second sample orientation, and the scans above T_N at several temperatures.

## Topic 7: Optical reflectivity, Kramers-Kronig and Drude-Lorentz fits

**What the paper does.** Bruker Vertex 80v with microscope, 130-18000 cm^-1, a gold-coated part of the sample as reference, cryostat to 5 K, Kramers-Kronig with Tanner's routines, and Drude-Lorentz fits in RefFIT: one Drude term, two phonons and three or four Lorentz oscillators (Sec. II.A, III.D, Fig. 4). Extrapolations below 130 cm^-1 and above 18000 cm^-1 are not stated; fit parameters appear only partly (Fig. 5).

**What standard practice requires.** The benchmark measurement on GdPtBi covers 20-22000 cm^-1 and reads the linear sigma_1 from 50 to 800 cm^-1 (C-002, full text). A test for a linear term needs the low-frequency extrapolation, a fit with an explicit linear term and the effect of a broad oscillator that overlaps the Drude tail, and quoted fit uncertainties.

**Assessment.** Gap for the quantitative statements, sound for the qualitative ones. The plasma edge and omega_p^scr values are read correctly (E-01, E-02). The lowest frequency (130 cm^-1) is below the Drude width (about 260 cm^-1) and L1 is broad, so omega_p and gamma are constrained from one side; no fit with a linear term is shown (E-08, E-09). The optical sigma_dc is 26% below the transport value at 295 K and varies far less with temperature (E-04, E-05). The Fig. S6 "Egap approx 2.4 eV" label sits beyond the measured range (E-13).

**Claims affected.** E-04, E-05, E-06, E-07, E-09, E-10, E-11, E-13.

**What would close it.** Far-infrared data to about 20 cm^-1, the extrapolation used, fits with and without a linear term, and parameter uncertainties.

## Topic 8: Electronic-structure calculations

**What the paper does.** VASP, GGA and MBJGGA, GGA+U with U_eff = 8 eV on Dy 4f, spin-orbit coupling, 600 eV cutoff, 16x16x16 k-mesh; non-magnetic and ferromagnetic states only; the equilibrium lattice parameter is not given (Sec. II.B, IV).

**What standard practice requires.** The result for a half-Heusler band order and gap should be checked against more than one functional and against published results for neighbouring compounds (C-003, full text: MBJLDA versus LDA, with LuPtSb among negative-gap compounds; C-004, abstract: inversion strength tied to lattice parameter). For a 4f antiferromagnet the 4f treatment and the AFM state matter.

**Assessment.** Sound in showing two functionals and the strain sensitivity; gap in what is concluded. The abstract's "narrow-gap semiconductor" is one outcome of two (F-01); the 15 meV and 27 meV gaps are below the typical accuracy of the potential; the FM calculations are not the measured state; no transport quantity is computed (F-07); the pressure gap in Fig. 6(d) may be larger than quoted (F-05).

**Claims affected.** F-01, F-02, F-05, F-07, F-08, F-09, G-01, G-04.

**What would close it.** The AFM configuration, a test of the 4f treatment and U, and ARPES or a gap measurement.

## Topic 9: Uncertainties and statistics

**What the paper does.** No uncertainties are given for mu_eff, theta_P, T_N, B_c, carrier densities, mobilities, omega_p, gamma, L_phi, alpha, C2, C4 or the 4 T scale; error bars appear only on omega_p and omega_p^scr in Fig. 5(b). One crystal is implied.

**What standard practice requires.** Stated fit uncertainties for each headline parameter and an estimate of reproducibility; for a feature called "4 T", an uncertainty of its position.

**Assessment.** Gap. The missing uncertainties are why several comparisons (optics against transport, the 3.8 T crossing, three-band parameters) cannot be judged as tightly as they could be, and why the 4 T scale in Fig. 2 and Fig. 3 cannot be compared with the 3-5 T seen in C(T, B).

**Claims affected.** A-03, B-08, C-03, D-04, E-04, G-01.

**What would close it.** Fit errors from the fitting software, and a second crystal.

## Topic 10: Consistency between techniques, and availability

**What the paper does.** The 4 T scale is read from MR, angular MR and (loosely) M(B) and C(T, B); the optical sigma_dc is compared with transport (Fig. 5a); calculated gaps are compared with an optical band in Fig. S6. There is no data or code availability statement and the Supplement link is a placeholder ([35]).

**What standard practice requires.** Quantities obtained in different ways should agree in scale and units, and the data should be deposited or a reason given.

**Assessment.** Gap. Consistency holds for T_N (A-02, A-07, A-09) and the plasma-edge shift (E-02). It fails or is untested for the zero-field conductivity from the Hall fit (C-03), the optical gap label (E-13), the geometry description (D-01), the temperature ranges quoted for Hall nonlinearity (Q-13 in 00_extraction.md) and the field scale as a marker of the AFM boundary (D-07, G-01).

**Claims affected.** C-03, D-01, D-07, E-04, E-13, G-01.

**What would close it.** A single table of the quantities with uncertainties and a data deposit.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Availability of data behind figures | departs | Topic 10 |
| P-2 | Analysis described well enough to repeat | departs | Topics 4-8 |
| P-3 | Uncertainties on headline quantities | departs | Topic 9; A-03, C-03 |
| P-4 | Uncertainties carried to derived values | departs | Topic 7; E-04, E-05 |
| P-5 | Calibration described | not enough detail to tell | Topics 3, 6, 7 |
| P-6 | Control where effect should be absent | departs | D-06, G-01; Topic 6 |
| P-7 | Alternatives tested, not only argued | departs | B-04, B-10, G-01, E-09 |
| P-8 | Each processing step described | departs | Topics 3, 6, 7; B-01 |
| P-9 | Unprocessed data next to processed | complies | Figs. 2d, 3, 4a, S3, S4; B-01 |
| P-10 | Features survive processing choices | departs | D-04, E-09 |
| P-11 | Tier-3 claims excluded alternatives | departs | B-10, F-07, G-01, G-03 |
| P-12 | More than one independent probe | departs | A-02 (complies), G-01 (departs) |
| P-13 | Abstract matches specific results | departs | B-03, D-04, F-01, G-03 |
| P-14 | Values beyond established limits | departs | B-08, E-06, E-07, E-13 |
| P-15 | Same value wherever quoted | departs | D-01, A-06, E-13; Topic 10 |
| P-16 | Derived numbers recomputable | departs | A-03, A-04, B-08, C-03 |
| P-17 | Figures show what text says | departs | D-04, B-09, B-02 (complies) |
| P-18 | Separate panels are separate data | not enough detail to tell | D-01 (Fig. S5 not discussed) |
| P-19 | Number of independent crystals | departs | Topic 1; A-01 |
| P-20 | Analysis choices disclosed | departs | B-07, C-04 |
| P-21 | Scatter consistent with measurement | departs | B-07, C-03, D-05 |
| P-22 | Hall fit constrained by rho_xx and MR | departs | C-03 |
| P-23 | Anomalous Hall term considered | departs | C-02, C-04 |
| P-24 | Symmetry-allowed angular components | not enough detail to tell | D-03; Topic 6 (unverified judgement) |
| P-25 | Optical window comparable to benchmark | departs | E-08, E-09 |
| P-26 | HLN justified for bulk AFM | departs | B-07, B-08 |
| P-27 | Band order checked against functionals and literature | departs | F-01, F-02, G-04 |

## Effect on verdicts

No verdict changed. The methods review applied the same numbers already used in Phase 3 (the Hall-model recomputation, the Curie-Weiss slope, the HLN prefactor and the optical window); it adds the common cause (missing uncertainties and a single unreplicated crystal) behind several Partially Supported and Unsupported verdicts.

| Topic | Claims affected | Verdict before | Verdict after | Changed in Phase 3 file |
|---|---|---|---|---|
| none | none | n/a | n/a | n/a |
