# Review of "Rydberg excitons in shape-controlled Cu2O microcrystals grown by hydrothermal reduction"

| | |
|---|---|
| Paper | arXiv:2612.38849v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary
The paper grows faceted Cu2O microcrystals by formic-acid reduction, anneals them at 250-300 °C and reports yellow Rydberg excitons. The growth of three shapes, the Rydberg series to 6P in absorption on one crystal, and the Rydberg fit are shown. The weaker points are those about how general and how far: the 7P line that sets n = 7 is a 2.8 sigma feature whose fitted strength is compatible with zero, no count of crystals supports "routinely", and no non-annealed control spectrum is shown. The most important reason is that the headline maximum and yield each rest on single, unreplicated spectra.

**In plain language.** The authors made small, well-shaped crystals of a copper oxide by a low-temperature chemical method and saw large "Rydberg" excitations in them. That much is convincing for the best crystal up to the sixth level. The seventh level is faint and uncertain, and the paper does not say how many crystals work.

## 2. What the paper establishes
- Three faceted morphologies over about 1.5-100 µm from simple recipes, with matching XRD texture (A-01).
- Annealing lowers the sub-gap background near 1S and changes the deep-level bands (B-01, B-05).
- An nP series in absorption on one annealed crystal, with 6P clearly visible (C-04), fitted by Eg = 2.1707 eV and Ry = 79 meV, which this review reproduces from the figure (C-06); widths fall more slowly than n^-3 (C-07).
- A single 1S line, so no splitting above about 0.3 meV (D-01), and single P lines (D-03).
- Local temperature under laser excitation, with a stated sensitivity floor; recomputed (D-05). Using the 1S shift as a thermometer and avoiding a Fourier filter on fringed data are sound practice.
- The comparison with other routes and the integration prospect, as hedged (E-01, E-02, E-03, E-06); green 1S line (C-09).

## 3. Main problems

### 3.1 Critical
None.

### 3.2 Major

#### I-1: n = 7 rests on a marginal line (C-05)
In the Fig. 5c inset the 7P feature is comparable to the noise beyond it. Its amplitude is 2.8 sigma in a fit restricted to the 6P-7P region; in the global fit its strength is 0.008 with the lower error bar reaching zero (Fig. 6c). The spectrum has had a 0.41 meV fringe subtracted, comparable to the widths, and it is the best crystal of an unstated number. The narrower statement that holds: the series is resolved to 6P, with a tentative 7P. The paper calls the line weak and gives the 2.8 sigma, and its position fits the series, but it also states that this "locates nmax = 7 precisely". A fringe-free repeat with longer integration, shown raw and processed, would settle it.

#### I-2: Yield and the role of annealing are asserted without data (C-01, C-02)
"Routinely ... up to n = 4" is shown by one crystal per technique, with no number measured; 4P in PLE is weak. That annealing is a prerequisite is stated, but no non-annealed nP spectrum is shown. The paper says that most crystals reach n = 4, on crystals from several batches, and reports the non-annealed result in words; neither comes with a number. A distribution of highest n over annealed and non-annealed crystals would settle both.

#### I-3: The Raman defect indicator is a single, unqualified ratio (B-02)
I150/I220 changes from 0.38 to 0.34 or 0.30, one value per condition, no uncertainty or baseline description. The other forbidden lines in Fig. 4d are not quantified. The cited source, read as abstract, attributes forbidden modes to split copper vacancies but does not propose this ratio [C-012]; its statement that the off-resonance spectrum is independent of growth does not bear directly on a 532 nm, above-gap measurement. Both anneals lower the ratio towards the natural value with identical settings, but one value per condition cannot show the size of the scatter. The ratios do decrease as stated; a reduced defect density is not shown by them (B-03, rated Minor).

#### I-4: "Optically flat" is shown only locally (A-04)
Profilometry gives about 250 nm rms height variation over 4-80 µm, comparable to the 210 nm wavelength in the crystal. The paper attributes this to facet shape and tests short scales optically (no scattering seen; transmitted mode nearly Gaussian; Rydberg lines seen through unpolished crystals), which supports use in transmission, but with one crystal and a spot about 2 µm wide. A wavefront or AFM map over the intended aperture would settle it.

## 4. Minor and cosmetic points
- Stress bound (D-02): 1 MPa uses the 30 µeV resolution, but the 1S line is about 0.3 meV wide, giving about 10 MPa and strain below about 4 x 10^-4. This stays far below the 0.5 % quoted for foils.
- Growth conditions (B-08): the 1.7 eV band match does not identify them; the body says only "may indicate", and no natural spectrum is shown.
- Charged-defect density (D-04): the estimates are 4 x 10^12 and 3-6 x 10^13 cm-3; quote a range. An extra check from this review: the fitted gap is 1.4 meV below the natural value, which the gap-shift law of [15] gives at about 10^13 cm-3 (extrapolated) [C-003]. The paper does not discuss this offset.
- Lognormal fits (A-02) do not follow the octahedron histogram.
- Single-crystal XRD is not shown (A-03); no annealed/non-annealed surface comparison (A-05).
- Green 1S label (C-09): [35] describes the 2.1544 eV state as strongly mixed, so the name is a simplification [C-014].
- Other rated points: B-03, B-04, B-06, B-07, C-03, C-08, E-04, E-05.
- No data or code availability statement.

## 6. References
[5], [15], [16], [19], [28] (morphology control) and [36] support their use. [22] supports in part (float-zone crystals, not oxidised foils). [25] (preprint) supports the strain coefficient and reduced oxygen-vacancy emission in oxidised microcrystals; its data do not by themselves establish one defect population for oxidising routes. [32] supports the defect origin of forbidden Raman modes, not the ratio metric (abstract only). [23] read as abstract only.

## 7. Methods
Sound: particle-size statistics on 73-177 crystals, same-holder comparisons before and after annealing, a mounted natural reference, fringe modelling in place of Fourier filtering, and thermometry with a stated floor. Gaps: crystal counts and selection rules, non-annealed spectroscopy control, raw spectra and fit settings, uncertainties on Raman ratios and fitted energies, availability.

## 8. What would settle the open questions
No finding is Critical. In order of weight: (1) nmax over a stated number of annealed and non-annealed crystals; (2) a fringe-free repeat of the best crystal showing 7P raw; (3) Raman ratios on many spots with uncertainties; (4) wavefront or AFM flatness over the aperture; (5) natural-crystal sub-gap PL on the same setup; (6) a 1S line-shape or polarisation analysis for strain.

## 9. Assessment of the headline claims
| Headline claim | Assessment |
|---|---|
| A-01: selectable free-standing crystals | established |
| A-04: optically flat facets | established in part |
| B-01: background near 1S reduced | established |
| B-02: defect Raman modes reduced | established in part |
| C-02: routinely up to n = 4 | established in part |
| C-04: 6P clearly resolved | established |
| C-05: n = 7 with weak 7P | established in part |
| D-01: no 1S strain splitting | established |
| D-03: no P field splitting | established |
| E-06: could be integrated without processing | established |

## Appendix A: Verdict for every claim
| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Morphology and size control | 2 | Supported | none | High |
| A-02 | Lognormal size distributions | 1 | Unsupported | Minor | High |
| A-03 | Single-crystal XRD | 1 | Cannot Evaluate | Minor | High |
| A-04 | Optical flatness of the facets | 2 | Partially Supported | Major | Medium |
| A-05 | Surface quality preserved by annealing | 2 | Unsupported | Minor | High |
| B-01 | Sub-gap background near 1S | 1 | Supported | none | Medium |
| B-02 | Raman ratio after annealing | 2 | Partially Supported | Major | Medium |
| B-03 | Raman ratio as a defect-density measure | 2 | Unsupported | Minor | Medium |
| B-04 | Cause of the XRD texture change | 2 | Unsupported | Minor | Medium |
| B-05 | Change of the sub-gap bands | 1 | Supported | none | High |
| B-06 | Role of oxygen in annealing | 2 | Partially Supported | Minor | Medium |
| B-07 | Annealed spectrum compared with natural crystals | 1 | Partially Supported | Minor | High |
| B-08 | Same 1.7 eV band, similar growth conditions | 2 | Partially Supported | Minor | Medium |
| C-01 | Annealing as a prerequisite | 2 | Unsupported | Major | High |
| C-02 | How routinely n = 4 is seen | 2 | Partially Supported | Major | High |
| C-03 | 2P to 4P in PL and PLE | 1 | Partially Supported | Minor | Medium |
| C-04 | 6P on the best crystal | 2 | Supported | none | High |
| C-05 | The 7P line | 2 | Partially Supported | Major | High |
| C-06 | Rydberg fit | 1 | Supported | none | High |
| C-07 | Linewidth scaling | 1 | Supported | none | High |
| C-08 | Oscillator strengths | 2 | Partially Supported | Minor | Medium |
| C-09 | Green 1S assignment | 1 | Supported | none | Medium |
| D-01 | Unsplit 1S line | 2 | Supported | none | Medium |
| D-02 | Stress bound from the 1S line | 2 | Partially Supported | Minor | High |
| D-03 | No P-line doublets | 1 | Supported | none | Medium |
| D-04 | Charged-defect density | 2 | Partially Supported | Minor | Medium |
| D-05 | Local temperature | 1 | Supported | none | High |
| E-01 | State of synthetic routes | 1 | Supported | none | Medium |
| E-02 | Novelty of solution-grown Rydberg crystals | 2 | Supported | none | Medium |
| E-03 | Comparison of highest n | 1 | Supported | none | Medium |
| E-04 | Defect populations of oxidising routes | 2 | Partially Supported | Minor | Medium |
| E-05 | Low-temperature growth as the route to quality | 2 | Unsupported | Minor | Medium |
| E-06 | Prospect for integration | 2 | Supported | none | Medium |

## Appendix B: Sources
| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | [5] T. Kazimierczuk et al., Giant Rydberg excitons in the copper oxide Cu2O, Nature 514, 343 (2014) | full_text | confirmed |
| C-002 | [6] J. Heckötter et al., Rydberg excitons in Cu2O at millikelvin temperatures, arXiv (2025) | full_text | confirmed |
| C-003 | [15] S. O. Krüger, H. Stolz, S. Scheel, Interaction of charged impurities and Rydberg excitons in cuprous oxide, Phys. Rev. B 101, 235204 (2020) | full_text | corrected |
| C-004 | [16] J. Heckötter, D. Janas, R. Schwartz, M. Aßmann, M. Bayer, Experimental limitation in extending the exciton series in Cu2O, Phys. Rev. B 101, 235207 (2020) | abstract | confirmed |
| C-005 | [19] K. Morin, D. Lagarde, A. Gillet, X. Marie, T. Boulier, Phys. Rev. Materials 8, 026202 (2024) | full_text | confirmed |
| C-006 | [22] S. A. Lynch et al., Rydberg excitons in synthetic cuprous oxide Cu2O, Phys. Rev. Materials 5, 084602 (2021) | full_text | confirmed |
| C-007 | [23] M. Zervos et al., Rydberg Excitons in Cu2O Crystals Grown by High-Temperature Dry Oxidation of Solid Cu, Adv. Quantum Technol. 9, e70569 (2026) | abstract | confirmed |
| C-008 | [25] S. Steinhauer et al., Rydberg excitons in Cu2O microcrystals grown on a silicon platform, Communications Materials 1, 11 (2020) | full_text | corrected |
| C-009 | [26] J. DeLange et al., Highly-excited Rydberg excitons in synthetic thin-film cuprous oxide, Scientific Reports 13, 16881 (2023) | full_text | confirmed |
| C-010 | [27] K. Barua et al., Bottom-up Fabrication of 2D Rydberg Exciton Arrays in Cuprous Oxide, arXiv:2408.03880 (2024), preprint of the work cited as Commun. Mater. vol. 6, art. 21 | full_text | confirmed |
| C-011 | [28] H. Y. Zhao, Y. F. Wang, J. H. Zeng, Hydrothermal Synthesis of Uniform Cuprous Oxide Microcrystals with Controlled Morphology, Crystal Growth & Design 8, 3731 (2008) | abstract | confirmed |
| C-012 | [32] T. Sander et al., Correlation of intrinsic point defects and the Raman modes of cuprous oxide, Phys. Rev. B 90, 045203 (2014) | abstract | confirmed |
| C-013 | [36] S. O. Krüger, S. Scheel, Waveguides for Rydberg excitons in Cu2O from strain traps, Phys. Rev. B 97, 205208 (2018) | full_text | confirmed |
| C-014 | [35] F. Schweiner, J. Main, G. Wunner, C. Uihlein, The even exciton series in Cu2O, Phys. Rev. B 95, 195201 (2017) | full_text | confirmed |
| C-015 | [34] A. Brewin, M. P. A. Jones, S. J. Clark, Re-evaluating photoluminescent defects in Cu2O, arXiv (2026) | full_text | confirmed |
| C-016 | [Kang (supplement [6])] D. D. Kang et al., Temperature study of Rydberg exciton optical properties in Cu2O, Phys. Rev. B 103, 205203 (2021) | full_text | confirmed |
| C-017 | [29] K. B. Chang et al., Removal of Copper Vacancies in Cuprous Oxide Single Crystals Grown by the Floating Zone Method, Crystal Growth & Design 13, 4914 (2013) | abstract | confirmed |

## Appendix C: Limits of this review
- Abstract only: [16] (C-004), [23] (C-007), [28] (C-011), [29] (C-017), [32] (C-012). B-02 and B-03 rest partly on the [32] abstract.
- Preprint only: [5], [15], [19], [22], [25], [26], [27], [34 is itself a preprint], [36], [35], the thermometer source.
- The card benchmarks of the general checklist were not reopened and are not cited for any finding.
- Values read from figures (1S widths, fitted line positions, histogram heights) carry the stated reading uncertainties; no raw data were available.
- The natural-crystal spectra behind the diamonds in Fig. 6 were not available.
- Single-crystal XRD data are not shown.
- [35] was read as arXiv v1; [33], cited for natural-crystal spectra, was not opened and nothing here rests on it.
- No person has checked this review.
