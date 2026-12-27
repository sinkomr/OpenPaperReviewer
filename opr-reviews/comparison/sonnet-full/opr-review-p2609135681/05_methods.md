# Phase 5: Methods deep-dive

## Topic 1: Film growth and composition

**What the paper does.** 200 nm ZrN on high-resistivity Si(100); Zr target; Ar fixed at 30 sccm; N2 only through an end-Hall ion source at 100 eV and 0.5 A; 3 mTorr; pre-sputtering and Ar etching described (Sec. II, Table I).

**What standard practice requires.** Growth rate, substrate temperature and how it was measured, composition (N/Zr and oxygen) on the films reported, and thickness on those films [P-22, P-23]. Refs. 4 and 18 use a base pressure of 5e-9 Torr for the TiN series [C-002].

**Assessment.** Gap. Substrate temperature is inconsistent (Table I: 300-500 C; text: room temperature, 250 C, 500 C), power density is inconsistent (A-06), N2 'partial pressure' is never measured although it is a plot variable (Fig. 7), no composition measurement exists, and base pressure of 1e-7 Torr is not the 'ultra-high vacuum' described. Thickness verification by profilometer is sound.

**Claims affected.** A-06, B-02, B-06, B-07, B-08, E-02.

**What would close it.** A table of every film with N2 flow, power, substrate temperature, rate, thickness, R, Tc, and RBS or XPS composition including oxygen.

## Topic 2: Structural characterisation (XRD and SEM)

**What the paper does.** Four theta-2theta scans (Fig. 2); cross-section SEM of three films with widths for about ten films (Fig. 3d); zone labels by eye.

**What standard practice requires.** Fitted peak positions and widths with an angle standard, texture by rocking curve or pole figure, SEM conditions and a count of measured columns [P-24, P-25].

**Assessment.** Gap. The scans are consistent with cubic ZrN with a dominant (111); the abstract's 'no measurable change' is not quantified and the text reports a shift (A-07). Column widths show a clear trend (A-09) without counts or uncertainty.

**Claims affected.** A-07, A-09, A-10, A-11, A-12, A-13.

**What would close it.** Tabulated 2theta, FWHM and I(200)/I(111), rocking curves, and column counts with uncertainties.

## Topic 3: Transport measurement, sheet resistance and thermometry

**What the paper does.** Four-probe resistance in a PPMS with Al contact pads, 300 K to 3 K, some samples to 100 mK; base temperature 1.68 K in Fig. 1.

**What standard practice requires.** Excitation level, contact configuration, the formula for R, and the thermometer in field [P-20, P-21, P-31].

**Assessment.** Gap. A PPMS four-probe measurement with metal pads is a routine, sound technique. Excitation current, geometry factor, the temperature at which R is quoted and thermometer field correction are not stated. Zero resistance within a resolution and the residual value are not given (P-18).

**Claims affected.** B-01, B-02, D-03, D-05, C-01.

**What would close it.** State current and geometry and report the zero-resistance resolution.

## Topic 4: Tc definition and the Fig. 8 data set

**What the paper does.** Plots Tc against T0 (Fig. 8) for about 16 films; the Hc2 analysis uses the midpoint of the resistive transition.

**What standard practice requires.** A stated criterion for every Tc, uncertainties, and all samples including those without a transition [P-12, P-14, P-18].

**Assessment.** Gap. The Fig. 8 criterion is not stated; films without Tc above 1.7 K are absent; symbols group by power density, which separates Tc levels at similar T0.

**Claims affected.** C-01, C-02, C-03.

**What would close it.** A table with Tc (onset, midpoint, zero), T0 and its fit window for all films.

## Topic 5: Hc2(T) fitting

**What the paper does.** Midpoint Hc2 for 0.25 to 5 T; three forms compared by R2 over about 2 to 3.05 K; extrapolation to T = 0; 9.8 T repeat not shown.

**What standard practice requires.** Data well below Tc, uncertainties and correlations of fit parameters, residuals, a criterion that penalises parameters, spin and spin-orbit terms and the Pauli limit [P-26, P-29].

**Assessment.** Gap, with good practice noted: the authors state that none of the fits is anchored near T = 0, give all three extrapolations (6.4, 10.9, 13.0 T) and call Eq. 3 'only empirical'. The headline numbers nevertheless appear in the abstract without that range.

**Claims affected.** D-03, D-04, D-05, D-06, D-07, D-09.

**What would close it.** Dilution-refrigerator Hc2 to 0.1-0.3 K, full WHH fits and the Pauli comparison.

## Topic 6: Hopping analysis

**What the paper does.** Linearised plots for one film (Fig. 5), three films by deposition temperature (Fig. 6), T0 for 25 films (Fig. 7).

**What standard practice requires.** Quantitative discrimination of exponents, T0 consistent with the measurement regime, and alternatives such as weak localisation and tunnelling [P-27, P-28]. A survey of Mott hopping describes it as a low-temperature law [C-001].

**Assessment.** Gap. The fitted T0 (6e-5 to 0.7 K) is far below the 15-50 K fit window and R varies by a few per cent; discrimination between exponents is visual, and the fit window differs between text (15-50 K), Fig. 7 caption (5-50 K) and Fig. 5 caption (15-50 K).

**Claims affected.** B-04, B-05, B-06, B-09, B-10, B-12, C-03.

**What would close it.** A logarithmic-derivative analysis over 2-100 K, tabulated T0 with fit windows and uncertainties.

## Topic 7: Statistics, sample set and reproducibility

**What the paper does.** Fig. 7 legend suggests 25 room-temperature films (n = 5, 5, 15); trend lines drawn without statistics.

**What standard practice requires.** Number of independent growth runs, spread between samples related to measured properties, correlation statistics [P-12, P-15, P-32].

**Assessment.** Gap. No uncertainty is given for any fitted quantity; no repeat growths are described; the scatter at fixed R in Fig. 7 (about one decade in T0) is not discussed.

**Claims affected.** B-02, B-08, B-10, C-01, E-01.

**What would close it.** Spearman coefficients with intervals, repeat growths at two conditions.

## Topic 8: Consistency, data and code availability

**What the paper does.** No data or code statement; no supplementary material.

**What standard practice requires.** A data location or reason [P-1, P-2]; one value per quantity [P-17].

**Assessment.** Gap. Disagreements: R range (abstract 'four orders', text 'almost three', figures under two decades), power density (four versions), deposition temperature (two versions), fit windows (15-50 K and 5-50 K), 'Anders, 2009' against 2010, T0 upper value (0.1 K against 0.4-0.7 K in Fig. 7), and the T0 of the 4.39 W/cm2 series in Fig. 8 (about 0.1 K) against Fig. 7 (at most about 0.013 K). The reference list repeats refs. 19/20 and 1/22 and lists refs. 30-36 without citing them.

**Claims affected.** A-06, A-08, B-09, B-10, E-02.

**What would close it.** A data deposit (R(T), XRD, SEM tables) and a corrected parameter table.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 8 |
| P-2 | Analysis repeatable | departs | Topics 5, 6 |
| P-3 | Uncertainties stated | departs | D-04, D-07; Topic 7 |
| P-4 | Uncertainties carried through | departs | D-07; Topic 5 |
| P-5 | Calibration described | not enough detail to tell | Topic 3 |
| P-6 | Control comparison (conventional sputtering) | departs | A-03, E-01 |
| P-7 | Protection against expectation | not enough detail to tell | Topic 4 |
| P-8 | Alternatives tested | departs | B-04, B-08, C-04, D-09 |
| P-9 | Processing steps described | departs | B-05, B-06 |
| P-10 | Unprocessed data shown | departs | B-03, D-06 |
| P-11 | Robustness to processing | not enough detail to tell | Topics 5, 6 |
| P-12 | Number of independent samples | departs | B-10, C-01 |
| P-13 | Effect sizes, not thresholds | departs | D-03, D-04 |
| P-14 | Analysis choices disclosed | departs | C-01, B-06 |
| P-15 | Scatter fits measurement | departs | A-09, B-10, C-02 |
| P-16 | Evidence matches claim size | departs | C-03, B-12 |
| P-17 | One value per quantity | departs | A-06, A-08, B-09; Topic 8 |
| P-18 | Zero resistance and Tc criterion | not enough detail to tell | Topics 3, 4 |
| P-19 | Field response and Hc2 criterion | complies in part | D-01, D-05 |
| P-20 | Contacts and excitation | not enough detail to tell | Topic 3 |
| P-21 | R to sheet resistance, thickness | complies in part | A-01; Topic 3 |
| P-22 | Growth conditions complete | departs | A-06; Topic 1 |
| P-23 | Thickness and composition measured | departs | A-01; Topic 1 |
| P-24 | XRD peaks, calibration, texture | departs | A-07, A-12 |
| P-25 | SEM sampling | departs | A-09, A-10 |
| P-26 | Fitting practice | departs | D-04, B-05 |
| P-27 | VRH regime and discrimination | departs | B-04, B-12 |
| P-28 | VRH alternatives | departs | B-04 |
| P-29 | Pauli limit and full WHH | departs | D-03, D-05 |
| P-30 | Structure-zone assignment | departs | A-11 |
| P-31 | Thermometry | not enough detail to tell | Topic 3 |
| P-32 | Variation between samples | departs | B-02, E-01 |

## Effect on verdicts

No verdict changed.
