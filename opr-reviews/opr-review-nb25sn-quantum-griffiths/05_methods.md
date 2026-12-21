# Phase 5: Methods deep-dive

## Topic 1: Film growth, thickness and composition

**What the paper does.** DC magnetron sputtering from a single Sn-rich target onto Si(100) at a stated substrate temperature ("8000C", presumably 800 °C), power, pressures and Ar flow; thickness by stylus profilometer; composition by SEM-EDX; "Same composition was obtained in films across different thicknesses" (Methods pp. 13–14; Intro p. 3).

**What standard practice requires.** Growth parameters sufficient to repeat (given here, apart from deposition time/rate and substrate preparation); a thickness calibration whose uncertainty is small compared with the 1 nm steps that separate the films; composition measured on the thin film by a method suited to a thin layer on a substrate (T-THIN-FILM-GROWTH items 1, 2, 4; T-ANALYTICAL-EM items 1, 3).

**Assessment.** Gap. Growth conditions are reasonably complete and consistent with the authors' earlier series [32] [C-003]. But the thickness series rests on 1 nm differences measured by stylus profilometry with no uncertainty stated, and no composition numbers are given for any 9–15 nm film. The same nominal thickness shows different normal-state Rsq in different figures (13 nm: ≈ 9 kΩ in Fig. 1(a), ≈ 10.5 kΩ in Fig. 2(a), ≈ 14.5 kΩ in Fig. 2(c); 12 nm: ≈ 17 vs ≈ 20 kΩ), which is a larger spread than the difference between adjacent thicknesses in Fig. 1(a). Sample identity therefore cannot be inferred from the thickness label alone.

**Claims affected.** A-01, B-03, C-01, E-09, G-03.

**What would close it.** Thickness with uncertainty for each film (for example by X-ray reflectivity), EDX or RBS composition with uncertainty for each film, and a table identifying which physical sample and cooldown each figure panel comes from.

## Topic 2: Structural and morphological characterization

**What the paper does.** XRD with Scherrer grain size after instrumental-broadening correction, SEM, EDX (Methods p. 14); one SEM image of a 9 nm film (Fig. 1(b) inset); a grain-size trend in Fig. S1 (not supplied); grain sizes "∼ 30 − 50 nm" in the Summary.

**What standard practice requires.** Show the patterns and images behind quoted sizes, state the method of each size and the number of grains measured (T-XRD item 5, 8; T-ELECTRON-MICROSCOPY items 5, 6).

**Assessment.** Gap. No XRD pattern, Scherrer value or SEM statistics are shown for the 11–13 nm films. The quoted 30–50 nm cannot be a Scherrer coherent-domain size for 11–13 nm films, and is larger than the 36–9 nm Scherrer range given for this series in [32] [C-003]. The granular morphology itself is plausible and is shown for 9 nm.

**Claims affected.** A-02, A-04, B-05, G-03.

**What would close it.** XRD patterns and SEM size histograms for the 11, 12 and 13 nm films, with each size's method stated.

## Topic 3: Transport measurement: configuration, excitation and field

**What the paper does.** Four-probe dc measurement with a Keithley 2400; Hall bars made with a shadow mask; cryogen-free cryostat to 300 mK and 9 T (Methods p. 14). Fields are "parallel" or "perpendicular" to the transport current (p. 6).

**What standard practice requires.** Contact and geometry for Rsq; excitation current with a check that results do not depend on it, particularly below 1 K; dc offsets removed by current reversal; field orientation relative to the film plane; for mT-scale data, the remanent field of the superconducting magnet measured or compensated, with the sweep direction stated (T-TRANSPORT items 1, 2, 6; T-SAMPLE-ENVIRONMENT items 1–3).

**Assessment.** Gap. The excitation current, current reversal, the geometry factor for Rsq and the field orientation relative to the film plane are not stated. A dc sourcemeter at 0.3 K with an unstated current leaves electron heating open, which matters because the low-temperature downturn of the boundary in the 13 nm film rests on the two lowest temperatures (E-01). For the 11 nm film every relevant field (1.4–13.7 mT) is of the order of a superconducting magnet's remanent field; no reset, calibration or sweep direction is reported (D-08). The orientation ambiguity matters for interpreting B∥ vs B⊥ as in-plane vs out-of-plane and for comparing films measured in different orientations (E-09).

**Claims affected.** C-01, C-05, C-06, C-07, D-05, D-06, D-08, E-01, E-03, E-09.

**What would close it.** State the current and show isotherms at two currents at 0.4 K; state the orientation relative to the plane; measure the field at the sample with a Hall probe after a magnet reset and show both sweep directions for the 11 nm film.

## Topic 4: Low-temperature thermometry

**What the paper does.** Measurements "capable of reaching temperatures of 300 mK" (Methods p. 14); lowest isotherms at 0.4 K (13, 12 nm) and 0.5 K (11 nm).

**What standard practice requires.** Thermometer type, calibration and location; evidence that the sample is at the thermometer temperature in field; thermometer magnetoresistance considered (T-CRYOGENICS-THERMOMETRY items 1, 2, 3, 6).

**Assessment.** Gap (not enough detail to tell). Nothing is said about thermometry. Since the anomalous boundary and the largest zν values come from the lowest one or two temperatures in each film, thermal equilibrium at those temperatures carries much of the headline.

**Claims affected.** D-05, D-09, E-01.

**What would close it.** Thermometer type and position, and one repeat of the lowest isotherms after a longer settling time or at reduced current.

## Topic 5: Crossing-point and scaling analysis

**What the paper does.** Crossing points of adjacent Rsq(B) isotherms define a "phase boundary"; isotherms are grouped and rescaled to the lowest temperature of each group (Eqs. 1–2); zν comes from the slope of ln(T/T0) vs ln t; zν(B) is fitted with zν = C(B − Bc)^−νψ, νψ fixed at 0.6 (pp. 7–11).

**What standard practice requires.** The procedure is the field's standard one ([28] [C-001], review [27] [C-006]). Careful use shows the collapses, gives uncertainties on zν (e.g. "zν = 3.42 ± 0.25" in [28]), tests the activated form against alternatives or performs a direct activated-scaling collapse, and checks that the fitted Bc* is consistent with the measured boundary (CL-PHASE-TRANSITIONS items 5, 6; T-MODEL-FITTING items 2, 4, 6, 7).

**Assessment.** Gap. The method is sound in outline, and is applied consistently to three films. But: the collapses (Figs. S2, S3) are not supplied; no uncertainties are given; the grouping of isotherms is not specified; νψ is fixed so the infinite-randomness form is assumed, not tested; each divergence rests on one to three points; for 12 and 11 nm the lowest-temperature crossing lies below the fitted Bc* (Figs. 4(c), 4(g) vs 4(d), 4(h)); and for 13 nm the text and figure disagree on which field is Bc* (2.46 T vs 1.70 T). High-temperature crossing points in each film also lie inside the ordinary thermal transition, where they follow the mean-field Hc2(T) line, as noted for Ga in [27] [C-006]; the paper does not separate this branch from the low-temperature regime.

**Claims affected.** C-04, D-01, D-02, D-03, D-05, D-06, D-07, D-08, D-09, G-01.

**What would close it.** Supply Figs. S2–S3 and the ln T–ln t fits with errors; fit νψ free; do a direct activated-scaling collapse for at least one film; resolve the Bc*/Bc** labelling; compare the crossing line with a resistive Hc2(T).

## Topic 6: Controls and independent evidence for the mechanism

**What the paper does.** Uses the 13 nm film in B∥ (no crossings) as an implicit contrast; states that films > 13 nm show no transition; quotes Js for a 23 nm film from [32]; states SOI is "expected to be moderate" (pp. 6, 11–12).

**What standard practice requires.** A shown control in which the anomaly is absent under otherwise equal conditions; an independent measurement of each quantity the mechanism invokes (Js, SOI, disorder) on the same films (C-CONTROLS items 1, 3; C-EVIDENCE item 2).

**Assessment.** Gap. The B∥ data on the 13 nm film appear to come from a different sample or cooldown from the B⊥ data (normal-state Rsq ≈ 10.5 vs ≈ 14.5 kΩ), the > 13 nm control is not shown, and none of Js, SOI or disorder is measured on the 11–13 nm films. Hall measurements are mentioned but no results are given. The mechanism therefore rests on analogy with [28] and on [32]'s thicker films.

**Claims affected.** C-01, C-08, F-01, F-03, F-04, F-05, G-03.

**What would close it.** Js and weak-antilocalization (SOI) measurements, plus Hall/kFl, on the 11–13 nm films; field data on 14–15 nm films.

## Topic 7: Replication, uncertainty and availability

**What the paper does.** One film per thickness; no error bars anywhere; data "available from the corresponding author on reasonable request"; supplementary information cited (Figs. S1–S3) but not supplied with the preprint (p. 14; arXiv record).

**What standard practice requires.** Number of samples measured and how many show the effect; uncertainties on every quoted quantity; data in a repository (C-STATISTICS item 1; C-UNCERTAINTY item 1; C-AVAILABILITY items 1, 2; T-REPRODUCIBILITY items 1, 2).

**Assessment.** Gap. Every headline number (Bc* values, the 1.8 mT critical field, zν) is from a single film and has no uncertainty. "On reasonable request" does not allow reanalysis, and the missing supplement contains the scaling evidence.

**Claims affected.** A-02, D-01, D-09, E-09, G-01.

**What would close it.** State the number of films measured per thickness, add uncertainties, deposit the isotherms and the supplement.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 7 |
| P-2 | Scaling analysis repeatable | not enough detail to tell | D-01; Topic 5 |
| P-3 | Same value throughout | departs | D-03, Q-2, Q-3; Topics 1, 5 |
| P-4 | Figures show what text says | departs | B-06, D-03, Q-16 (Fig. 4(h) caption) |
| P-5 | Same-sample panels identical | departs | C-01, B-03; Topic 1 |
| P-6 | Control where effect absent | departs | C-01, C-08; Topic 6 |
| P-7 | Alternatives tested by measurement | departs | C-04, E-01, F-04, D-09; Topics 3–6 |
| P-8 | Conclusions no stronger than results | departs | F-05, G-01, G-02 |
| P-9 | Independent lines of evidence | departs | F-01, F-03, F-04; Topic 6 |
| P-10 | Robust to processing choices | not enough detail to tell | D-01, D-02; Topic 5 |
| P-11 | Unprocessed scaling data shown | departs | D-01; Topic 7 |
| P-12 | Samples per thickness | departs | E-09, G-01; Topic 7 |
| P-13 | Uncertainties on Bc*, zν | departs | D-02 to D-09, E-01; Topics 5, 7 |
| P-14 | Field calibration and orientation | departs | C-01, C-05, C-07, E-09; Topic 3 |
| P-15 | Quantum criticality followed to low T | departs | D-05, D-07, D-09; Topic 5 |
| P-16 | Intrinsic vs inhomogeneous broadening | departs | C-04 |
| P-17 | Zero resistance on superconducting side | departs | C-02, C-05, C-06 |
| P-18 | Critical-field criterion stated | complies | crossing field defined (pp. 7, 10); B-02 lacks a Tc criterion |
| P-19 | Contacts, geometry, Rsq conversion | not enough detail to tell | Topic 3 |
| P-20 | Excitation current and heating | not enough detail to tell | E-01, D-05; Topic 3 |
| P-21 | Hall data and offsets | not enough detail to tell | Topic 6 (no Hall data shown) |
| P-22 | Growth repeatable, thickness calibrated | departs | Topic 1 |
| P-23 | Composition measured on film | departs | A-01; Topic 1 |
| P-24 | SEM grain statistics | departs | A-02, A-04; Topic 2 |
| P-25 | Scherrer analysis shown | departs | A-04; Topic 2 |
| P-26 | Thermometry below 1 K | not enough detail to tell | E-01; Topic 4 |
| P-27 | Fixed parameters varied, residuals | departs | D-07; Topic 5 |
| P-28 | Remanent field measured | not enough detail to tell | C-06, D-08; Topic 3 |
| P-29 | Sweep direction and hysteresis | not enough detail to tell | C-06, D-08; Topic 3 |
| P-30 | Variation related to sample properties | departs | E-09, G-03 |
| P-31 | Ageing and storage | not enough detail to tell | Topic 1 (Rsq differences between figures) |
| P-32 | High-T crossings vs mean-field Hc2 | departs | C-04; Topic 5 |
| P-33 | 2D scaling justified | departs | A-03, D-07, G-02 |
| P-34 | Downturn on enough points, artefacts checked | departs (13 nm); complies in point count (12, 11 nm) | E-01, E-02, E-03 |
| P-35 | Independent SOI and fluctuation measures | departs | F-01, F-04, F-05; Topic 6 |

## Effect on verdicts

No verdict changed. The Phase 3 verdicts were written with these topics already in view.
