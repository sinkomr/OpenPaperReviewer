# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the paper uses: molecular beam epitaxy of the heterostructure; STM topography and its Fourier analysis; scanning tunnelling spectroscopy of the gap (point spectra, line cuts); spectroscopic imaging of vortices and its Fourier transform (QPI); line-cut spectroscopy of vortex bound states with multi-peak fitting; a model fit of the zero-bias-peak profile; ARPES (supplementary only).

Ad hoc items were written for four techniques that carry the headline: vortex-core spectroscopy used to identify Majorana zero modes (P-19 to P-23), Fourier-transform STS (P-24), gap mapping on a moiré lattice (P-25), and characterization of the heterostructure and its layers (P-26, P-27). No ad hoc items were written for ARPES, because no ARPES data are in the material supplied.

### Core cards

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and where? | C-AVAILABILITY 1 | p. 19 |
| P-2 | Is the analysis code available, or the analysis described well enough to repeat? | C-AVAILABILITY 2 | p. 19; missing Methods |
| P-3 | Does each reported quantity carry an uncertainty, with its origin stated? | C-UNCERTAINTY 1 | gap values, level energies, FWHM, decay lengths, kF, EF |
| P-4 | Are uncertainties carried into derived quantities (level ratios, level spacing, model parameters)? | C-UNCERTAINTY 2 | p. 5, 6; Fig. 3G to I |
| P-5 | Is the calibration of bias, energy resolution, temperature and length scales described? | C-UNCERTAINTY 3 | p. 5; Figs. 1 to 4 |
| P-6 | Is there a comparison in which the claimed effect should be absent, and is it absent there? | C-CONTROLS 1 | ZBCP; QPI at zero field; bare FeTe |
| P-7 | Is every ordinary alternative to each headline interpretation tested by a measurement? | C-CONTROLS 3 | MZM, stacked vortex, pair-breaking QPI |
| P-8 | Is each processing step between raw data and figure described (FFT, filtering, fitting, normalization)? | C-PROCESSING 1 | Figs. 1E to I, 2D to G, 3F to I |
| P-9 | Are unprocessed data shown alongside processed results for the headline? | C-PROCESSING 2 | Fig. 3B to E against 3F to I |
| P-10 | Do the features survive reasonable changes of processing (number of peaks fitted, fit bounds, background)? | C-PROCESSING 3 | Fig. 3G to I |
| P-11 | Is the evidence for each tier-3 claim strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | MZM, stacked vortex, all vortices, number control |
| P-12 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | all headline claims |
| P-13 | Does each conclusion in the abstract and summary match a result in the body, no more strongly stated? | C-EVIDENCE 3 | abstract; p. 7 to 8 |
| P-14 | Are the same samples, values and units given everywhere they appear? | C-CONSISTENCY 1 | gaps, level energies, FWHM, figure sizes |
| P-15 | Can derived numbers be recomputed from the values given? | C-CONSISTENCY 2 | level spacing, ratios, flux count |
| P-16 | Does each figure show what the text says, with readable axes and scales? | C-CONSISTENCY 3 | Figs. 2I, 3A, 3G, 4B to D |
| P-17 | Is the number of independent samples, islands and vortices stated for each result? | C-STATISTICS 1 | all results |
| P-18 | Are the choices of which data to show as representative disclosed? | C-STATISTICS 3 | "typical" spectra; choice of vortex |

Dropped core items: C-CONTROLS 2 (randomization and blinding), C-STATISTICS 2 (effect sizes against significance thresholds) and C-STATISTICS 4 (scatter against a stated noise model) plainly do not apply: the paper makes no group comparison, uses no significance test and states no noise model to compare scatter with. C-CONSISTENCY 4 (separate measurements, separate data) and C-EVIDENCE 4 (values beyond established limits) are checked inside P-16 and P-15: no panel is presented as an independent repeat of another, and no quoted value was found to exceed an established limit.

### Ad hoc items

| Item | Question | Source | Benchmark | Where it applies |
|---|---|---|---|---|
| P-19 | Is the zero-bias peak width compared with the energy resolution, and shown against temperature or tunnel barrier? | ad hoc | [C-003]: a non-split peak of 0.3 meV width, close to the resolution, tested against temperature, field and tunnel barrier | p. 6; Fig. 2I |
| P-20 | Is the peak shown to stay unsplit over a distance at which an ordinary dispersing vortex state would be resolved as split? | ad hoc | [C-005], [C-006]: in thin Bi2Te3 films the zero-bias peak at the vortex centre splits right off the centre | p. 6; Fig. 3B to G |
| P-21 | Are the level-energy ratios established on several vortices, against a comparison class without a zero-bias peak? | ad hoc | [C-001]: seven vortices with integer ratios and three without a zero-bias peak with half-odd-integer ratios | p. 6; Fig. 3G |
| P-22 | Is the fraction of vortices that show a zero-bias peak given with the number of vortices and the field? | ad hoc | [C-004]: about 80 % at 1 T and 40 % at 3 T, from spectra at every vortex centre in the field of view | abstract; Fig. 4 |
| P-23 | Are the parameters of the model for the zero-mode profile taken from independent measurements? | ad hoc | [C-003]: EF, Δ and ξ0 = vF/Δ taken from the measured surface band, none fitted | Fig. 3H, I |
| P-24 | Is the vortex-induced modulation compared with maps at the same energies without field, and over an energy range wide enough to see dispersion? | ad hoc | [C-014]: FT-QPI compared at energies above the gap and below 0.5 mV at zero field | p. 5; Fig. 2 |
| P-25 | Is the gap modulation shown for each gap, in two dimensions, with a second probe? | ad hoc | [C-008]: both gaps mapped and the modulation imaged by Josephson STM on the same family of bilayers | p. 4; Fig. 1H, I |
| P-26 | Is the interstitial-Fe content of the FeTe layer in the measured sample characterized? | ad hoc | [C-009]: interstitial Fe mapped by STM and STEM, and shown to decide between antiferromagnetism and superconductivity | abstract; p. 7 |
| P-27 | Is the layer assignment of spectral features supported by a measurement that separates the layers, such as a thickness series? | ad hoc | [C-006]: vortex spectra compared across 1 to 6 QL of Bi2Te3 | p. 5 to 6; Fig. 4A |

All benchmark sources were opened in this run (see Part B and the Phase 4 files).

## Part B: Reference triage

Record check: `verify_citations.py` was run on a list of all 61 references with DOIs found through Crossref (the paper's list gives no identifiers). All 61 records match in first author, year and title or venue. One notice was found: reference 51 has an author correction (doi:10.1038/s41567-020-0870-4, 2020).

| Ref | Role in the paper | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| 51 Kong et al., Nat. Phys. 15, 1181 (2019) | theoretical and experimental basis for reading integer-spaced levels with a zero mode as topological | p. 3 ("consistent with Majorana zero modes(34, 35)" cites 34 and 35 instead), p. 6, p. 7 | matches | author correction, 2020 | high |
| 50 Chen et al., Nat. Commun. 9, 970 (2018) | one of two supports for "integer quantized CdGM states" | p. 6 | matches | none | high |
| 42 Chen et al., Phys. Rev. B 108, 184512 (2023) | comparison: star-shaped vortices on 1QL Bi2Te3/Fe(Te,Se) | p. 5 | matches | none | high |
| 52 Kopnin et al., Phys. Rev. Lett. 110, 027003 (2013) | main outside support for "multilayer stacking vortices" | p. 6 | matches | none | high |
| 53 Stolyarov et al., Nat. Commun. 9, 2277 (2018) | second support for the same | p. 6 | matches | none | high |
| 56 Yan et al., Nature 652, 342 (2026) | basis for superconductivity of FeTe under Te-rich conditions; origin of the zero mode | p. 7 | matches | none | high |
| 55 Xu et al., ACS Nano 20, 16426 (2026) | same | p. 7 | matches | none | medium |
| 41 Wang et al., Nature 652, 335 (2026) | comparison for moiré modulation of the gap | p. 4 | matches | none | high |
| 48 Li et al., Adv. Mater. 22, 4002 (2010) | source for the ARPES comparison of kF and EF of 1QL Bi2Te3 | p. 5 | matches | none | high |
| 17 Wang et al., Science 362, 333 (2018) | background in the text; the model of Fig. 3H, I is the kind this work introduced, though the caption cites nothing | p. 2 | matches | none | high |
| 14 = 49 Xu et al., Phys. Rev. Lett. 114, 017001 (2015) | comparison: dispersive vortex states in Bi2Te3/NbSe2 | p. 2, p. 5 | matches (listed twice) | none | medium |
| 25 Machida et al., Nat. Mater. 18, 811 (2019) | support for "alloy-induced chemical inhomogeneity, leading to non-uniform spatial distributions of MZMs" | p. 3 | matches | none | medium |
| 24 Oli et al., AIP Adv. 13, 105224 (2023) | same | p. 3 | matches | none | medium |
| 26 Liu et al., Nat. Commun. 11, 5688 (2020) | support for CaKFe4As4 being "limited by the polar surface problem" | p. 3 | matches | none | medium |
| 32 Qin et al., Nano Lett. 20, 3160 (2020) | earlier report of superconductivity in the same heterostructure | p. 3 | matches | none | medium |
| 31, 33 | earlier reports of interfacial superconductivity in Bi2Te3/FeTe and related bilayers | p. 3, p. 7 | match | none | medium |
| 43, 47 | comparison for the sixfold QPI pattern of Bi2Te3 | p. 5 | match | none | medium |
| 58, 57 | charge transfer and enhanced spin-orbit coupling from Bi2Te3 | p. 7 | match | none | medium |
| 36, 37 | peak-dip-hump structures in other heterostructures | p. 4 | match | none | low |
| 54 Zhao et al., J. Phys.: Condens. Matter 34, 325801 (2022) | in the list but not cited in the text | none | matches | none | low |

Background, low priority (records match, no notices): 1 to 13, 15, 16, 18 to 23, 27 to 30, 34, 35, 38 to 40, 44 to 46, 59 to 61.

### Incomplete or placeholder citations

- Reference 54 appears in the list but is cited nowhere in the text. The sentence "a Dirac-like surface states has been detected by our ARPES measurements and another group" (p. 7) carries no citation number.
- References 14 and 49 are the same paper.
- "see details in Methods" (p. 4) points to a section that the PDF does not contain.
- The model curve in Fig. 3H, I ("theoretical calculation of MZM spatial profile") has no equation and no reference.
- "These spectroscopic signatures are consistent with Majorana zero modes(34, 35)" (p. 3): references 34 and 35 are the original work on ordinary vortex bound states and on the quantum limit, not on Majorana modes.

### Relevant work not cited where a reader would expect it

None is added from outside the paper's own list. Two of the paper's own references say more than the paper takes from them, and are used in the review: reference 42 reports, on a 1QL Bi2Te3 film, a zero-bias peak at the vortex centre that splits with distance and is read there as topologically trivial [C-005]; reference 25 reports that chemical disorder is unrelated to the presence of the zero-energy vortex state [C-004].
