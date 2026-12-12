# Phase 5: Methods deep-dive

## Topic 1: Illumination and sample temperature

**What the paper does.** Visible lasers illuminate the film in a PPMS DynaCool through an optical setup; spot radius 5.9 mm; power density calibrated in Fig. S2 (not available) (p. 3). Powers up to 833 mW cm-2 at 532 nm (Figs. 2e, 3b). The only thermal control is a set of R–T sweeps at different ramp rates at 172.9 mW cm-2 (Fig. S5, not available; p. 6). Heating is argued against verbally (p. 10) and then said not to be quantitatively excluded (p. 11).

**What standard practice requires.** The thermal path from sample to thermometer described and the temperature difference bounded from dissipated power and thermal resistance, or a thermometer on the sample (T-CRYOGENICS-THERMOMETRY 2); for illuminated transport, the absorbed power and a heater-equivalent or sample-thermometer control (P-28 to P-30, ad hoc; bolometer practice, Richards 1994 [C-008], record only).

**Assessment.** Gap. Incident power at the dip is ≈171 mW on ≈1.09 cm²; the film's thermal anchoring, the absorbed fraction and the thermometer position are not given. A ramp-rate test cannot detect a steady offset. In the 15 nm film, the Rn and Tc changes at every power from 138.9 mW cm-2 up are related by the film's normal-state slope, which is what a temperature offset produces (E-03). Because every headline claim rests on illuminated Tc values read against the system thermometer, this gap affects all of them at once.

**Claims affected.** C-01, C-02, C-04, D-02, D-04, E-03, F-01, F-06, F-07, G-01.

**What would close it.** A calibrated thermometer on the substrate face (or a bolometric calibration: dark R–T at heater powers matched to the absorbed laser power), plus chopped or pulsed illumination to separate fast nonthermal response from slow heating.

## Topic 2: Sample identity, replication and history

**What the paper does.** One film per thickness is shown under light (Figs. 2–4). Each power or wavelength appears as a single sweep. The order of steps, waiting times, and whether the dark state was restored are not stated.

**What standard practice requires.** Numbers of films made and measured, replicates from independent growths, and history (T-REPRODUCIBILITY-ACROSS-SAMPLES 1, 2, 5); for light-sensitive YBCO, dark re-measurement after illumination because photo-induced changes can persist (P-31; Nieva et al. 1992 [C-009], record only).

**Assessment.** Gap. Rn of "the 300 nm film" is ≈0.61 Ω in Fig. 2(b,c) and ≈1.42 Ω in Fig. 2(e,f); the 15 nm film is ≈150–180 Ω near 90–100 K in Fig. 1(f,g) and ≈37.5 Ω in Fig. 3. Dark Tc onset of the 300 nm data sets spans ≈86.1–87.05 K. Either several films (or contact configurations) are involved without being identified, or one film changed between runs; in both cases the spread is comparable to the Dome I effect.

**Claims affected.** B-03, C-02, D-02, D-04, E-01, F-01, G-01.

**What would close it.** A table of films (growth run, thickness, geometry, Rn, dark Tc), with each figure's film identified; repeated sweeps in both directions; dark R–T before and after each illuminated series.

## Topic 3: Tc extraction, uncertainty and processing

**What the paper does.** Three criteria (onset by intersection, 0.5 Rn with Rn at 90 K, zero by intersection) are defined (p. 4, p. 6). Derivatives dR/dT are shown (Fig. 4). No uncertainties anywhere; Fig. 5 is a smooth drawn curve without data.

**What standard practice requires.** Criteria stated (done), uncertainties on extracted temperatures, the smoothing used for derivatives, and calculated curves marked as such (C-UNCERTAINTY 1; C-PROCESSING 1; C-STATISTICS 4).

**Assessment.** Sound on definitions; gap on uncertainty and on Fig. 5, which presents a schematic as a "phase diagram". The text's onset minimum (71.2 K) is the plotted zero-resistance value (D-03). Using Rn at a fixed nominal 90 K couples the 0.5 Rn criterion to any temperature offset.

**Claims affected.** C-02, D-02, D-03, F-01.

**What would close it.** Tabulated Tc values with uncertainties from repeated sweeps; Fig. 5 replaced by data points with error bars.

## Topic 4: Film growth and structural characterisation

**What the paper does.** PLD conditions (substrate temperature, O2 pressure) are given; fluence, rate, cooling and oxygen anneal are not. Thickness from TEM; XRD symmetric scan showing c-axis growth with a-axis grains and Y2O3; c parameters from Fig. S4; c-axis fraction from Supplementary Note 1.

**What standard practice requires.** Complete growth and anneal conditions, oxygen content measured, in-plane and out-of-plane lattice parameters, detection limits for secondary phases (T-THIN-FILM-GROWTH 1, 4, 5; T-XRD 1, 2, 8).

**Assessment.** Sound for thickness and orientation; gap for oxygen content and strain, which matter because the mechanism invokes oxygen stoichiometry (F-04) and the dark Tc is below optimum (B-01). One XRD label is wrong ("(100)" at ≈7.5°).

**Claims affected.** A-01, A-04, A-05, A-06, B-01, F-04.

**What would close it.** Post-growth oxygenation protocol, oxygen content, reciprocal-space maps, and Supplementary Note 1 / Fig. S4.

## Topic 5: Magnetic-field measurements

**What the paper does.** R–T at 0 and 9 T under 172.9 mW cm-2 for both films (Fig. 4). Orientation not stated; no dark in-field curve; one power.

**What standard practice requires.** Field orientation and several fields; dark reference at each field (CL-SUPERCONDUCTIVITY 5; CL-PHASE-TRANSITIONS 7 for broadening from inhomogeneity).

**Assessment.** Gap. The two-feature dR/dT at 9 T cannot be attributed to illumination without the dark curve, and the film's a-axis grains are an untested alternative.

**Claims affected.** E-04, E-05, E-07, F-05.

**What would close it.** Dark and illuminated R–T at several fields, both orientations, at powers across the dip.

## Topic 6: Consistency between figures and text

**What the paper does.** Values are quoted in text and plotted in Figs. 1–5.

**What standard practice requires.** One value per quantity; figures that show what the text says (C-CONSISTENCY 1, 3).

**Assessment.** Gap, in several places: onset minimum 71.2 K (text) vs ≈74 K (Fig. 2g) (D-03); an R–T curve with Tc ≈48–50 K in Fig. 2(e) not represented in Fig. 2(g), and the 833 mW cm-2 point absent from Fig. 2(g) and Fig. 5 (D-04); Fig. 5 caption (300 nm only) vs text (both films) (F-01); "relative to the dark condition" for a comparison of two illuminated curves (E-05); 9 T data cited to Fig. S6, which the list describes as I–V classification; Fig. S7 never cited. The colour scale of Fig. 2(e) does not let the reader assign curves to powers. No duplicated panels were seen.

**Claims affected.** D-03, D-04, E-05, F-01.

**What would close it.** Corrected text and captions, every curve of Fig. 2(e) labelled with its power, and the 833 mW cm-2 point added to Fig. 2(g) or its omission explained.

## Topic 7: Availability of data and supplementary material

**What the paper does.** Data "available from the corresponding authors upon reasonable request" (p. 12). Supplementary material (Note 1, Figs. S1–S7) is listed but was not in the arXiv PDF, has no ancillary files on arXiv, and the publisher page was not reachable.

**What standard practice requires.** Data for the main results in a repository; supplementary items available with the paper (C-AVAILABILITY 1, 2).

**Assessment.** Gap. Figs. S1, S2 and S5 are the sample-holder, power calibration and thermal control, which bear directly on Topic 1.

**Claims affected.** A-04, A-05, C-01, D-05.

**What would close it.** Deposit the R–T curves, power calibration and Supplementary Material with the preprint.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 7 |
| P-2 | Analysis repeatable | not enough detail to tell | Topic 3 |
| P-3 | Uncertainties and power calibration | departs | Topic 3; C-02, D-02 |
| P-4 | Null/heater-equivalent control | departs | Topic 1; F-06 |
| P-5 | Alternatives tested by measurement | departs | Topic 1; F-04 to F-07 |
| P-6 | Order of steps disclosed | departs | Topic 2; D-04 |
| P-7 | Independent lines of evidence | departs | F-01, F-07 (resistance only) |
| P-8 | Conclusions matched to results | departs | G-01, G-02, F-06 |
| P-9 | Tc criteria and consistent values | departs | Topic 3, Topic 6; D-03 |
| P-10 | Field response, orientation, dark reference | departs | Topic 5; E-07 |
| P-11 | Contacts and bias current | not enough detail to tell | D-05 (Fig. S1 missing) |
| P-12 | Geometry and resistivity | departs | Topic 2 |
| P-13 | Sample at thermometer temperature | departs | Topic 1; C-01 |
| P-14 | Settling and sweep checks | not enough detail to tell | C-01 (Fig. S5 missing) |
| P-15 | Thermometry in field | not enough detail to tell | Topic 5 |
| P-16 | Films made/measured, repeats | departs | Topic 2 |
| P-17 | Characterised films = measured films | not enough detail to tell | Topic 2; B-03 |
| P-18 | Oxygenation, storage, history | departs | Topic 2, Topic 4; F-04 |
| P-19 | Growth conditions complete | departs | Topic 4 |
| P-20 | Thickness measured on films | complies | A-02 |
| P-21 | Oxygen content measured | departs | B-01, Topic 4 |
| P-22 | Strain from in- and out-of-plane | departs | A-06 |
| P-23 | Substrate contribution excluded | departs | E-03 |
| P-24 | XRD peaks assigned, phases, epitaxy | departs | A-03 (label error; no phi scan) |
| P-25 | Orientation-fraction accuracy | not enough detail to tell | A-04 |
| P-26 | Broadening intrinsic vs inhomogeneous | departs | E-07 |
| P-27 | "Phase diagram"/"dome" justified | departs | F-01 |
| P-28 | Absorbed power stated | departs | C-02, E-03 |
| P-29 | Temperature rise estimated | departs | Topic 1; F-06 |
| P-30 | Rigid R(T) shift tested | departs | E-03 (review's own analysis) |
| P-31 | Reversibility under illumination | departs | D-02, F-04 |

## Effect on verdicts

No verdict changed.
