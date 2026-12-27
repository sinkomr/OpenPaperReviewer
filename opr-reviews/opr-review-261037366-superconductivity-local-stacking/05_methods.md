# Phase 5: Methods deep-dive

## Topic 1: Film growth and composition

**What the paper does.** Co-sputtering of La and Ni–Ga (1:2) at 700 °C, 3 mTorr Ar, base 3 × 10⁻⁹ Torr; powers "adjusted to obtain the desired LaNiGa2 stoichiometry" (p. 3).

**What standard practice requires.** Growth parameters sufficient to repeat (powers, rates, time, substrate preparation, temperature measurement, cool-down) and a composition measured on the film (T-THIN-FILM-GROWTH 1, 4; T-COMPOSITION-ANALYSIS 1).

**Assessment.** Gap. Base pressure, temperature and Ar pressure are given; powers, rates, thickness calibration and the method by which stoichiometry was judged are not. No composition is reported. Composition matters here because Tc is half the bulk value and because an excess of Ga (volatile, low-melting) is the most obvious source of a non-LaNiGa2 conducting path.

**Claims affected.** B-01, C-03, F-07.

**What would close it.** EDS/WDS or RBS on the measured film; the full growth recipe.

## Topic 2: X-ray diffraction and reflectivity

**What the paper does.** θ–2θ (5–60°), φ scans of film (150) and MgO {220}, XRR with fit (Fig. 1b–d).

**What standard practice requires.** Peak assignment against a reference, texture beyond the symmetric scan, instrument and resolution, uncertainties (T-XRD 1, 2, 8).

**Assessment.** Sound for the claims made. All peaks are assigned; recomputed b (17.43–17.46 Å) agrees with bulk; the φ scan goes beyond a symmetric scan and gives the twinning; the XRR fringe period reproduces the fitted 53.5 nm. Gaps: no instrument, wavelength or resolution stated; MgO φ FWHM and film lattice parameters not given; no rocking curve; detection limit for secondary phases not stated.

**Claims affected.** B-04 (minor), B-07 (citation numbers).

**What would close it.** Instrument details; MgO FWHM; rocking curve; film a, b, c.

## Topic 3: Transport and the superconducting transition

**What the paper does.** One ρ(T) curve from 0 to 2 K (Fig. 1f); Tc ≈ 0.96 K, ΔTc ≈ 0.25 K.

**What standard practice requires.** Four-terminal geometry, stated resolution of zero, Tc criterion, field dependence, thermometry below 1 K (CL-SUPERCONDUCTIVITY 1, 4, 5, 6; T-TRANSPORT 1, 2, 6; T-CRYOGENICS 1, 2).

**Assessment.** Gap. The curve shows a clean, complete transition, which establishes a superconducting path. Nothing else about the measurement is reported: cryostat, thermometer, contacts, excitation, criterion, geometry used to obtain ρ, data above 2 K (RRR). There is no field dependence, so the transition cannot be compared with bulk LaNiGa2's Hc2 of a few tenths of a tesla ([5] [C-004]) and cannot be distinguished from a low-critical-field minority superconductor. This is the single most consequential gap for the "superconducting LaNiGa2" headline.

**Claims affected.** C-01, C-02 (reporting only), C-03, F-07.

**What would close it.** ρ(T, H) up to ~0.5 T with Hc2(T); measurement details; normal-state ρ(T) to 300 K.

## Topic 4: STEM imaging and structural identification

**What the paper does.** Cross-sectional atomic-resolution (S)TEM; orientation and space-group assignment by visual comparison with structural models (Figs. 2b, 3b, 3c).

**What standard practice requires.** Specimen preparation, imaging mode and conditions, dose, lamella thickness, processing applied, and comparison with simulated images of the proposed structure and the alternatives (T-ELECTRON-MICROSCOPY 1–3, 5; T-IMAGE-ANALYSIS 1–5, 7).

**Assessment.** Gap. The orientation-variant result (D-02) is robust because the two projections look very different and XRD agrees. The space-group result (E-01) is not: the Cmmm-like region is ≈ 2.6 nm thick in one image, sits in a different projection from the Cmcm region it is compared with, and is compared only against Cmmm [001] and Cmcm [100], not against Cmcm [001], which the paper's own Fig. 2(b) shows to be common. None of mode, detector angles, dose, thickness, filtering or preparation is stated, so overlap of variants through the lamella and beam-induced change cannot be assessed.

**Claims affected.** E-01 to E-05, E-07, F-07.

**What would close it.** Multislice HAADF simulations of all four candidate projections at measured thickness; intensity profiles; imaging and preparation details; a second zone axis or nanobeam diffraction on the Cmmm-like region.

## Topic 5: Sampling and replication

**What the paper does.** Shows one XRD set, one ρ(T), one AFM image, two STEM images; does not state how many films were grown or measured, or whether all data come from one film.

**What standard practice requires.** Number of samples, how representative the shown data are, independent preparations (C-STATISTICS 1, 3; T-REPRODUCIBILITY 1–3).

**Assessment.** Gap. "Representative" (Fig. 3b) is asserted without saying of what population. "Predominant" Cmcm (E-04) and a "platform" (F-07) both need this information.

**Claims affected.** E-04, F-07, C-03.

**What would close it.** Number of films and lamellae; Tc and structural data for at least a second film.

## Topic 6: Uncertainties and consistency

**What the paper does.** Gives Tc, ΔTc, FWHM, thickness and roughness without uncertainties.

**What standard practice requires.** An uncertainty and criterion for each reported quantity (C-UNCERTAINTY 1).

**Assessment.** Gap, minor. The values are internally consistent where they recur (Tc 0.96 K in text, caption, figure; σ 2.55 nm in text and figure) and recompute correctly (B-03, B-08, C-01, C-04). Small inconsistencies: "TEM" in text versus "STEM" in captions; "MgO{220}" versus "MgO (220)"; Cmcm lattice parameters that do not match [5].

**Claims affected.** B-04, B-07, C-04.

**What would close it.** Uncertainties and criteria; consistent labels.

## Topic 7: Availability of data and analysis

**What the paper does.** No data or code statement; no supplementary material.

**What standard practice requires.** Data for the main results available (C-AVAILABILITY 1, 2).

**Assessment.** Gap. Raw STEM images (unfiltered, full field) would allow the E-01 alternatives to be tested by others.

**Claims affected.** E-01 (indirectly).

**What would close it.** Deposit raw images and transport data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 7 |
| P-2 | Analysis repeatable | departs | E-02; Topic 4 |
| P-3 | Same value everywhere | complies | Topic 6 |
| P-4 | Derived numbers recompute | complies | B-03, B-08, C-04 |
| P-5 | Figures match text | complies | Topic 6 (label inconsistencies minor) |
| P-6 | Null comparison | departs | C-03; Topic 3 |
| P-7 | Alternatives tested | departs | C-03, E-01 |
| P-8 | Evidence matches claim size | departs | E-01, E-04 |
| P-9 | Independent lines of evidence | departs | D-02 complies; C-03, E-01 depart |
| P-10 | Conclusions match results | departs | F-07, E-05 |
| P-11 | Values beyond limits | not applicable | none found |
| P-12 | Processing described | not enough detail to tell | Topic 2, Topic 4 |
| P-13 | Unprocessed data shown | not enough detail to tell | Topic 4 |
| P-14 | Robust to processing | not enough detail to tell | E-01 |
| P-15 | Sample number stated | departs | Topic 5 |
| P-16 | Effect sizes with uncertainty | departs | Topic 6 |
| P-17 | Representative data disclosed | departs | E-01, E-04 |
| P-18 | Scatter fits measurement | complies | C-01 |
| P-19 | Uncertainty stated | departs | Topic 6 |
| P-20 | Uncertainty propagated | not applicable | no derived quantities with uncertainty |
| P-21 | Calibration described | departs | Topics 2–4 |
| P-22 | Zero resistance, resolution | not enough detail to tell | C-01 |
| P-23 | Diamagnetic shielding | departs | C-02 (optional for films) |
| P-24 | Thermodynamic signature | departs | C-02 (optional for films) |
| P-25 | Tc criterion | departs | C-01, C-04 |
| P-26 | Field dependence | departs | C-03; Topic 3 |
| P-27 | Which phase superconducts | departs | C-03 |
| P-28 | Growth conditions repeatable | departs | Topic 1 |
| P-29 | Thickness measured | complies | B-08 |
| P-30 | Composition measured | departs | B-01 |
| P-31 | Strain measured | departs | B-03 (not needed) |
| P-32 | Interface chemistry | not enough detail to tell | D-01 |
| P-33 | Substrate contribution | not enough detail to tell | C-03 (MgO is insulating) |
| P-34 | Peaks assigned | complies | B-02 |
| P-35 | Detection limit | departs | B-02, C-03 |
| P-36 | Relative intensities | not applicable | no intensity-based claim |
| P-37 | Angular calibration | not applicable | no peak-shift claim |
| P-38 | More than symmetric scan | complies | B-09 |
| P-39 | Specimen preparation | departs | Topic 4 |
| P-40 | Electron dose | departs | Topic 4 |
| P-41 | Image simulation and alternatives | departs | E-01, E-02 |
| P-42 | How much sample examined | departs | E-04 |
| P-43 | Terminal configuration | departs | C-01 |
| P-44 | Conversion to resistivity | departs | C-01 |
| P-45 | Excitation and heating | departs | Topic 3 |
| P-46 | Sampled volume | not applicable | no composition measured |
| P-47 | Image background correction | not enough detail to tell | Topic 4 |
| P-48 | Linear range, original files | not enough detail to tell | Topic 4 |
| P-49 | Pixel calibration | not enough detail to tell | scale bars only |
| P-50 | Scan distortion | not enough detail to tell | E-03 |
| P-51 | Filtering of images | not enough detail to tell | E-01 |
| P-52 | Yield, best vs typical | departs | Topic 5 |
| P-53 | Independent preparations | departs | Topic 5 |
| P-54 | Variation vs properties | departs | Topic 5 |
| P-55 | Preparation details | departs | Topic 1 |
| P-56 | Ageing and storage | departs | not stated |
| P-57 | Comparison with other labs | complies | C-06 (C-05 misquotes numbers) |
| P-58 | Thermometer calibration | departs | Topic 3 |
| P-59 | Sample at thermometer T | not enough detail to tell | Topic 3 |
| P-60 | Thermometer self-heating | not enough detail to tell | Topic 3 |
| P-61 | RF heating | not enough detail to tell | Topic 3 |
| P-62 | Settling time | not enough detail to tell | Topic 3 |

## Effect on verdicts

No verdict changed.
