# Phase 5: Methods deep-dive

## Topic 1: Film growth and sample description

**What the paper does.** Methods pp. 1–2 and Table I give chamber, target, gas flows, pressure, ion-source geometry, ion energy and current, pre-sputter and etch steps, and profilometer thickness (200 nm). Growth is in the same chamber geometry and ion settings as refs. 4 and 18 [C-001, C-002].

**What standard practice requires.** Repeatable growth conditions for every film, including substrate temperature and how it is measured, and deposition rate (T-THIN-FILM-GROWTH 1, 2).

**Assessment.** Gap. The process description is fuller than many thin-film papers, but the parameters that vary between films are reported inconsistently: power density 3.18–4.82 (text) vs 2.41–4.82 (Table I) vs a 4.39 W cm−2 series in Fig. 8 only; deposition temperature 300–500 °C (Table I) vs room temperature and 250 °C (text). N2 flow is given in sccm (Fig. 1) and p(N2) without unit (Fig. 7). There is no table of films, so it is not possible to tell which films appear in which figure. Deposition rate and how substrate temperature was measured are not given.

**Claims affected.** A-03, A-05, B-01, B-10, D-09, E-05.

**What would close it.** A per-film table: power density, N2 flow and p(N2) with unit, deposition temperature, thickness, R□ (with the temperature at which it was measured), Tc with criterion, T0 and fit window, and the figures each film appears in.

## Topic 2: Structure and composition

**What the paper does.** Symmetric XRD (instrument and wavelength not stated) on four films (Fig. 2); SEM cross sections on three films and column widths for ten (Fig. 3). No composition measurement.

**What standard practice requires.** For claims that structure does not change, quantified peak positions and widths and a detection limit for other phases (T-XRD 2, 4, 8); for column widths, how many columns were measured and how (T-ELECTRON-MICROSCOPY 5, T-IMAGE-ANALYSIS 6, 7); for any film whose properties are attributed to growth chemistry, composition measured on the film (T-THIN-FILM-GROWTH 4). A nitrogen-flow series of a reactive nitride is the case where composition matters most; ref. 19 reports mixed phases at high nitrogen fraction in sputtered ZrNx [C-008].

**Assessment.** Gap. The XRD and SEM data shown are clear and support qualitative statements (cubic ZrN, (111) dominant, narrowing columns with R□). Nothing is quantified, and composition is not measured, which leaves "disorder" undefined and inseparable from stoichiometry or a second phase.

**Claims affected.** B-03, B-04, B-05, B-07, B-08, B-12, F-02.

**What would close it.** RBS/ERDA or calibrated XPS depth profiles of N/Zr and O; tabulated (111) position and FWHM with an internal standard; rocking curves; a stated method and count for column widths with error bars.

## Topic 3: Transport measurement

**What the paper does.** Four-probe PPMS measurement with Al contact pads; most films 300–3 K, some to 100 mK (p. 2). Fig. 1 is normalised to 90 K; Fig. 4a to 4.5 K.

**What standard practice requires.** Contact geometry and ohmicity, geometric conversion to R□, excitation level and heating checks at the lowest temperatures (T-TRANSPORT 1, 2, 6).

**Assessment.** Gap in reporting. None of these is stated. R□ is the paper's organising variable ("samples are organized and compared using electrical transport metrics", p. 2) but how it was obtained, and at what temperature, is not given. Resistance flattening below ≈ 0.05 K for the 6 sccm film (Fig. 1) is what electron heating also produces; excitation is not stated. Zero resistance is visible in Figs. 1 and 4a.

**Claims affected.** B-01, F-01, and every claim indexed by R□.

**What would close it.** Contact layout, R□ formula and temperature, excitation current, and the current dependence of the lowest-temperature data.

## Topic 4: Hopping analysis and the meaning of T0

**What the paper does.** Linearises ln R against T−1/4, T−1/2 and 1/T over 15–50 K for one film (Fig. 5), fits Mott VRH to 25 room-temperature films (Fig. 7; window 15–50 K in the text, 5–50 K in the caption), and reads T0 as a localization measure (pp. 4–5).

**What standard practice requires.** A VRH assignment applies only where the hopping length exceeds the localization length, i.e. below the Mott temperature [C-009]; in practice (T0/T)^p well above 1, a consistent localization length for a stated density of states, and a derivative (reduced activation energy) analysis that tests the exponent over a wide range (P-42 to P-44; the last two are unverified judgement, no benchmark opened).

**Assessment.** Gap, decisive for the paper's localization claims. Every T0 in Fig. 7 (≈ 5 × 10⁻⁵ to ≈ 0.6 K) is orders of magnitude below the fit window, so (T0/T)^1/4 ≈ 0.03–0.45 and the hopping factor changes R by ≈ 1–12 % across the window. That is outside the Mott regime. The linear-looking T−1/4 plot is a valid empirical description (D-03), but the parameter extracted is not a hopping energy, and its rise with R□ is what any growing weak upturn would give. Disordered-metal quantum corrections are not tested.

**Claims affected.** D-04 (Contradicted), D-02, D-05, D-07, D-08, D-09, E-02, E-03, F-03, F-05.

**What would close it.** w(T) = d ln R/d ln T over 2–100 K for representative films; fits of √T (interaction) and ln T forms; normal-state magnetoresistance; extracting T0 only where (T0/T)^1/4 ≫ 1.

## Topic 5: Upper critical field and coherence length

**What the paper does.** Midpoint Hc2(T) for one unidentified film, 2.0–3.1 K (T/Tc ≥ 0.65), fitted with parabolic, orbital-WHH and free-exponent forms; model comparison by R²; ξ from the GL relation (pp. 3–4, Fig. 4). The paper itself states that the extrapolation is model-dependent and gives all three values.

**What standard practice requires.** Hc2 criterion and field orientation (CL-SUPERCONDUCTIVITY 5), a comparison with the Pauli limit Hp ≈ 1.84 T/K × Tc [C-010] and inclusion of spin terms in WHH where Hc2 approaches Hp, parameter uncertainties and a model-comparison criterion that accounts for parameter count (T-MODEL-FITTING 4, 5, 7), and data on more than one film (T-REPRODUCIBILITY-ACROSS-SAMPLES 1).

**Assessment.** Partly sound: the fits are shown, the ξ arithmetic checks out (7.2, 5.5, 5.0 nm), and the model dependence is disclosed in the text. Gaps: the measured Hc2 at 2 K (≈ 5 T) is close to Hp ≈ 5.7 T, so the deviation from orbital WHH is what spin limiting produces, and this is not considered; the abstract quotes 6.4 T and 7 nm without the model caveat; field orientation, criterion details and film identity are not given; the 9.8 T data are not shown; dilution-refrigerator data that could anchor low T are not used for Hc2.

**Claims affected.** C-02, C-04, C-05, C-06, C-07, C-09.

**What would close it.** WHH fit with Maki α and λso; Hc2(T) to T/Tc ≲ 0.3 on two or more films; stated orientation and criterion.

## Topic 6: Consistency between figures and statistics

**What the paper does.** Figs. 7 and 8 are presented as the same kind of fit on films from the same programme; Fig. 3d and Fig. 7 relate structure and T0 to R□; numbers in the abstract and text summarise these.

**What standard practice requires.** The same quantity with the same value everywhere; counts per result; correlations with effect sizes (C-CONSISTENCY 1, 4; C-STATISTICS 1, 2).

**Assessment.** Gap. Fig. 8's series do not match Fig. 7's (a 4.39 W cm−2 series absent from Fig. 7; T0 ≈ 0.1 K triangles in Fig. 8 vs ≤ 0.012 K in Fig. 7; 11 vs 5 squares). The R□ span is stated as "almost three orders of magnitude" against ≈ 1.4 decades in the figures. The T0 endpoints in the text (10⁻⁵, 10⁻¹ K) differ from Fig. 7 (≈ 5 × 10⁻⁵, ≈ 0.6 K). No uncertainty is attached to any quantity, and no correlation coefficient to any trend. Counts are given for Fig. 7 only.

**Claims affected.** B-06, D-07, D-09, E-01, E-05.

**What would close it.** The per-film table of Topic 1; correlation statistics for Figs. 3d, 7, 8.

## Topic 7: Availability

**What the paper does.** No data or code statement; no supplementary material; the 9.8 T data and full-range R(T) curves are not shown.

**What standard practice requires.** Data behind figures available, analysis described in enough detail to repeat (C-AVAILABILITY 1, 2).

**Assessment.** Gap. Fits (Eqs. 1–3, VRH) are described in outline; smoothing of "ZrN15" is not described.

**Claims affected.** C-06, D-01, D-02, B-10.

**What would close it.** Deposit R(T), R(T, H) and XRD data with the per-film table; describe smoothing and fit procedures.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 7 |
| P-2 | Analysis repeatable | not enough detail to tell | Topics 4, 5, 7 |
| P-3 | Uncertainties stated | departs | Topic 6; C-05, B-07 |
| P-4 | Uncertainty propagated to ξ | departs | C-07; Topic 5 |
| P-5 | IBAS vs conventional control | departs | A-02, F-03 (optional for these claims) |
| P-6 | Alternatives tested | departs | B-12, D-04, C-04, E-02, E-03 |
| P-7 | Processing steps described | departs | B-10; Topic 7 |
| P-8 | Robust to fit window and criterion | not enough detail to tell | D-06; Topic 6 |
| P-9 | Conclusions no stronger than results | departs | D-08, F-03 |
| P-10 | Independent lines of evidence | departs | C-09, E-03 |
| P-11 | Values beyond established limits | departs | D-04 (T0 ≪ T), C-04 (Hc2 vs Hp) |
| P-12 | Same value everywhere | departs | A-03, A-05, B-06, D-06 |
| P-13 | Derived numbers recomputable | complies | C-07 (ξ), D-04 (T0 from Fig. 5); B-06 departs |
| P-14 | Figures show what text says | departs | B-10, D-09 |
| P-15 | Fig. 7 and Fig. 8 same samples | departs | D-09, E-05 |
| P-16 | Sample counts stated | departs | Topic 6 (Fig. 7 only) |
| P-17 | Correlations quantified | departs | B-07, D-06, E-01 |
| P-18 | Representative sample disclosed | departs | D-03, C-01 |
| P-19 | Contact configuration, ohmicity | not enough detail to tell | Topic 3 |
| P-20 | R to R□ conversion | not enough detail to tell | Topic 3; B-01 |
| P-21 | Excitation and heating | not enough detail to tell | Topic 3; F-01 |
| P-22 | Zero resistance | complies | C-01; Figs. 1, 4a |
| P-23 | Tc criterion | departs | B-01, E-01 |
| P-24 | Hc2 criterion and orientation | departs | C-01, C-03 (midpoint stated; orientation not) |
| P-25 | Superconducting phase identified | complies | Fig. 2 (cubic ZrN only phase seen) |
| P-26 | Growth conditions complete | departs | Topic 1 |
| P-27 | Thickness measured | complies | A-04 |
| P-28 | Composition measured | departs | B-12, F-02; Topic 2 |
| P-29 | XRD peaks assigned | complies | Fig. 2 |
| P-30 | Secondary-phase detection limit | departs | B-03 |
| P-31 | Peak-shift calibration | departs | B-04 |
| P-32 | More than symmetric scan | departs | B-03, C-10 |
| P-33 | Columns measured, how chosen | departs | B-07 |
| P-34 | SEM conditions | departs | B-09 |
| P-35 | Column segmentation rule | departs | B-07 |
| P-36 | Free parameters vs data range | departs | C-03, C-05 |
| P-37 | Residuals shown | departs | C-03, D-03 |
| P-38 | Model-comparison criterion | departs | C-02, C-03 |
| P-39 | Fitted-parameter uncertainties | departs | C-03, C-05 |
| P-40 | Single-film Hc2 representative | departs | C-05, C-07 |
| P-41 | Spread related to sample properties | departs | B-01, E-02 |
| P-42 | Mott condition T0 ≫ T | departs | D-04; Topic 4 |
| P-43 | Exponent discrimination | departs | D-03, D-04 |
| P-44 | Localization length vs thickness | not enough detail to tell | D-08 (no density of states given) |
| P-45 | Pauli limit compared | departs | C-04, C-05 |
| P-46 | Field orientation given | departs | C-01, C-04 |

## Effect on verdicts

No verdict changed.
