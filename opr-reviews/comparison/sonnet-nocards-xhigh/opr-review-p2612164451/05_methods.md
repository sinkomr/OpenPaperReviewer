# Phase 5: Methods deep-dive

Paper: arXiv:2612.16445v1, SrTaO3/SrTiO3 (STA/STO) heterointerface. Seven topics. Every number below was recomputed in Phase 7 (see 07_verification.md, section 2); nothing here rests on recall of a source. Sources are cited by their citation ids (C-0nn) and are listed in citations.json.

## Topic 1: Film growth, structure and surface chemistry

**What the paper does.** STA films (8.3-56.8 nm) are grown by pulsed laser deposition on TiO2-terminated STO from a Sr2Ta2O7 target (Sec. II; Figs. S1, S2). Structure is checked by theta-2theta XRD, XRR (thickness), rocking curve, phi scan and one reciprocal space map (Fig. 1; Figs. S3-S5). Roughness comes from AFM; SEM and EDS are named but never shown. Ta 4f XPS at three oxygen pressures gives the Ta4+ fraction (Fig. 2; Fig. S6).

**What standard practice requires.** A claim of single-phase, coherently strained film needs more than a specular scan: off-axis or reciprocal-space data for each thickness whose strain state is claimed, an independent check for secondary phases, and a width of the rocking curve that agrees with the width of the specular peak. The closest published work on this material grows STA on an insulating substrate, uses TEM and a thickness series, and reports that films above about 25 nm contain polycrystalline or amorphous phases [C-002]. For XPS, areas and fractions need fit uncertainties; the atomic ratio from a survey needs a stated sensitivity-factor basis.

**Assessment.** Largely sound for what is shown, with gaps. The out-of-plane lattice parameter (4.025-4.04 A for six films, Fig. S4a) and the single reciprocal space map (in-plane 3.908 A against 3.905 A for the substrate) support a coherent c-axis film for the film that was mapped (A-02, A-04). Roughness of 0.3-0.7 nm is credible (A-06). The gaps are: the "critical thickness of about 80 nm" is attributed to [C-002], which studied another substrate and found degradation above about 25 nm (A-03); the rocking curve (0.08 deg) is called comparable to [C-002], where widths are about eight times larger, and is not reconciled with the roughly 3 deg wide (002) theta-2theta peak (A-05); SEM and EDS do not appear (A-07); XPS fractions have no uncertainty and the survey gives no atomic ratio (A-08, A-09); the text says c decreases as the growth temperature decreases while Fig. S4(b) and its caption show the opposite (A-11); "precise" control of carrier density through pressure rests on three points (A-10).

**Claims affected.** A-01, A-02, A-03, A-04, A-05, A-06, A-07, A-08, A-09, A-10, A-11, B-13.

**What would close it.** Reciprocal space maps for at least the thinnest and thickest films; a plain statement of which film each pattern belongs to; the SEM and EDS images and the atomic ratios with their uncertainty; XPS peak-fit parameters with uncertainties for repeated films; a correction of the Fig. S4(b) statement; and removal or re-sourcing of the 80 nm figure.

## Topic 2: Resistivity, residual resistivity ratio and the separation of film, interface and substrate

**What the paper does.** rho(T) is measured from 2 to 300 K for series in oxygen pressure, growth temperature and thickness (Fig. 3). RRR (31 to 3897) is read as "a metric for crystalline defect concentration". A "nominal" 2 K resistivity of about 1e-8 ohm cm is stated, with the comment that parallel channels (interface, STO) may contribute. Resistivity is computed as sheet resistance times film thickness.

**What standard practice requires.** For a metallic film on a conducting or conductable substrate, RRR and the nominal resistivity describe the whole stack. The cited prior work on the same system shows that identical STA films on insulating GdScO3 give an RRR similar to SrVO3, and states that the single-slab interpretation is not valid [C-001]. Films of STA on an insulating substrate have resistivity of order 1e-3 to 1e-2 ohm cm [C-002]. Annealed or reduced STO alone gives large RRR (above 3000) and mobility up to 22,000 cm2/Vs at low density [C-009]. STO heated in low oxygen pressure at a deposition temperature readily acquires oxygen-vacancy carriers [C-001], so a conducting substrate is plausible in this growth.

**Assessment.** Gap. The data themselves are consistent (RRR 31 to 3897 and the 126-fold ratio agree with Fig. 3, B-02; the 4.7-decade change of rho(2 K) is correctly read from the figure). The paper does not include a film on an insulating substrate, a bare STO substrate treated with the same thermal history, or a conductance-versus-thickness analysis (B-07). Its own data speak against a pure film property: the paper reports that the resistivity falls and the RRR rises as the film gets thinner, which it calls counterintuitive for a film (B-06, B-07); rho(300 K) is not monotonic with thickness (B-06); and the Hall sheet density at high temperature is the same for the 11.4 and 32.5 nm films (D-04). Using RRR as a defect metric is therefore not supported (B-03), and the agreement with [C-001] only shows both papers report the same nominal number, which [C-001] does not read as film quality (B-04, B-05). The text also says there is "complete absence" of low-temperature upturns, which one trace in Fig. 3(a) does not show (B-01).

**Claims affected.** B-01, B-02, B-03, B-04, B-05, B-06, B-07, B-13, D-04.

**What would close it.** An STA film of comparable thickness on an insulating substrate, deposited and cooled under the same conditions; a bare STO substrate with the same heating history and its Hall and resistivity data; a plot of sheet conductance against thickness; and removal of the RRR-as-defect statement or a reference to a test of it.

## Topic 3: Fermi-liquid analysis of the resistivity

**What the paper does.** rho(T) is fitted with rho0 + A T^2 + B T^3 over 2-200 K in the text and 2-250 K in Fig. S7; values are given in the text and in Table S1. The T^2 term is assigned to electron-electron scattering, "mirroring" SrMoO3, SrVO3 and SrNbO3 [42].

**What standard practice requires.** A T^2 term is evidence for Fermi-liquid scattering only when other sources of quadratic resistivity are excluded; the cited calculation shows that in these very perovskites electron-phonon scattering gives a T^2 resistivity up to about 150-180 K [C-007]. A polynomial with three free parameters fitted over a wide range cannot separate terms whose ratio changes by orders of magnitude, and the text, table and figure must agree.

**Assessment.** Gap. The main-text values match no row of Table S1: A is 13-38 times smaller and A and B share a mantissa (B-09); the fit range differs between text and figure (B-08); the A and B values are in different units and, from Table S1, the T^3 term exceeds the T^2 term above 17-19 K for the 11.4, 22.3 and 32.5 nm films (B-10); and the cited source says the opposite of what it is cited for (B-12, with the physical conclusion unsupported in B-11).

**Claims affected.** B-08, B-09, B-10, B-11, B-12.

**What would close it.** One consistent table of fit values with ranges and uncertainties; a plot of rho against T^2 over a stated range; and either an argument that electron-phonon scattering is excluded or a rewording to "quadratic" without a mechanism.

## Topic 4: Magnetoresistance

**What the paper does.** MR is measured at 2-50 K for four thicknesses and reaches 1230 % at 2 K and 9 T for the 11.4 nm film (Fig. 4). The paper compares it with earlier reports ([28] and [43] and SrNbO3), says it is tenfold larger than in thicker films, that above 50 K it is parabolic (without showing those data), that the high-field regime "remains parabolic", and invokes Kohler's rule for the B^2 term added to the weak-antilocalization fit.

**What standard practice requires.** A large MR on a parallel-channel sample has to be compared with a classical orbital estimate based on the mobility of each channel; Kohler scaling needs MR curves at several temperatures plotted against B/rho(T). The prior STA/STO report quotes nearly 40,000 % [C-001]; the cited SrNbO3 work reports up to 150,000 % and assigns it to a mobility-driven classical effect [C-010].

**Assessment.** Sound for the headline number, gaps elsewhere. The 1230 % value is read correctly from Fig. 4(a) (C-01) and is smaller than [C-001] in the same system. The tenfold thickness trend is 3.6-6.9 in the data and the 8.3 nm film is not shown (C-02); the comparison with [C-010] is for another material and a size 100 times larger (C-03); no MR above 50 K and no Kohler plot are shown (C-04); the high-field shape is near-linear or sublinear in three films, not parabolic (C-05). A classical mobility-driven magnetoresistance is not excluded, and it is the same alternative that undercuts the weak-antilocalization reading in Topic 6.

**Claims affected.** C-01, C-02, C-03, C-04, C-05, E-01.

**What would close it.** MR(B) at the full temperature range for every thickness, a Kohler plot, and the classical estimate from the fitted channels in Topic 5 set against the measured values.

## Topic 5: Hall effect and the three-channel fit

**What the paper does.** A linear, negative Hall slope above 100 K is read with a single band; below 20 K Rxy(B) is nonlinear and is fitted with three parallel channels (STA, STO and a hole-like 2DEG), with n_STA and mu_STA fixed at their room-temperature values (about 25 cm2/Vs) and mu_STO fixed at 1000 cm2/Vs (Eqs. 3-4, Fig. 6). The fit returns n_2DEG and mu_2DEG (about 3000 cm2/Vs), and n_STO of about 1e16 cm-3.

**What standard practice requires.** A multi-channel fit has four parameters per two channels and is unique only if Rxx(B) and Rxy(B) are fitted together and show four or more polynomial features [C-004]. Fixed parameters have to be consistent with the sample's own data. Here the supplement shows the STA mobility rising from about 25 cm2/Vs at 300 K to about 740 cm2/Vs by 100 K (Fig. S9b). The fitted channels must also carry the measured zero-field conductance, and a Hall angle of about 20 at 9 T needs a carrier with mobility above 2e4 cm2/Vs. The prior work that proposed this decomposition fits only below 30 K for a 7.6 nm film, calls the numbers "semi-qualitative" with an error "likely large", and fixes STA at 1.7e22 cm-3 and about 1 cm2/Vs from its own insulating-substrate sample [C-001]. Reduced STO can have mobility up to 22,000 cm2/Vs and density of 1e15-1e20 cm-3 [C-009], and a bare STO surface has a 2DEG of about 2e14 cm-2 [C-013].

**Assessment.** Gap, and the gap is serious. (i) Fixed mu_STA at 25 cm2/Vs contradicts the supplement's own Fig. S9(b) (D-07). (ii) The three fitted channels carry 0.025-0.040 S in total, while the measured 2 K sheet conductance of the 11.4 nm film is about 35.6 S, a factor of 900-1400 (D-07). (iii) The measured Hall angle needs a mobility above 22,000 cm2/Vs, but the fit reaches at most 3000 cm2/Vs (D-07). (iv) No uncertainties are given, and n_2DEG changes by a factor of 3-4.4 between 2 and 20 K although the text calls it nearly constant (D-10, D-11). (v) Hall n times t is 2.3-2.7e15 cm-2 for both the 11.4 and 32.5 nm films (D-04). The non-linear curve itself is a real feature of the data (D-05) and a classical two-sign reading is reasonable (D-06), but the numbers derived from the constrained fit are not (D-08, D-11).

**Claims affected.** D-01 to D-13, F-01, F-05, B-07.

**What would close it.** A simultaneous Rxx(B), Rxy(B) fit at several temperatures with the parameters free where the data allow, with confidence intervals and the sum rule reported; a comparison sample on an insulating substrate; a bare, heat-treated STO control; and an independent probe of the interface (gate dependence, Shubnikov-de Haas oscillations or ARPES).

## Topic 6: Weak antilocalization and the Rashba parameter

**What the paper does.** The magnetoconductance of the 22.3 nm film (Fig. 5a) and others (Fig. S8) is fitted below 50 K to 5 T with the HLN formula, with free prefactor alpha, B_phi and B_so and an added -D B^2 term (Eq. 2). The fitted alpha is about 1e6 (stated for 3D as an enlarged prefactor, while the paper elsewhere gives alpha = -1 for WAL). B_so and B_phi are converted to lengths by l = sqrt(hbar/4eB), and alpha_R = 1.2e-12 eV m follows from hbar^2/(2 m l_so) with m not stated (Fig. 5d, f).

**What standard practice requires.** The HLN and Maekawa-Fukuyama forms are two-dimensional, diffusive and perturbative; their prefactor is of order one and the correction is a small fraction of the conductance in units of e2/(pi h) [C-005, C-006]. The check of the diffusive regime is explicit: the field is far below the elastic-scattering field [C-008]. For the Rashba parameter, the mass is stated and l_so and the mean free path are checked against independent transport values, and the mechanism is shown from tau_so against tau_p [C-003]. For STA itself, the amplitude of the correction is 0.1-0.3 in units of e2/(pi h) for 2D films on an insulating substrate, with alpha_R of 0.9-1.7e-12 eV m [C-002].

**Assessment.** Gap, and the gap is serious. The fit curves follow the data (E-03), but the amplitude is 9e5 times e2/(pi h), equal to 45 % of the zero-field conductance at 5 T, which is a classical size and not a quantum correction (E-01, E-02); the diffusive condition is met only for fields of a few mT and the fit runs to 5 T (E-01); the HLN prefactor and its sign contradict the paper's own statement (E-02); l_phi (35 nm) exceeds the film thickness (22 nm), which is the 2D regime where alpha should be near one (E-02, E-09); the mass is missing and l_so spans 4-12 nm, so alpha_R spans 3.4e-12 to 1.1e-12 eV m (E-10); B_so rises four- to eight-fold near 10 K for two films (E-06). Classical orbital MR from a high-mobility channel, which is the alternative that Topic 4 leaves open, is not tested. The ranking in Fig. 5(d), the paper's own figure, puts STA below LAO/STO and several KTO and STO interfaces (F-02), and the claim that the Rashba splitting is observed, and is an interface property, is not supported (E-11, F-01, F-05).

**Claims affected.** E-01 to E-11, F-01, F-02, F-03, F-04, F-05.

**What would close it.** The quantum correction in units of e2/(pi h) with the fit restricted to the diffusive window (a few tens of mT) and a stated prefactor; the effective mass and the independent mean free path; fit residuals and parameter intervals; angle-dependent magnetoresistance (perpendicular against parallel field) to establish two-dimensionality; and a direct probe of the spin splitting (ARPES, gate-tuned WAL, spin-to-charge conversion).

## Topic 7: Consistency across techniques, replication, uncertainty and data availability

**What the paper does.** Quantities from different techniques are used together: sheet conductance, Hall density, mobility, B_so, l_so and alpha_R. The paper states no uncertainty for any fitted or derived quantity, does not state how many samples were measured for each condition, and offers data "upon reasonable request"; no code is mentioned. Thickness labels differ between sections (41.2 against 44.6 nm; 8.3 against 8.6 nm; 56.8 against 56.2 nm).

**What standard practice requires.** Quantities obtained in different ways must agree in scale and units: the sheet conductance from rho(T), the sum of channel conductances in the Hall fit, the Hall angle, the amplitude in S/um in Fig. 5(a) and the mean free path against the transport field. Each result needs an uncertainty, a sample count, and either shared data or a method described well enough to repeat. The cited works report fit ranges, uncertainties and independent checks [C-003, C-004].

**Assessment.** Gap. The supplement is generous (many films, figures and a table), which is what made the cross-checks possible. The cross-checks fail: 35.6 S against 0.025-0.040 S (D-07), a Hall angle of 20 against a maximum fitted mobility of 3000 cm2/Vs (D-07), and a 1e6 prefactor against alpha = -1 (E-02). The numbers disagree between text, table and figure in several places (A-11, B-09, B-01, D-10). No uncertainty accompanies Ta4+, RRR, MR, n, mu, B_phi, B_so, l or alpha_R, and nothing says whether any result was replicated on another film.

**Claims affected.** A-09, B-02, B-09, D-07, D-10, E-02, E-07, F-01.

**What would close it.** A table of every fitted quantity with its interval and fit window; the number of independent films per condition; deposition of the raw field-sweep data and the fitting scripts; and a single list of thicknesses used in all sections.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | Topic 7; "upon reasonable request" only |
| P-2 | Analysis repeatable or code available | departs | Topics 5, 6, 7; E-10, D-07 |
| P-3 | Uncertainty on each quantity | departs | Topic 7; A-09, E-07, D-11 |
| P-4 | Uncertainty carried into derived values | departs | Topic 6; E-10, D-11 |
| P-5 | Calibration and thickness | not enough detail to tell | Topic 1; XRR thickness from pulse count is described, instrument calibration is not |
| P-6 | Control where the effect should be absent | departs | Topic 2; B-03, B-07 |
| P-7 | Ordinary alternatives tested | departs | Topics 4, 5, 6; D-08, E-01 |
| P-8 | Processing steps described | departs | Topic 6; E-01 (S/um conversion), E-10 |
| P-9 | Raw next to processed data | departs | Topics 4, 5; C-04, D-06 |
| P-10 | Features survive changes in fit range | departs | Topics 5, 6; D-07, E-06 |
| P-11 | Evidence strong for tier-3 claims | departs | Topic 6; D-08, E-11, F-01, F-03 |
| P-12 | More than one independent measurement | departs | Topic 6; E-11, F-01, F-05 |
| P-13 | Conclusions match results | departs | Topics 5, 6; F-01, F-03 |
| P-14 | Values beyond established limits flagged | departs | Topic 2; B-05, B-07, F-02 |
| P-15 | Same value and units everywhere | departs | Topics 1, 3, 7; A-11, B-09, B-10 |
| P-16 | Derived numbers recomputable | departs | Topic 6; E-10, D-03, D-04 |
| P-17 | Figures show what text says | departs | Topics 2, 5; B-01, D-10, A-11 |
| P-18 | Separate panels show different data | not enough detail to tell | Topic 7; B-02 (which film Fig. 3 shows is not stated) |
| P-19 | Number of independent samples stated | departs | Topic 7; B-02, D-11 |
| P-20 | Effect sizes with intervals | departs | Topic 6; E-03, D-11 |
| P-21 | Analysis choices fixed or disclosed | departs | Topic 5; D-07, E-01 |
| P-22 | Scatter and curve marking | not enough detail to tell | Topic 6; E-03 (data and fit are distinguished, but no residuals or noise level) |
| P-23 | HLN used within its regime | departs | Topic 6; E-01, E-02 |
| P-24 | alpha_R mechanism and mass stated and checked | departs | Topic 6; E-10 |
| P-25 | WAL fit identifiable, classical terms separated | departs | Topic 6; E-03, E-04, E-05 |
| P-26 | Multi-carrier fit identifiable | departs | Topic 5; D-06, D-07 |
| P-27 | Sum rule and MR reproduced | departs | Topic 5; D-07 |
| P-28 | Film separated from interface and substrate | departs | Topic 2; B-03, B-07 |
| P-29 | T^2 term and electron-phonon scattering | departs | Topic 3; B-11, B-12 |
| P-30 | Oxygen-deficient STO properties used consistently | departs | Topic 5; D-07, D-09 |

## Effect on verdicts

No verdict changed. The cross-technique checks of Topics 5-7 (sum rule, Hall angle, WAL amplitude, l_e against B_tr) had already been made while each claim was scrutinised in Phase 3, so they are reflected in the verdicts of D-07, E-01, E-02 and E-10 and in the claims that depend on them.
