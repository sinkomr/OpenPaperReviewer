# Phase 5: Methods deep-dive

Eight topics. Each separates what the paper does well from what is missing. Locations are in the arXiv v1 PDF. Standard-practice statements that rest on recall and not on a source I read are marked as such.

## Topic 1: Film growth and the definition of a sample

**What the paper does.** 200 nm ZrN films are grown on Si by reactive sputtering with an ion-beam assist; nitrogen flow, power density and substrate temperature are varied (Sec. II and Table I, p. 2). The nitrogen flow series in Fig. 1 and the 25 room-temperature films of Fig. 7 give a wide range of sheet resistance, from superconducting to insulating-like R(T). That range is a real strength: Figs. 1, 6 and 7 show it directly (C-01, C-02).

**What standard practice requires.** A growth table that lets each film in each figure be identified with its flow, power, substrate temperature and thickness, and, for a claim that the ion assist matters, a film grown without it at otherwise identical conditions. The authors' own TiN work reports the beam as raising Tc by about 10% [C-004], so an IBAS-specific claim needs a matched non-assisted series.

**Assessment.** Gap. Table I gives ranges that disagree with the text and the figures (power density 2.41 vs 3.18 W/cm2 and 4.39 vs 4.82 W/cm2; "300 C to 500 C" against room-temperature and 250 C films) and does not tie any figure's films to growth settings (A-07, A-08, C-09). There is no non-IBAS ZrN film (A-06, G-01).

**Claims affected.** A-06, A-07, A-08, A-09, C-09, G-01.

**What would close it.** A per-film table (flow, power, substrate temperature, thickness, R at 300 K and 10 K, Tc) that lists the films used in each figure; a matched series grown with the ion source off.

## Topic 2: Transport measurement and the handling of R(T) data

**What the paper does.** Four-probe sheet resistance is measured from room temperature to about 1.6 K, and for some films to about 100 mK (Figs. 1, 4a, 6). Fig. 1 normalises to R at 90 K. Fig. 6 shows R(T) of three films in three panels and fits a "3D Mott VRH" line in each; the panels have no sample labels, and the caption says the ZrN15 data "was smoothed to improve fitting accuracy".

**What standard practice requires.** The raw traces next to any smoothed or normalised version, with the normalising value, the sample identity on each panel, the thermometry calibration at low T and the excitation current used (recalled; no source opened).

**Assessment.** Gap with one sound part. The curves in Fig. 1 vary smoothly with flow, which is what a flow-tuned series should give. Against that, two of the six traces (4 and 6 sccm) coincide within about 1 to 2% from 1.6 to 5 K although the 4 sccm film then superconducts near 0.1 K and the 6 sccm film is insulating (C-09). The 3.0 sccm trace shows no onset, against its caption (C-08). Fig. 6 has no sample labels and no raw data (C-05).

**Claims affected.** C-03, C-04, C-05, C-08, C-09.

**What would close it.** Raw R(T) files for the Fig. 1 and Fig. 6 films with their growth records, unnormalised resistances, and a statement of how any smoothing was done.

## Topic 3: Variable-range-hopping analysis

**What the paper does.** ln R is fitted against T^(-1/4) in a window of 15 to 50 K in the text and the Fig. 5 caption, and 5 to 50 K in the Fig. 7 caption and Fig. 5 axes (pp. 4 to 5). The slope gives T0, which spans about 6e-5 to 0.65 K over 25 films (Fig. 7) and is quoted as 1e-5 to 1e-1 K in the text. T0 is compared with sheet resistance (Fig. 7) and with Tc (Fig. 8). Fig. 5 does compare three trial forms for one film and T^(-1/4) is the straightest (D-02, supported as a statement of curve shape).

**What standard practice requires.** The Mott regime needs the sample temperature well below T0, so that (T0/T)^(1/4) is much greater than 1 [the criterion R_M/a = (3/8)(T0/T)^(1/4) > 1 is stated in C-027, opened in full in Phase 7; C-017 gives the record of Mott's original paper only]. The exponent should be separated from alternatives by a method with discriminating power, such as the logarithmic derivative of R, and T0 should carry an uncertainty and a stated window (P-24 to P-26, recalled practice).

**Assessment.** Gap, and the one that matters most. The fitted T0 is about 1 to 6 orders of magnitude below the sample temperatures, ln R changes by only about 15% over the fit (Fig. 5), and the localization lengths implied by the fitted T0 under typical densities of states exceed the film thickness. On those numbers the fit parameters describe a weak, smooth rise of R on cooling and do not show hopping conduction. The sound part: T0 as a fit parameter does rise monotonically with R (D-03), and the paper does not hide the window inconsistency, which can be read from the captions.

**Claims affected.** C-04, C-05, D-01, D-04, D-05, D-06, D-07, D-08, E-01, E-02, E-04.

**What would close it.** d ln R / d ln T against T on log axes for each film, with T0, its uncertainty and the window per film, and a statement of where T is relative to T0; a magnetoresistance or a second probe of localization.

## Topic 4: Upper critical field and coherence length

**What the paper does.** Hc2 is read from R(T,H) of one film (Fig. 4a), at 2.0 to 3.05 K, a reduced temperature of 0.65 to 1 (Fig. 4b, p. 4). Three forms are fitted: a Gorter-Casimir parabola labelled "BCS", the orbital WHH form, and a free-exponent power law with n of 3.47. The extrapolated Hc2(0) values are about 6.4, 10.9 and 13 T; xi of about 7 nm follows from the power-law value through the Ginzburg-Landau relation, and is compared with 7 nm in [8].

**What standard practice requires.** Data reaching about 0.3 Tc or lower to anchor Hc2(0); a pair-breaking model that includes spin paramagnetism and spin-orbit scattering when Hc2(0) approaches the Pauli limit [C-012 for WHH with spin and spin-orbit terms, C-013 for the orbital form, C-018 for the limit concept; the 1.84 Tc coefficient is given in C-028]; an uncertainty on each fit and a criterion that accounts for parameter count.

**Assessment.** Gap. The measurement itself (F-01) is sound, and the xi formula is applied correctly (F-07, recomputed here as 7.17, 5.49 and 5.03 nm for the three Hc2(0)). The extrapolation is the problem: it covers a field range far from the data, none of the fits has an uncertainty, no information criterion is given, and the Pauli estimate of about 5.6 T is below all three extrapolated values, so spin terms matter and were not fitted (F-04, F-05). The statement of "repeat measurements to 9.8 T" has no data (F-06).

**Claims affected.** E-03, F-02 to F-08.

**What would close it.** Hc2 down to 0.1 to 1.8 K (the paper reports some films measured to 100 mK in a dilution refrigerator), with WHH fitted including spin and spin-orbit terms and uncertainties on every Hc2(0).

## Topic 5: Structure by XRD and SEM

**What the paper does.** Fig. 2 gives theta-2theta scans of four films; Fig. 3 gives cross-section and plan-view SEM and a plot of columnar width against R (Fig. 3d). The text concludes "little change" in crystallinity, a (111) shift to lower angle and growth of (200) as R falls, columns narrowing as R rises, and zone T, 2 and 3 assignments by reference to [23].

**What standard practice requires.** Peak position, width and lattice parameter with uncertainty and an instrument reference when a shift is claimed [C-019, metadata only]; a rocking curve or texture coefficient for a texture claim; a stated grain-width definition and count; zone-diagram labels derived from the diagram's axes [C-007, abstract: the axes are generalised temperature, kinetic energy flux and thickness].

**Assessment.** Partly sound. Fig. 2 traces are distinct (cross-correlation of the noise is about 0.1, so there is no duplication), (200)/(111) is 0 to 5% and indicates (111) texture (B-08), and Fig. 3a to d show columns narrowing as R rises (B-05). My pixel readings of the (111) position are 33.72, 33.71, 33.69 and 33.62 degrees with widths of about 0.37 to 0.47 degrees; the shift is about 0.1 degree and is reported without uncertainty. The abstract's "no measurable change" and the text's "shift" cannot both stand without numbers (B-01, B-03, B-04). No grain count or method is given, and the zone labels are not tied to the axes (B-07).

**Claims affected.** B-01 to B-08, C-07.

**What would close it.** A table of peak position, width, lattice parameter and uncertainty for every film; a rocking curve; grain-width statistics with a stated count.

## Topic 6: Statistics, uncertainty and selection of data

**What the paper does.** Figs. 7 and 8 plot T0 against R for 25 films and Tc against T0 for 17 films. A quadratic guide is drawn in Fig. 7. Sec. III reports R^2 of 0.968, 0.983 and 0.999 for the three Hc2 fits. No error bars, sample counts per point, or window per film appear.

**What standard practice requires.** An uncertainty for each fitted quantity, a stated sample count, a model comparison that accounts for parameter count, and disclosure of how films were chosen for each figure.

**Assessment.** Gap. In Fig. 8 the 17 films fall into three groups by power density (3 at 2.41, 11 at 3.29, 3 at 4.39 W/cm2), Tc runs from 2.1 to 3.8 K, and the rank correlation with T0 is about -0.07 (my estimate from the plot, E-01). That supports "no clear trend" within the sampled range. Absence of a trend in a set with a narrow Tc range cannot support a claim about the full disorder range, and films with Tc below 1.8 K are missing (E-02). The sample counts differ between Figs. 7 and 8 (25 and 17 films) and the T0 values read from the two figures differ.

**Claims affected.** D-03, D-04, D-07, E-01, E-02, F-04, F-05.

**What would close it.** Fit uncertainties on every point, one table of film identity, T0 and Tc for both figures, and Fig. 8 extended to the low-Tc films.

## Topic 7: Controls and cross-technique consistency

**What the paper does.** Disorder is taken to be sheet resistance (C-07); transport is read as localization (D-01); the same films' Tc, Hc2 and structure are then used to argue that localization and superconductivity are decoupled and live in different regions (E-02, E-04).

**What standard practice requires.** Composition (N/Zr) and carrier density measured on the films, since nitrogen flow changes both disorder and stoichiometry (checklist P-35, benchmark: [19] shows composition changing with nitrogen partial pressure [C-006]); a second independent probe of localization and of coherence length.

**Assessment.** Gap. Quantities from different techniques are compared in scale only where it suits (xi of about 7 nm against columns of about 25 nm gives the confinement picture, E-03). A measured xi shorter than the columns is the one cross-technique comparison and stands as a number. The two-region picture (E-04) rests on no measurement of either region, and conflicts with the paper's own account of the broad resistive transition (E-05).

**Claims affected.** C-07, E-02 to E-05, G-01, G-02.

**What would close it.** N/Zr from RBS or XPS, Hall density, and local probes or patterned bridges for the two-region claim.

## Topic 8: Availability of data, code and reporting

**What the paper does.** The paper has no data-availability statement and refers to no supplementary material. The fit procedures are described in a sentence or two (pp. 4 to 5).

**What standard practice requires.** A statement of where the data behind the main figures are held, and enough detail on the fits to repeat them.

**Assessment.** Gap. Tables of values (T0, R, Tc, Hc2, peak positions) are not given, so the numbers above could only be read from the figures, with a reading uncertainty of about 10 to 20% in the log-scale readings. That did not change any verdict, because the main findings (T0 against T, R against flow, the window) are larger than that uncertainty. Internal inconsistencies of reporting (Table I against text, 15 to 50 K against 5 to 50 K, almost three orders against 1.5 decades) are minor and each is easy to fix.

**Claims affected.** A-07, A-08, B-02, D-04, F-06.

**What would close it.** A data statement and a table of per-film values.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability stated | departs | Topic 8 |
| P-2 | Analysis repeatable from text | departs | Topics 3, 4, 8; D-01, F-05 |
| P-3 | Uncertainties on quantities | departs | Topics 3, 4, 6; F-05 |
| P-4 | Uncertainty carried to derived values | departs | Topic 4; F-07 |
| P-5 | Calibration described | not enough detail to tell | Topic 2 |
| P-6 | Control or reference film | departs | Topic 1; A-06, G-01 |
| P-7 | Sample selection disclosed | not enough detail to tell | Topic 6; C-09 |
| P-8 | Alternatives tested by measurement | departs | Topic 7; E-02, E-04 |
| P-9 | Processing steps described | departs | Topic 2; C-05 |
| P-10 | Raw data beside processed | departs | Topic 2; C-05 |
| P-11 | Robustness to fit window | departs | Topic 3; D-01 |
| P-12 | Evidence level for decoupling | departs | Topic 6; E-02 |
| P-13 | Independent second probe | departs | Topic 7; D-06, F-07 |
| P-14 | Abstract matches results | departs | B-01, B-02, D-04 |
| P-15 | Values beyond established limits | departs | Topics 3, 4; D-01, F-05 |
| P-16 | Same value across text and tables | departs | A-07, A-08, D-04 |
| P-17 | Quoted numbers recomputable | departs | B-02 (decades fail); F-07 (xi recomputes) |
| P-18 | Figures show what text says | departs | C-08, C-05, C-09 |
| P-19 | Separate panels show different data | departs | C-09 (Fig. 1 pair); Figs. 2, 3 distinct |
| P-20 | Sample numbers stated | departs | Topic 6; E-01 |
| P-21 | Effect sizes with uncertainty | departs | Topic 6; F-04 |
| P-22 | Choices disclosed | departs | Topic 3; D-01, F-05 |
| P-23 | Scatter as expected | not enough detail to tell | Topic 6; D-03 |
| P-24 | VRH regime valid in the window | departs | Topic 3; D-01 |
| P-25 | Exponent separated from alternatives | departs | Topic 3; D-02, D-08 |
| P-26 | Window and fit uncertainty per sample | departs | Topic 3; D-01 |
| P-27 | T0 trend survives slope plot | complies | D-03 (slope rises as roughly R^0.6; meaning in D-01) |
| P-28 | Hc2 data span enough of T/Tc | departs | Topic 4; F-05 |
| P-29 | Pair-breaking terms and Pauli limit | departs | Topic 4; F-04 |
| P-30 | Model comparison accounts for parameters | departs | Topic 4; F-03, F-04 |
| P-31 | Defined xi criterion, same film | not enough detail to tell | Topic 4; F-07, E-03 |
| P-32 | XRD positions with uncertainty | departs | Topic 5; B-01, B-03 |
| P-33 | Texture supported beyond theta-2theta | departs | Topic 5; B-08 |
| P-34 | Grain-width statistics | departs | Topic 5; B-05 |
| P-35 | Composition measured | departs | Topic 7; C-07 |
| P-36 | Zone labels follow the diagram | departs | Topic 5; B-07 |

## Effect on verdicts

No verdict changed. The methods topics repeat, in one place, findings already made in the Phase 3 files; none required a new verdict.

| Topic | Claims affected | Verdict before | Verdict after | Changed in Phase 3 file |
|---|---|---|---|---|
| none | none | none | none | none |
