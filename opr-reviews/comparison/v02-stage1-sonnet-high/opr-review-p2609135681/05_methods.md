# Phase 5: Methods deep-dive

## Topic 1: Film growth and sample description

**What the paper does.** Reactive IBAS of 200 nm ZrN on high-resistivity (100) Si; Zr target, Ar 30 sccm, N2 only through an end-Hall ion source (100 eV, 0.5 A), 3 mTorr, base pressure 1e-7 Torr, target and substrate cleaning steps stated (Sec. II, Table I). Power density, N2 flow and substrate temperature vary.

**What standard practice requires.** A table of the growth settings and measured outcomes for each film, composition, and repeats; the same-chamber IBAS versus non-IBAS comparison used in the authors' earlier IBAS papers [C-001, C-002].

**Assessment.** Gap. The description of the system is detailed and specific, which makes it repeatable in principle. But no run table links a film to its flow, power, temperature, R□, Tc and T0; the ranges in the text, Table I and Figs. 7 and 8 disagree (A-06, A-07); film numbers differ between Figs. 7 and 8 (25 versus 17, with a 4.39 W/cm² series absent from Fig. 7); p(N2) in Fig. 7 has no unit and no link to sccm; composition (N/Zr, O) is not measured although base pressure and Zr's reactivity make oxygen uptake an ordinary alternative to "nitrogen-driven disorder"; the ion power density (0.5 A × 100 V = 50 W given as ≈70 mW/cm²) implies a beam spread over ≈700 cm², which is not explained.

**Claims affected.** A-01, A-03, A-06, A-07, F-01, F-02, F-03.

**What would close it.** A supplementary run table and RBS or XPS composition.

## Topic 2: Structural characterisation (XRD and SEM)

**What the paper does.** θ-2θ XRD of four films (Fig. 2) and cross-section SEM of nine films with columnar widths (Fig. 3). XRD instrument, radiation and scan are not stated.

**What standard practice requires.** Peak positions and widths with uncertainty; a stated method and sample for width measurement; rocking curves for texture.

**Assessment.** Partly sound. The XRD shows (111)-dominant fcc ZrN in all films with no extra phase peaks in 25° to 60°, and the SEM images and Fig. 3d give a visible grain-width trend. Gaps: no fitted positions, FWHM or lattice parameters; the sharp spike near 56.4° (in all four traces) is not identified as film or substrate; no widths uncertainty. The XRD films (52.8, 266, 788, 1300 Ω/sq) and the SEM panels (747, 215, 52.8 Ω/□) share only the 52.8 value, and no figure identifies the film behind Figs. 4 and 5, so the link from structure to the Hc2 and VRH results is by R□ at best.

**Claims affected.** B-01 to B-08, E-08.

**What would close it.** A table of structural parameters per film, matched to the films in the transport figures.

## Topic 3: Transport measurements

**What the paper does.** Four-probe PPMS measurements with Al contact pads, 300 K to 3 K for most films and 100 mK for some (Sec. II); R(T) down to 1.68 K or 1.8 K in the figures.

**What standard practice requires.** Stated thermometry calibration, current and field orientation, the Tc criterion, and measurement of R□ at a stated temperature.

**Assessment.** Gap. Using aluminium pads for stable contacts is sensible, and the PPMS is a standard instrument. But the Tc criterion, current, R□ measurement temperature and which films reached 100 mK are not given; "300 K to 3 K" disagrees with the figures (1.68 K, 1.8 K, 1.9 K); Fig. 1 and Fig. 4 use different normalisation temperatures (90 K and 4.5 K).

**Claims affected.** A-02, A-05, C-04, E-05.

**What would close it.** Stated criteria and a measurement table per film.

## Topic 4: Hc2 analysis and coherence length

**What the paper does.** Midpoint-of-transition Hc2 from about 20 fields between 0.25 and 5 T, three fit forms, R² values, and ξ from Eq. 4 (Sec. III p3-4; Fig. 4).

**What standard practice requires.** A defined criterion, data to low fractions of Tc, full WHH with spin-orbit and Pauli terms, uncertainties, and caution about extrapolation. The group's own TiN paper notes the WHH method is "well founded in the region close to Tc" [C-001].

**Assessment.** Partly sound. The paper compares three forms, states that none is anchored near T = 0 and shows the spread of extrapolations (6.4 to 13.0 T); this candour limits C-04 and C-08. The recomputed ξ values (7.17, 5.49 and 5.03 nm) match the paper. Gaps: no uncertainties; the film is unidentified; the WHH curve's slope at Tc (≈4.9 T/K implied) differs from the slope implied by the free-exponent fit (≈7.3 T/K); WHH and BCS curves reach zero at ≈3.15 to 3.2 K while the data reach it at ≈3.05 K; the orbital-only WHH form; statements on 9.8 T runs without data; the paper's own claim that the resistive transition marks network coherence (E-09) conflicts with using its midpoint as a pair-breaking field.

**Claims affected.** C-01, C-03, C-04, C-05, C-07, C-08, E-09.

**What would close it.** Hc2 to about 0.3 Tc with a stated criterion, and fit uncertainties.

## Topic 5: VRH analysis and T0

**What the paper does.** Linearised ln R versus T^-1/4, T^-1/2 and 1/T for one film (Fig. 5), three unlabelled films (Fig. 6), and T0 from a "15-50 K" or "5-50 K" window for 25 films (Fig. 7).

**What standard practice requires.** T0 much larger than the fit temperatures, a comparison of competing laws over a wide resistance range (local activation energy w(T)), tests of weak localization and interaction forms for low-R□ films, and fit windows chosen in advance [C-011, not opened; unverified judgement].

**Assessment.** Gap. Showing three linearisations is a good first step. But the resistance changes by only about 15 % over the window, T0 ≈ 5e-5 to 0.65 K is far below the fit temperatures, the films are mostly at R□ ≪ h/e², the Mott and ES forms are not distinguished, the window is stated inconsistently, and Fig. 6 shows the fit line failing over much of the range used (D-04, D-05, D-06).

**Claims affected.** D-02 to D-06, E-01, E-03, E-04, E-07, E-08, F-01.

**What would close it.** w(T) plots, alternative-law fits and a stated window for each film.

## Topic 6: Data processing

**What the paper does.** Normalisation to R(90 K) and R(4.5 K); midpoint Hc2; smoothing of one data set ("ZrN15 data was smoothed to improve fitting accuracy"); linear fits in different windows; a log-log "quadratic fit" trend line in Fig. 7.

**What standard practice requires.** Each step described with parameters, raw data alongside, and the result checked against a change of parameters.

**Assessment.** Gap. The smoothing is disclosed, which is the right thing, but its parameters are not and the sample is not identified; no fit windows are varied; the Fig. 7 trend line is described as a guide, which is fair.

**Claims affected.** C-04, D-04, D-06, E-01.

**What would close it.** A processing table and raw-data insets.

## Topic 7: Statistics, sample selection and consistency between figures

**What the paper does.** 25 films in Fig. 7 (5, 5, 15 by power), 17 in Fig. 8 (3, 11, 3), 9 in Fig. 3d, 4 in Fig. 2, 6 in Fig. 1.

**What standard practice requires.** The number of independent films per result, which films are used for which figure, and a reason for exclusions.

**Assessment.** Gap. The number of independent films is visible in the legends but not stated in the text, nothing says whether the same films appear across figures, and Fig. 8 is restricted to films with Tc above about 1.7 K without saying so; no uncertainties anywhere on Tc, T0, R□ or widths; no repeats at identical settings, so film-to-film reproducibility is unknown.

**Claims affected.** A-01, B-05, E-01, E-05, E-06, E-07.

**What would close it.** A single table of all films with the subset used in each figure.

## Topic 8: Availability of data and code

**What the paper does.** No data or code statement; no supplementary material.

**What standard practice requires.** A pointer to the data behind each figure and enough analysis detail to repeat the fits [Core card C-AVAILABILITY; benchmark sources not opened].

**Assessment.** Gap. Fit procedures (weights, windows, parameter bounds) are not described and data are not available.

**Claims affected.** C-01, C-04, D-04, E-01, E-05.

**What would close it.** Deposit the R(T), R(T,H) and XRD data for the films shown and the fit scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 8 |
| P-2 | Analysis repeatable | departs | Topics 5, 6, 8; D-05 |
| P-3 | Uncertainty on headline quantities | departs | C-04, C-08, E-01; Topic 7 |
| P-4 | Uncertainty carried through | departs | C-08; Topic 4 |
| P-5 | Calibration described | not enough detail to tell | Topic 3; A-09 |
| P-6 | Control for IBAS and composition | departs | A-01, F-02; Topic 1 |
| P-7 | Choices fixed in advance | not enough detail to tell | E-05; Topic 5 |
| P-8 | Alternatives tested | departs | B-06, D-04, E-04, E-08, F-01 |
| P-9 | Processing steps described | departs | Topics 3, 6; B-01 |
| P-10 | Raw data beside processed | departs | C-07; Topic 6 |
| P-11 | Robustness to fit window | departs | C-01, D-03, D-04 |
| P-12 | Evidence for tier-3 claim | departs | E-07 |
| P-13 | Independent lines of evidence | departs | D-04, E-04, F-01, F-02 |
| P-14 | Conclusions match results | departs | B-01, F-02, F-03, G-02 |
| P-15 | Comparison with established values | complies in part | C-09 (ξ compared with [8]); Tc not compared |
| P-16 | One value per quantity | departs | A-04, A-06, A-07, D-05, E-02 |
| P-17 | Numbers recomputable | complies | C-08, C-10; Topic 4 (ξ, ratios, ranges recomputed) |
| P-18 | Figures show what text says | departs | A-05, D-06, E-06; Figs. 1, 6, 7 |
| P-19 | Separate panels, separate data | not enough detail to tell | C-10 note; Fig. 1 (4 and 6 sccm curves coincide above 1.5 K) |
| P-20 | Number of films stated | departs | Topic 7; A-01 |
| P-21 | Effect sizes not thresholds | departs | C-01, C-05 |
| P-22 | Exclusions disclosed | departs | E-05, E-06, E-07 |
| P-23 | Scatter fits measurement | not enough detail to tell | B-05, E-01, E-05 (no error bars) |
| P-24 | T0 compared with T | departs | D-04 |
| P-25 | Mott versus alternatives | departs | D-03, D-04 |
| P-26 | WHH full form, slopes, extrapolation | departs | C-01, C-04, C-06 |
| P-27 | Tc and Hc2 criteria; film identified | departs | C-04, C-08 |
| P-28 | IBAS control | departs | F-02, F-04 |
| P-29 | Composition measured | departs | B-04, F-01, F-03 |
| P-30 | Tc versus disorder across all films | departs | E-05, E-07 |

## Effect on verdicts

No verdict changed.
