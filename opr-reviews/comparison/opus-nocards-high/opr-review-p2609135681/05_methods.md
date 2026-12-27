# Phase 5: Methods deep-dive

Seven topics. Topics 1 and 2 cover the analyses that the headline claims rest on. Topics 3–7 cover problems that affect several claims at once.

## Topic 1: VRH analysis of R(T) (Figs. 5–7)

**What the paper does.** ln R is plotted against T−1/4, T−1/2 and 1/T for one film (Fig. 5). The most linear form is chosen as the mechanism, and T0 is extracted from its slope for 25 films (Fig. 7). The fit window is stated as 15–50 K in the text and the Fig. 5 and Fig. 8 captions, but as 5–50 K in the Fig. 7 caption. Fig. 5's data span 5–49 K, and the Fig. 6 fits reach about 3 K. No uncertainties are given on T0, no alternative non-hopping forms are tested, and the Mott self-consistency condition is not checked.

**What standard practice requires.** A VRH assignment requires that the hopping length exceed the localization length over the fit window, R_hop/ξ = (3/8)(T0/T)^(1/4) > 1 [C-001]. Comparing linearity in three plots is weak evidence for an exponent. A method that resolves the exponent, such as the reduced activation energy w = −d ln R/d ln T, is preferred (P-24; my judgement, no source opened for it). Logarithmic corrections, σ = a + b ln T, should be compared for a disordered or granular metal [C-002].

**Assessment.** Gap, and it decides the paper's main interpretation.
- With T0 = 6×10⁻⁵–0.7 K and T = 5–50 K, R_hop/ξ = 0.01–0.23 for every film.
- Over 5–50 K, R rises by at most about 15 % (Fig. 5), and ln T fits as well as T−1/4.
- The extracted T0 is a curvature parameter of a weak upturn. It is not a hopping energy.

The sound part: the linearizations are plotted transparently, and the T0–R□ correlation (C-09) is a real, reproducible feature of the data.

**Claims affected.** C-03, C-04, C-06, C-09, C-10, C-11, C-13, E-02, E-04, E-07, F-03.

**What would close it.**
- Compute R_hop/ξ from the fitted T0.
- Plot w(T) on a log–log scale for each film down to the lowest temperature.
- Fit ln T and power-law corrections over the same window.
- Measure magnetoresistance at 2–20 K.
- State one fit window per film and give the T0 uncertainties.

## Topic 2: Hc2(T) extraction and model comparison (Fig. 4)

**What the paper does.** R(T) is measured in fields of 0.25–5 T down to 1.8 K for one film, whose R□ and growth conditions are not stated. Hc2(T) is taken "from the midpoint", and three forms are fitted: a parabola, orbital WHH, and a free exponent. The models are ranked by R² alone, without uncertainties. The paper states plainly that the extrapolation is model-dependent (6.4, 10.9, 13.0 T). It quotes the empirical value in the abstract.

**What standard practice requires.**
- State the criterion and check that the results are robust to it [C-003].
- When the orbital curve overshoots, fit the full WHH with the Maki parameter α and spin-orbit scattering λso, and compare with the Pauli limit 1.84 T/K × Tc [C-003; C-004].
- Give uncertainties on Hc2(0) and ξ.

**Assessment.** Gap.
- The Fig. 4b points sit 0.15–0.35 K above the Fig. 4a midpoints (D-02).
- The "BCS" curve plotted is (1 − t²)/(1 + t²), not Eq. 1 (D-03).
- The Pauli limit (≈ 5.7 T) is not mentioned, although the orbital value (10.9 T) is twice it and the data already reach 5 T (D-04, D-06).

Sound practice: the extrapolation's model dependence is disclosed, and the GL arithmetic for ξ is correct (D-08).

**Claims affected.** D-02, D-03, D-04, D-06, D-07, D-08, E-03, E-04.

**What would close it.**
- Hc2 at 10 / 50 / 90 % criteria.
- A full WHH fit with α and λso.
- The 9.8 T data.
- Measurements below 1.8 K.
- The same analysis for two or three more films across the R□ range.

## Topic 3: Sample description and bookkeeping across figures

**What the paper does.** Growth parameters are given in Sec. II and Table I as ranges. Films are then organized by R□ (Figs. 2, 3, 7), by N2 flow (Fig. 1), by power density (Figs. 7, 8) or by growth temperature (Fig. 6). No per-film table exists.

**What standard practice requires.** A table listing each film with its power, N2 flow, temperature, thickness, R□ (with its temperature) and Tc, so that each figure's points can be traced (P-15, P-19, P-21).

**Assessment.** Gap.
- The power-density range differs between the text and Table I (A-02).
- The temperature range in Table I excludes the room-temperature and 250 °C films that the paper discusses (A-03).
- Fig. 8's legend gives 4.39 W/cm², a value that appears nowhere else.
- Fig. 8 has 11 films at 3.29 W/cm² where Fig. 7 has 5, and triangles with T0 ≈ 0.1 K where Fig. 7 has none above about 0.012 K (E-01, C-12).
- The R□ temperature is not stated, and the Fig. 4 and Fig. 5 films are not identified.
- Fig. 6 panels are unlabelled (C-07).

Each defect is small. Together they mean that no figure can be cross-checked against another.

**Claims affected.** A-02, A-03, B-02, C-01, C-07, C-12, D-08, E-01, E-03, F-01, F-02.

**What would close it.** A per-film table, with figure symbols keyed to it.

## Topic 4: Disorder metric and composition

**What the paper does.** R□ is declared the measure of disorder (A-06). Composition, oxygen content, residual-resistivity ratio, carrier density and XRD peak widths are not measured or not reported.

**What standard practice requires.** Before transport changes in nitride films are attributed to "disorder", composition (N/Zr) and phase must be measured, because nitrogen excess, vacancies and second phases change the scattering by themselves [C-010; C-011] (P-27).

**Assessment.** Gap.
- Resistivities of about 1–26 mΩ cm are 90–2200 times that of epitaxial ZrN [C-013], so something large changes in these films.
- The paper cannot say what.
- Using R□ as both the disorder axis and the source of T0 makes the T0–disorder correlation circular (E-07).

**Claims affected.** A-06, B-04, B-07, B-10, C-08, E-06, E-07, F-02, F-04.

**What would close it.** XPS, RBS or EDS composition, and oxygen content, for films spanning the R□ range; XRD peak widths in numbers.

## Topic 5: XRD and SEM characterization

**What the paper does.** θ–2θ XRD is reported for four films (Fig. 2), with no peak positions, widths or instrument details, and no substrate reference. SEM cross sections are shown for three films (Fig. 3a–c). Column widths for nine films are plotted against R□ (Fig. 3d), with no method, number of columns or uncertainty given.

**What standard practice requires.** Peak positions and widths in numbers, with a substrate peak as an internal standard; the method for measuring column width, with a count and spread (P-3, P-5, P-22).

**Assessment.** Partly sound, partly a gap.
- Sound: the texture and the column-width trend are clearly visible, and the column-width correlation is strong (r = −0.94).
- Gap: "no measurable change" (B-01) is not quantified. The (111) shift is about 0.1° in one film only (B-03). The sharp feature at 56.2–56.4° is closer to Si(311) than to ZrN(220) (B-group; the Si value is my unverified recollection).

**Claims affected.** B-01, B-03, B-04, B-05, B-06, B-08, B-09, D-10.

**What would close it.** A table of peak positions, FWHM and Scherrer sizes; a substrate scan; column-width statistics.

## Topic 6: Uncertainty, model selection and statistics

**What the paper does.** No quantity in the paper carries an uncertainty. Models are chosen by R² alone (Fig. 4: 0.968, 0.983, 0.999), or by visual linearity (Fig. 5). "No systematic dependence" (Fig. 8) is judged by eye. Sample numbers per power group are given only in Fig. 7.

**What standard practice requires.** Parameter uncertainties, a model-selection criterion that accounts for the number of parameters, and a quantitative test of dependence within groups (P-3, P-20).

**Assessment.** Gap. Without uncertainties, the R² differences between the Hc2 models, and the absence of a Tc–T0 trend, cannot be judged as significant. The paper does note that Eq. 3 has an extra free parameter, which is to its credit.

**Claims affected.** C-09, D-04, D-05, D-06, D-08, E-01.

**What would close it.** Fit uncertainties, an information criterion or cross-validation for the model choice, and a rank-correlation test within each power group.

## Topic 7: Data, code and processing disclosure

**What the paper does.** No data or code availability statement. Fig. 6 "ZrN15 data was smoothed", with no method given. Fig. 1 and Fig. 4a are normalized, and absolute R is not shown for the Fig. 1 series.

**What standard practice requires.** Data behind the figures, the fitting code or a full description, and the smoothing method (P-1, P-2, P-8, P-9).

**Assessment.** Gap. Every quantitative check in this review needed digitizing figures, with its own uncertainty.

**Claims affected.** All quantitative claims, notably C-04, D-02, E-01.

**What would close it.** Deposit the R(T), R(T, H) and XRD data, and the fit scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 7 |
| P-2 | Code or analysis description | departs | Topic 7; Topics 1, 2 |
| P-3 | Uncertainties on quantities | departs | Topic 6; D-05, D-06, D-08, C-09 |
| P-4 | Propagation into derived values | departs | D-06, D-08; Topic 2 |
| P-5 | Instrument calibration | not enough detail to tell | A-01; Topic 5 |
| P-6 | Null comparison (no IBAS, composition) | departs | F-03; Topic 4 |
| P-7 | Ordinary alternatives tested | departs | C-04, D-04, E-02, E-04, E-06 |
| P-8 | Processing steps repeatable | departs | C-07 (smoothing), D-02 (criterion); Topic 7 |
| P-9 | Unprocessed data shown | departs | Figs. 1, 4a normalized; D-07; Topic 7 |
| P-10 | Robustness to processing choices | departs | C-06, D-02, D-06 |
| P-11 | Tier-3 evidence strength | not applicable | No tier-3 claims |
| P-12 | Independent measurement kinds | departs | A-06, E-04, E-06; Topic 4 |
| P-13 | Conclusions no stronger than results | departs | D-04, F-01, F-03 |
| P-14 | Values beyond established limits | departs | C-04 (Mott criterion), D-04, D-06 (Pauli limit), E-07 |
| P-15 | Same values everywhere | departs | A-02, A-03, C-06, C-10, E-01; Topic 3 |
| P-16 | Derived numbers recomputable | complies | D-08, E-03, C-04 (T0 from slope) |
| P-17 | Figures show what text says | departs | C-07, D-02, D-03, C-12 |
| P-18 | Separate panels show different data | complies | C-02 (4 vs 6 sccm distinct); E-01 (Figs. 7, 8 differ, but as sets, not as duplicates) |
| P-19 | Number of samples stated | departs | D-08, F-01; Topic 3 |
| P-20 | Effect sizes with uncertainty | departs | D-04, E-01; Topic 6 |
| P-21 | Analysis choices disclosed | departs | C-06, E-01; Topic 3 |
| P-22 | Scatter vs measurement; calculated curves marked | not enough detail to tell | C-09, B-06; Topic 5 |
| P-23 | Mott criterion checked | departs | C-04, C-11, E-07; Topic 1 |
| P-24 | Other low-T forms compared | departs | C-03, C-04; Topic 1 |
| P-25 | Pauli limit and extended WHH | departs | D-04, D-06; Topic 2 |
| P-26 | Hc2 criterion stated and robust | departs | D-02; Topic 2 |
| P-27 | Composition measured | departs | E-06, F-04; Topic 4 |

## Effect on verdicts

No verdict changed.
