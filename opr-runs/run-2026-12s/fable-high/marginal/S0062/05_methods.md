# Phase 5: Methods deep-dive

## Topic 1: Sample growth and characterization

**What the paper does.** States the layer sequence, "a 20 unit cell FeTe layer ... followed by a 1QL-Bi2Te3 layer" (p. 4), grown by molecular beam epitaxy (p. 3), and calls the heterostructure "stoichiometric" (abstract, p. 3, p. 7). It refers to "Methods" for details (p. 4); the PDF has none. Fig. 1D to G show an atomically resolved Te-terminated surface with a moiré pattern.

**What standard practice requires.** Substrate, growth and annealing conditions, and a measurement of thickness and of composition. For FeTe the interstitial-Fe content decides between antiferromagnetism and superconductivity and is measured by STM and STEM in [C-009].

**Assessment.** Gap. The topography is of good quality and shows the surface the paper describes. The thicknesses, the substrate and the stoichiometry cannot be checked, and the paper's own p. 7 treats the removal of excess Fe as a possibility ("may produce").

**Claims affected.** A-01, A-02, E-04.

**What would close it.** The Methods section; an image of the bare FeTe surface beside an island with the interstitial Fe counted.

## Topic 2: Tunnelling spectroscopy as acquired

**What the paper does.** Every caption gives the setpoint (10 mV; 200 pA, 500 pA or 1 nA) and the lock-in modulation (0.1 mV). Temperatures are given: 1.6 K for Fig. 1, 0.4 K for the vortex work (p. 5). The resolution is stated as "~0.37 meV at 0.4 K" (p. 5).

**What standard practice requires.** How the resolution was determined (for example from a superconducting reference gap), whether the modulation is rms or peak, and a bias-offset correction; [C-003] derives its resolution and compares it with the peak width.

**Assessment.** Sound in the reporting of settings; gap in calibration. Thermal broadening at 0.4 K is 3.5 kBT = 0.12 meV, and a 0.1 mV rms modulation adds about 0.25 meV, so 0.37 meV is a plausible figure, but its derivation is not given. Fig. 2I shows the zero-field gap and the zero-bias peak both centred near −0.1 to −0.15 mV, which points to an uncorrected bias offset of that size; it is small against the level energies but comparable to the uncertainty quoted for L0 (±0.11 meV). The gap values come from 1.6 K data (Fig. 1) or from a fit whose temperature is not stated, while the vortex analysis is at 0.4 K.

**Claims affected.** A-05, C-03, C-05, C-07.

**What would close it.** The resolution measurement, the offset correction, and the temperature of each spectrum.

## Topic 3: Length scales and figure consistency

**What the paper does.** Gives frame sizes and scale bars in each caption.

**What standard practice requires.** One consistent scale per image, and axes from which values can be read.

**Assessment.** Gap, small. Fig. 3A is captioned 100 nm × 100 nm but is not square, and its 20 nm bar implies about 155 nm × 113 nm. Fig. 2G is centred at about +0.02 Å⁻¹, not zero. Fig. 4B to D carry no island outline or vortex markers. The field of Fig. 3 is not in its caption. The supplementary figure labels in the text disagree with each other (Fig. S8, S8A, S10). Other scales check out: the moiré period read from Fig. 1I (3.0 ± 0.1 nm) agrees with the caption (2.9 nm) and with 7 lattice constants (3.07 nm); the fringe spacing in Fig. 3A (about 2.6 nm by the bar) agrees with the wavevector of Fig. 2G.

**Claims affected.** B-01, E-02.

**What would close it.** Corrected caption or bar for Fig. 3A; outlines and markers in Fig. 4.

## Topic 4: Multi-peak fitting of the line-cut spectra

**What the paper does.** Extracts peak positions "by multi-peak fitting" (Fig. 3F, G) and the zero-bias intensity "using multi-Lorentzian fitting" (Fig. 3H, I). The raw line cuts are shown beside the fits as colour plots and waterfalls (Fig. 3B to E), which lets a reader see the features before fitting.

**What standard practice requires.** The line shape, the number of components, bounds, background, and how uncertainties were obtained; a check that the result survives a change in the number of components.

**Assessment.** Gap. None of these is stated. Three signs that the fit choices matter: in Fig. 3G, 14 of 21 L−2 markers sit between −2.39 and −2.43 mV, next to the frame edge, while the text gives −2.1 ± 0.13 meV; L2 is returned at 13 of 21 positions; and the width quoted for the zero-bias peak (0.5 meV) is about half the width of the peak in the raw curve of Fig. 2I (about 0.9 mV). The uncertainties on the five levels (0.11 to 0.22 meV) are not carried into the level ratio.

**Claims affected.** C-05, C-06, C-07, C-08, C-09, D-01.

**What would close it.** The fit model and bounds, example fits over raw spectra, and the same analysis with three and with seven components.

## Topic 5: The model for the zero-bias profile

**What the paper does.** Overlays a "theoretical calculation of MZM spatial profile" on the zero-bias intensity along two cuts, with the decay length fitted (10.68 and 11.32 nm) and "Δ and EF ... given by experimental results" (Δ = 4.4 meV, EF = 20 meV).

**What standard practice requires.** The equation and its source; parameters fixed by independent measurement, as in [C-003], where EF, Δ and ξ0 = vF/Δ come from the measured surface band and nothing is fitted; a comparison with the profile an ordinary state would give.

**Assessment.** Gap. The equation is not given. Δ = 4.4 meV is not one of the paper's gap values (1.85 and 2.92 meV) and equals the energy the paper gives for a dip; it also equals the gap [C-009] reports for stoichiometric FeTe films, which would make it a value from another sample. The origin of EF = 20 meV is not stated. With the length free, the agreement is a description of the profile, not a test.

**Claims affected.** C-10, D-01.

**What would close it.** The model, the measurements behind its parameters, and a fit with the length fixed.

## Topic 6: Number of samples, islands and vortices; choice of data shown

**What the paper does.** Shows one topography area, one vortex in Fig. 2, one island with one vortex and two line cuts in Fig. 3, and one area at three fields in Fig. 4. Spectra are called "Typical" (Fig. 2I).

**What standard practice requires.** The number of samples, islands and vortices behind each statement, and how the examples were chosen. [C-004] takes a spectrum at every vortex centre in the field of view and reports the fraction with a zero-energy state at each field; [C-001] bases the level-ratio rule on ten vortices.

**Assessment.** Gap, and the one that matters most. No count is given anywhere. The abstract's "all measured vortices" and the level sequence both rest on a number the reader does not have, and the analysed sample is one vortex.

**Claims affected.** E-01, E-02, E-03, C-07, C-08, D-01, D-03.

**What would close it.** A table of all vortices measured with island, field, temperature and centre spectrum.

## Topic 7: Controls and layer assignment

**What the paper does.** Compares the island with bare FeTe (Figs. S3D to F, not supplied) and the in-vortex modulation with a zero-field pattern (Fig. S8, not supplied). For the two sets of vortex states it argues from symmetry and decay length and from analogy with iron-based superconductors.

**What standard practice requires.** A measurement whose outcome differs between the claimed reading and each ordinary one: for the zero-bias peak, a region where the ordinary dispersing peak would be resolved as split [C-005], [C-006], and the peak width against temperature [C-003]; for the layer assignment, a change of one layer at a time, such as the thickness series of [C-006] or bare superconducting FeTe as in [C-009].

**Assessment.** Gap. No control of this kind is in the main text. The alternatives to the Majorana reading and to the two-layer picture are argued against, or not mentioned, and not tested. The paper says that "Other alternative scenarios are discussed in the Supplementary Materials" for the modulation; those could not be seen.

**Claims affected.** B-05, B-06, C-04, D-01, D-02, D-03, D-04, D-07.

**What would close it.** Vortex spectroscopy on Te-annealed bare FeTe and on thicker Bi2Te3 islands; individual spectra at 3 to 8 nm from the core; zero-field Fourier maps at the same energies.

## Topic 8: Consistency of quantities across the paper

**What the paper does.** Quotes gaps, level energies, a level spacing, a peak width, kF and EF in the text and plots most of them.

**What standard practice requires.** One value per quantity, recomputable from the inputs.

**Assessment.** Mixed. Consistent: the level spacing of the dispersive branch (2.92² / 300 = 0.028 meV against "~0.03 meV"); four of the five level energies between text and Fig. 3G; the moiré period; Δ²/EF = 0.97 meV for the model parameters against a first level spacing of 0.8 to 0.9 meV. Not consistent: side-peak spacing "about 0.7 meV" against 0.79 to 1.17 meV from the listed levels; L−2 (text −2.1, figure about −2.4); peak width (text 0.5 meV, Fig. 2I about 0.9 mV) and height (text "twice", figure about 1.6 times); the gap used in the model (4.4 meV) against the gaps reported (1.85, 2.92 meV); kF ~0.3 nm⁻¹ against half the modulation wavevector, 1.3 nm⁻¹; "neither FeTe nor Bi2Te3 is superconducting" (p. 4) against superconducting FeTe (p. 7); maps at ±3 meV described as outside a gap whose outer peak is at ±2.92 meV.

**Claims affected.** A-05, A-08, B-03, C-02, C-05, C-06, C-07, C-10.

**What would close it.** A table of each quantity with its source figure, uncertainty and temperature.

## Topic 9: Availability of data, code and supplementary material

**What the paper does.** "Source data will be provided with this paper"; further data and the analysis code on request (p. 19). The preprint has no ancillary files, no Methods section and no supplementary figures, though the text cites Figs. S2 to S11.

**What standard practice requires.** The material a claim cites, available with the paper; data in a repository.

**Assessment.** Gap. Five claims rest wholly on missing items, and several more partly.

**Claims affected.** A-01, A-04, B-05, C-02, D-06; partly A-03, A-05, B-06, C-04, C-10, D-03, D-07, E-05.

**What would close it.** Posting the Methods and supplementary figures with the preprint, and depositing the spectra of Figs. 2 to 4.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 9 |
| P-2 | Code and analysis detail | departs | Topics 4, 9; A-01 |
| P-3 | Uncertainty stated | departs | A-05, A-06, C-05, C-07, C-09; Topic 4 |
| P-4 | Uncertainty carried through | departs | C-07, C-10 |
| P-5 | Calibration described | not enough detail to tell | Topics 2, 3; C-03 |
| P-6 | Control comparison | not enough detail to tell | A-04, B-05, D-01; Topic 7 |
| P-7 | Alternatives tested | departs | B-02, B-06, D-01 to D-04; Topic 7 |
| P-8 | Processing steps described | departs | Topics 4, 5; C-10 |
| P-9 | Unprocessed data shown | complies | C-01, C-08; Topic 4 |
| P-10 | Robustness to processing | departs | C-07, C-08; Topic 4 |
| P-11 | Evidence for tier-3 claims | departs | D-01, D-03, D-07, E-01, E-04 |
| P-12 | Independent lines of evidence | departs | A-06, D-01, D-03 |
| P-13 | Conclusions matched to results | departs | A-07, E-01 to E-05 |
| P-14 | Same values everywhere | departs | Topic 8; A-05, A-08, C-05, C-06, C-07, C-10 |
| P-15 | Numbers recomputable | complies | B-04, C-03, E-02; Topic 8 (one open point: C-02) |
| P-16 | Figures show what text says | departs | B-01, B-03, C-05, E-02; Topic 3 |
| P-17 | Sample size stated | departs | Topic 6; A-06, C-07, D-03, E-01 to E-03 |
| P-18 | Choice of representative data | not enough detail to tell | Topic 6 |
| P-19 | Peak width against resolution | departs | C-05, D-01; Topic 2 |
| P-20 | Unsplit over a resolving distance | departs | C-08, D-01 |
| P-21 | Level ratios on several vortices | departs | C-06, C-07, D-01 |
| P-22 | Fraction of vortices with a peak | departs | E-01, E-02 |
| P-23 | Model parameters independent | departs | C-10; Topic 5 |
| P-24 | Zero-field and wide-energy comparison | not enough detail to tell | B-03 to B-06 |
| P-25 | Gap modulation for each gap, in 2D | departs | A-06, A-07 |
| P-26 | Interstitial Fe characterized | departs | A-02; Topic 1 |
| P-27 | Layer-separating measurement | departs | C-04, D-03, D-04; Topic 7 |

## Effect on verdicts

No verdict changed.
