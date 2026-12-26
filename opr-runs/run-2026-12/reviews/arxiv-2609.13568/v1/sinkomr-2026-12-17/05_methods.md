# Phase 5: Methods deep-dive

Citation ids: C-001 Draher et al. (ref 4), C-003 Chen et al. preprint (ref 29), C-011 Beloborodov et al. (granular systems review), C-012 Clogston 1962 (record only), C-013 Mayadas and Shatzkes (record only), C-014 Lee and Ramakrishnan (record only).

## Topic 1: Film growth and how it is reported

**What the paper does.** Reactive dc sputtering of a 3 in Zr target in Ar with N2 supplied only through an end-Hall ion source at 100 eV, 0.5 A, 200 nm films on Si(100), N2 flow, power density and substrate temperature varied (Sec. II, Table I, p2). The deposition setup is described in detail (distances, angles, base pressure, purities, pre-sputtering).

**What standard practice requires.** The same group's earlier IBAS papers (C-001) compare IBAS with conventional sputtering at matched conditions and report growth conditions of each film. A growth series is normally tabulated film by film.

**Assessment.** Gap in reporting, sound in setup. The tool, geometry and purities are well documented. The per-film conditions are not given; Table I disagrees with the text and figures on power (2.41, 3.18 and 3.29 W/cm^2 and 4.39 and 4.82 W/cm^2 appear) and temperature (300 to 500 C against room temperature and 250 C); the "N2 partial pressure" in Fig. 7 has no stated origin or units, although N2 enters only through the ion source. No non-IBAS reference film is shown.

**Claims affected.** A-01, A-02, B-02, E-01, E-02.

**What would close it.** A per-film table of flow, power, substrate temperature, thickness and R_s, and matched conventional-sputtering films.

## Topic 2: Composition and independent measures of disorder

**What the paper does.** Sheet resistance is used as the measure of disorder (p2). XRD (four films) and cross-section SEM (nine films for width) are the only structural probes. No composition measurement (N/Zr, oxygen), Hall measurement, residual resistivity ratio or strain analysis is shown.

**What standard practice requires.** The ZrNx work of Chen et al. (C-003, opened) measured composition by EDX, interstitial N by STEM, Hall density and Raman intensity alongside resistivity, because stoichiometry sets both Tc and resistivity.

**Assessment.** Gap. The central variable, "disorder", is never separated from stoichiometry, oxygen content or carrier density, and every later interpretation leans on it. XRD and SEM are well displayed and show a clear microstructure trend (A-08).

**Claims affected.** A-04, A-07, C-05, D-02, E-02, E-03.

**What would close it.** Composition including oxygen, Hall density and mobility, and residual resistivity ratio for the films of Figs. 7 and 8.

## Topic 3: Four-probe transport, Tc and sheet resistance

**What the paper does.** Four-probe measurements in a PPMS with Al contact pads; most films 300 K to 3 K, some to 100 mK in a dilution refrigerator (p2; Acknowledgements). The R(T) curves of Fig. 1 are smooth and densely sampled, with a base temperature of 1.68 K and one measurement to about 0.05 K.

**What standard practice requires.** The sheet-resistance geometry and the temperature at which it is quoted, the Tc criterion, the measuring current and the contact arrangement are stated; superconducting contact pads are avoided or addressed below their Tc.

**Assessment.** Sound in data quality, gap in definition. Neither the temperature at which R_s is quoted nor the Tc criterion is stated (Figs. 1, 8). The Al pads (superconducting below about 1.2 K) bear on the 0.05 K curves of Fig. 1, and the paper does not say whether the voltage probes were Al. The stated 3 K floor disagrees with the data (A-03). The 4 and 6 sccm curves of Fig. 1 coincide to about 0.03 over 1.4 to 5 K; this is possible for two films but is a point to confirm.

**Claims affected.** A-03, B-01, B-02, B-03, D-01.

**What would close it.** State the geometry, the temperature of R_s, the Tc criterion, and the contacts used in the dilution runs.

## Topic 4: Hc2 extraction, fitting and extrapolation

**What the paper does.** Hc2(T) from the midpoint of the resistive transition at about 20 fields, 0.25 to 5 T, T above 1.8 K (Fig. 4); three forms fitted (Eqs. 1 to 3), R^2 compared, and zero-temperature values extrapolated (p3-4). The text states that the fits are not anchored near T = 0.

**What standard practice requires.** The Hc2 criterion is the same in all fields and is stated; fits of different numbers of parameters are compared with a penalised criterion and parameter uncertainties; a zero-temperature value is measured or given as a range; the paramagnetic limit is checked (C-012, unverified judgement).

**Assessment.** Gap, with good raw data. The measurement across 20 fields is dense and clean. But: the plotted Hc2 points sit 0.15 to 0.3 K above the 50 % crossings of Fig. 4a (B-05); the curve labelled "BCS" is not Eq. 1 (B-06); the three curves use different Tc (about 3.03 K against 3.15 to 3.18 K); R^2 is not corrected for parameters and no uncertainties are given; the data cover T/Tc above 0.65, so the three forms are not distinguished where they differ; the Pauli limit (5.6 T) is not discussed; the 9.8 T repeat is not shown (B-12).

**Claims affected.** B-05, B-06, B-07, B-08, B-09, B-10, D-02.

**What would close it.** Hc2(T) down to 0.1 K, a stated criterion applied identically, the WHH form with spin terms fitted with a common Tc, and parameter uncertainties.

## Topic 5: Hopping analysis

**What the paper does.** ln R is plotted against T^-1/4, T^-1/2 and 1/T for one film over a window described as 15 to 50 K (Fig. 5); T0 is extracted from fits over 5 to 50 K or 15 to 50 K (Fig. 7 caption, text) for 25 films; films grown at other temperatures are shown in Fig. 6 with one smoothed.

**What standard practice requires.** The VRH regime requires T well below T0; the exponent is found from a local-exponent analysis over more than a decade in T, with the alternative laws (T^-1/2 for granular or Coulomb-gap hopping, weak localisation and interaction corrections) tested on the same data (C-014, C-011).

**Assessment.** Gap. The change in ln R across the window is 0.14; the fitted T0 values (at most 0.65 K) are far below the 5 to 50 K window, so the fits are in a regime where the form is not a hopping law (C-02). The window is stated differently in three places and Fig. 5 spans a different range from its caption. No residuals or fit-quality numbers are given, and one film is shown. The Fig. 6 statements about the temperature limits read opposite to the plotted agreement (C-06).

**Claims affected.** C-02, C-03, C-04, C-05, C-06, D-02.

**What would close it.** A local-exponent plot for several films including the most resistive, T0 with uncertainties and windows, and tests of T^-1/2 and weak-localisation forms.

## Topic 6: Statistics, replication and consistency across figures

**What the paper does.** One series of six films (Fig. 1), nine films with SEM widths (Fig. 3d), 25 films (Fig. 7) and 16 films (Fig. 8). No uncertainties are given on R_s, Tc, T0, widths, n or Hc2(0).

**What standard practice requires.** The set of films in each figure is defined and consistent; the number of independent growths is stated; run-to-run reproducibility is given; the independent variable covers the range in which the claim is made.

**Assessment.** Gap. The populations of Figs. 7 and 8 differ (counts per power density 5, 5, 15 against 3, 11, 2; a 4.39 W/cm^2 value not used elsewhere), superconducting films are not marked in Fig. 7, and Fig. 8 covers 0.9 decade of T0 where the text says nearly two (D-01). The scatter of T0 at fixed R_s is a factor of 5, with no estimate of run-to-run variation.

**Claims affected.** C-04, C-07, D-01, E-01.

**What would close it.** One table of all films with every quantity plotted, flags for superconducting films, and repeat growths.

## Topic 7: Data processing and availability

**What the paper does.** One data set is smoothed "to improve fitting accuracy" (Fig. 6 caption), without method or parameters; Tc and Hc2 criteria and fit windows are not specified in full; no data or code statement is made; the 9.8 T and 100 mK data are not shown.

**What standard practice requires.** Processing steps are described, raw data are shown or available, and the features claimed survive reasonable changes of parameters.

**Assessment.** Gap. The smoothing is applied before the fit that the figure is used to illustrate; the effect on T0 is not tested; availability is not addressed.

**Claims affected.** B-12, C-06, D-01.

**What would close it.** Raw and processed curves side by side, the processing parameters, and a data statement.

## Topic 8: Structural characterisation (XRD and SEM)

**What the paper does.** Four theta-2theta patterns (Fig. 2) and three SEM cross sections plus nine widths (Fig. 3); zone labels from Anders (p3).

**What standard practice requires.** XRD radiation and scan parameters, fitted positions and widths with uncertainties, rocking curves for texture; SEM width definitions and counts.

**Assessment.** Sound in what is shown, gap in method. The (111) dominance across all four films and the columnar-width trend are clear. XRD method is absent from the Methods; the narrow feature near 56.3 degrees in Fig. 2 is narrower than the (111) peak and sits below the dashed (220) position (Q-4), so its assignment is open. No peak widths or positions are tabulated, so the abstract statement of "no measurable change in long range crystallinity or order" and the lattice-spacing interpretation (A-05, A-07) cannot be checked.

**Claims affected.** A-05, A-06, A-07, A-08, A-09, A-10, A-12.

**What would close it.** The XRD method, a table of positions and widths, a rocking curve, and the SEM width protocol.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data availability | departs | Topic 7 |
| P-2 | analysis described or code | departs | Topics 4, 5, 7 |
| P-3 | uncertainties stated | departs | A-05, B-08, C-04; Topics 4, 6 |
| P-4 | uncertainty carried through | departs | B-09, B-10; Topic 4 |
| P-5 | calibration described | not enough detail to tell | A-03; Topic 3 |
| P-6 | control comparison (non-IBAS) | departs | E-02; Topic 1 |
| P-7 | alternatives tested | departs | A-04, C-02, C-05, D-03; Topics 2, 5 |
| P-8 | processing steps described | departs | B-05, C-06; Topics 3, 7 |
| P-9 | unprocessed data available | departs | C-06, B-12; Topic 7 |
| P-10 | robustness to processing | departs | B-08, C-04; Topics 4, 5 |
| P-11 | tier-3 evidence strength | departs | D-02 |
| P-12 | independent lines of evidence | departs | C-02, C-05, D-02, E-02 |
| P-13 | conclusions match results | departs | C-05, E-02; Abstract |
| P-14 | values beyond established limits | departs | B-09 (Pauli limit), A-11 |
| P-15 | same quantity, same value | departs | A-01, A-02, C-04, D-01 |
| P-16 | derived numbers recomputable | complies | B-10 (xi recomputes to 7.2, 5.5 and 5.0 nm) |
| P-17 | figures show what text says | departs | B-03, B-05, C-06, C-07 |
| P-18 | separate measurements, separate data | not enough detail to tell | Topic 3 (4 and 6 sccm); Topic 6 |
| P-19 | sample size and unit | departs | D-01, E-01; Topic 6 |
| P-20 | effect sizes with uncertainties | departs | B-06, B-08, D-01 |
| P-21 | analysis choices disclosed | departs | C-07, D-01; Topic 6 |
| P-22 | scatter fits the measurement | not enough detail to tell | C-04; Topic 6 |
| P-23 | Hc2 criterion stated and the same | departs | B-05; Topic 4 |
| P-24 | extrapolation and Pauli limit | departs | B-06, B-09; Topic 4 |
| P-25 | VRH self-consistency and alternatives | departs | C-02, C-05; Topic 5 |
| P-26 | resistance change against microstructure change | departs | A-09 |
| P-27 | non-IBAS reference film | departs | E-02, E-05; Topic 1 |
| P-28 | composition measured | departs | A-04, E-03; Topic 2 |

## Effect on verdicts

No verdict changed in Phase 5. Phase 7 changes are logged in 07_verification.md.
