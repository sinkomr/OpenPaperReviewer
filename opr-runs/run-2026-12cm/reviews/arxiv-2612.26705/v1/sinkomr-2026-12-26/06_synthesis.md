# Review of "Vibrational spectroscopy and microscopic identity of hydrogen-related defects in rutile GeO2"

| | |
|---|---|
| Paper | arXiv:2612.26705v1 |
| Notices on the paper | none found (arXiv abstract page, fetched 2026-12-26) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports low-temperature infrared absorption of hydrogen and deuterium in flux-grown rutile GeO2, with DFT migration barriers. The spectroscopy holds up well: a strong as-grown O–H line at 3199 cm−1, isotope partners, a mixed-gas test with no new lines, polarization perpendicular to c, and a D-containing line at 2300 cm−1 that vanishes by 135–200 °C while other O–D lines gain its intensity. The microscopic identifications are much less secure. No measurement or calculation tests the germanium vacancy; the 2300 cm−1 line is not separated from a weakly bound complex; and the account of the missing hydrogen partner is not established: the paper's own hop rates make deuterium mobile at room temperature as well. That last point is the most important: the calculated isotope difference is only a factor of six in rate.

**In plain language.** The authors shine infrared light on crystals to see hydrogen atoms vibrating inside them, and those measurements look sound. Their explanations of exactly where the hydrogen sits are reasonable guesses that the data do not yet prove. One explanation, why the hydrogen version of one signal is missing, sits uneasily with their own calculation.

## 2. What the paper establishes

- A dominant O–H line near 3199 cm−1 is present in all four as-grown crystal types (B-01), with growth-dependent extra lines after hydrogenation (B-03). Its weak shoulder is a separate species (B-10).
- O–D partners with ratios 1.334–1.340 (C-01); no new lines in mixed H2/D2 treatment, consistent with single-hydrogen centres (C-03); dipoles perpendicular to c (C-06); smooth single-line temperature behaviour, unlike TiO2 (C-08).
- No O–H partner of the 2300 cm−1 line is seen (C-04).
- D2 disappears on annealing at 135 °C and 200 °C and other O–D lines gain about the lost intensity (D-03); it partly returns near 600 °C and all O–D lines are gone by 880 °C (D-01, D-06, D-07).
- The classical barrier, zero-point corrections and diffusion lengths reproduce from the stated inputs (E-01, E-02, E-04), and the paper's hedged reading that trapping, not out-diffusion, governs annealing is consistent with them (E-06, E-08).

Two independent growth routes and the isotope and polarization controls are done well.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The identity of H1 rests on argument, not on a test (B-07, B-08)

Presence of H1 in Li/Mo- and Na/K-flux crystals shows a partner common to both, not an intrinsic one: the GeO2 starting material and common impurities such as Si are shared, and no chemical analysis is reported. Nothing measured or computed involves a germanium vacancy; only isolated Hi+ is calculated, and its stretch (3202 cm−1) happens to coincide with H1, which the paper does not discuss. The abstract calls the vacancy tentative; the conclusion says H1 is "linked to native VGe defects". What is established: H1 is an O–H centre common to all samples, with VGe one candidate. To resolve: trace analysis against H1 intensity, computed VGe–H frequencies and orientations, irradiation or vacancy-sensitive measurements.

#### I-2: The assignment of D2 to isolated interstitial deuterium is not discriminated (D-09)

The supporting points are polarization, fragility on annealing, analogy with SnO2, its position as the lowest O–D line and a harmonic PBE value of 2332 cm−1. The calculated value is closer to the 2336 cm−1 line than to D2, and the calculated H partner coincides with H1; harmonic values cannot separate lines tens of cm−1 apart. A weakly bound OD–X complex would also decay at low temperature and release deuterium. No site-symmetry measurement (stress) or donor signature is reported; the paper itself proposes stress dichroism. What is established: a thermally fragile, c-perpendicular O–D centre for which Di is a plausible candidate.

#### I-3: The kinetic explanation is not borne out by the paper's own numbers (E-07, E-05, D-05)

At 300 K the paper gives hop times of 2.9 µs for H and 17.9 µs for D (p. 8): both mobile, differing by a factor of six. The statement that D needs slightly elevated temperature does not follow (E-05). Persistence of D2 over "days to weeks" is stated without any time series (D-05).

With first-order capture at common traps, f(H) = f(D)^6 (review calculation): if half of D2 survives, about 1 % of its H partner does; if 80 % survives, 25 % does. So an absent H line is possible in a time window, but the delay between quench and measurement is not given (E-07). A rough capture estimate (assumed capture radius 2 nm, 10^18 cm−3 traps) gives tens of milliseconds for free Di, which would leave no D2 at all; either the barrier is much higher, traps are scarce or saturated, or D2 is not free Di. These estimates depend on the assumed radius and trap density and on three-dimensional capture for one-dimensional motion, and may be far too fast: the abstract of reference 42 reports a hydrogen donor in SnO2 stable at room temperature for weeks.

What is established: H hops several times faster than D in the model, which could contribute. To resolve: D2 area against time and temperature from minutes after quench, and a search near 3070 cm−1 after the shortest possible delay.

## 4. Minor and cosmetic points

- D-04: "rapid out-diffusion" of H at room temperature (p. 4) does not fit a 5 µm per hour length against plates at least 0.5 mm thick; p. 8 and the conclusion rely on trapping, so only the sentence needs correcting.
- E-03: 2332 cm−1 is closer to the 2336 line (4 cm−1) than to D2 (32 cm−1); the agreement does not select D2.
- A-01: reference 3 gives anisotropic electron mobility (244 and 377 cm2/Vs), not isotropic.
- A-02: reference 7 gives 0.45–0.54 eV acceptor levels and calls the Al one relatively large.
- A-04: infrared work on OH in rutile-type GeO2 was published in 2009 (Thomas et al.); the "first experimental footprint" sentence needs narrowing. Only its title and abstract were seen.
- A-05: samples are called n-type on p. 2 and insulating or semi-insulating on p. 8.
- B-02: in the undoped (Na/K) crystal of Fig. 1, H1 does not rise on hydrogenation (digitized area 21.4 → 20.2 cm−2), against "across all samples".
- B-04: the post-hydrogenation lower bound of 5×10^17 cm−3 is not met by that crystal (2–5.5×10^17), and the conversion factor should carry cm−1.
- B-05, B-06: carbon is not excluded by a thermodynamic argument; shared impurities are not addressed.
- B-09: reference 7 calls VGe shallow in its text and deep in its abstract; low formation energy needs a high Fermi level.
- C-02: the harmonic ratio is √(µD/µH) = 1.374, not 1.353.
- C-05: a broadened O–H partner is not tested.
- C-07, A-03, D-08: could not be checked against the cited full texts. The abstract of reference 46 concerns SnO2 lattice dynamics; please confirm it is the intended source for OH–X temperature shifts.
- C-09: ⊥c polarization is consistent with, but does not single out, interstitial-like sites.
- D-02: removing 10 µm per face does not show a homogeneous distribution.
- D-10: being the lowest line is not a discriminating argument.
- F-01: the transport null has no data or method. F-02: "negligible compensation" is not in the cited abstract.
- Not mentioned in the text: a line near 2445 cm−1 in the (Na/K) spectra (Figs. 3, 7); the fall of the 2359 cm−1 line as D2 recovers near 600 °C; the anneal step duration of Fig. 6.

## 6. References

References 42 and 45 support their use. References 7 and 2 support theirs in part; reference 3 does not support "isotropic". References 25, 38, 39, 46 and 47 could not be judged from abstracts. Thomas et al. (2009), not cited, bears on the priority statement.

## 7. Methods

Spectroscopy: isotope substitution, mixed gas and polarization are sound. Intensities: no areas, borrowed SnO2 calibration, units error. Kinetics: no delay, storage temperature or room-temperature time series. DFT: barrier and zero-point arithmetic reproduce; only Hi+ is computed, so it cannot discriminate assignments, and only c-axis hops are considered although c lies in the plane of the [110] plates. Samples: two growth routes are a strength; no chemical analysis, sample counts or data statement.

## 8. What would settle the open questions

1. D2 integrated area against time at 295 K and below, starting minutes after quench, with the H2-treated counterpart searched near 3070 cm−1. (No Critical findings; this and item 2 address the most consequential Major ones.)
2. Uniaxial-stress dichroism and a donor or free-carrier signature correlated with D2.
3. Anharmonic frequencies and binding energies for Hi, VGe–nH and likely impurity–H complexes.
4. SIMS or GDMS on each crystal type against H1 intensity.
5. A table of integrated intensities, sample counts and the calibration and geometry factor used.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: substantial unintentional hydrogen in as-grown crystals | established |
| B-07: H1 involves an intrinsic point defect | established in part |
| B-08: H1 linked to VGe | established in part |
| C-03: monohydrogen complexes | established |
| C-06: dipoles in the a–b plane | established |
| D-03: D2 decays and D is retrapped | established |
| D-09: D2 is isolated Di | established in part |
| E-07: missing Hi explained by isotope effect on barrier | established in part |

"Established in part" for B-08, D-09 and E-07 means only the weaker statement in each block stands: a candidate or a possible contribution.

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | r-GeO2 exhibits a remarkably high isotropic carrier mobility | 1 | Contradicted | Minor | High |
| A-02 | recent density functional theory (DFT) investigations have predicted that… | 1 | Partially Supported | Minor | High |
| A-03 | Early DFT calculations suggested negative-U behavior, positioning the (+/−)… | 1 | Cannot Evaluate | Minor | Medium |
| A-04 | These results provide the first experimental footprint of hydrogen… | 2 | Contradicted | Minor | Medium |
| A-05 | The samples investigated in this study were prepared from… | 1 | Contradicted | Minor | High |
| B-01 | In as-grown crystals, a dominant O–H local vibrational mode… | 2 | Supported | — | High |
| B-02 | hydrogenation introduces additional O–H absorption signatures while causing a… | 1 | Contradicted | Minor | High |
| B-03 | (Li/Mo) samples exhibit a characteristic absorption feature at 3154… | 1 | Supported | — | Medium |
| B-04 | Following hydrogenation, [H1] increases to approximately 5×1017–3×1018 cm−3, whereas… | 2 | Partially Supported | Minor | Medium |
| B-05 | We therefore rule out carbon as a constituent of… | 2 | Unsupported | Minor | Medium |
| B-06 | this scenario is unlikely given that H1 emerges as… | 2 | Partially Supported | Minor | Medium |
| B-07 | Its universal presence across distinct flux systems and doping… | 2 | Partially Supported | Major | Medium |
| B-08 | Unintentional hydrogen incorporation is dominated by a 3200 cm−1… | 2 | Partially Supported | Major | High |
| B-09 | a germanium vacancy (VGe), which is predicted to be… | 1 | Partially Supported | Minor | Medium |
| B-10 | the dominant H1 (D1) peak and its weak 3191… | 2 | Supported | — | High |
| C-01 | These modes are downshifted relative to their O–H counterparts… | 1 | Supported | — | High |
| C-02 | in close agreement with the harmonic isotopic frequency ratio… | 1 | Contradicted | Minor | High |
| C-03 | Thermal treatments in H2, D2, and mixed H2/D2 atmospheres… | 2 | Supported | — | Medium |
| C-04 | the expected O–H counterpart should appear near 3070 cm−1… | 2 | Supported | — | High |
| C-05 | our experimental findings strongly support the third scenario | 2 | Partially Supported | Minor | Medium |
| C-06 | Polarization-dependent measurements establish that all observed O–H and O–D… | 2 | Supported | — | High |
| C-07 | All observed vibrational features shift monotonically toward lower frequencies… | 2 | Cannot Evaluate | Minor | Medium |
| C-08 | no evidence for such polaronic charge-state transitions or associated… | 1 | Supported | — | High |
| C-09 | the observed O–H and O–D vibrational features stem from… | 2 | Partially Supported | Minor | Medium |
| D-01 | The O–D features remain below the detection limit after… | 1 | Supported | — | High |
| D-02 | confirming that the observed features represent true bulk defects… | 1 | Partially Supported | Minor | High |
| D-03 | Annealing studies demonstrate that a defect featuring an O–D… | 2 | Supported | — | High |
| D-04 | H2 undergoes rapid out-diffusion even at room temperature | 2 | Contradicted | Minor | High |
| D-05 | the slightly more stable D2 complex remains trapped in… | 2 | Unsupported | Major | High |
| D-06 | a small fraction of the D2 feature recovers, reaching… | 1 | Supported | — | High |
| D-07 | Further temperature increases induce a continuous decrease in all… | 1 | Supported | — | High |
| D-08 | In SnO2, isolated Hi ... is absent in as-grown… | 1 | Cannot Evaluate | Minor | Medium |
| D-09 | this center is assigned to isolated interstitial deuterium, Di | 2 | Partially Supported | Major | Medium |
| D-10 | the vibrational frequency of the D2 line (2300 cm−1)… | 2 | Unsupported | Minor | Medium |
| E-01 | The diffusion barrier is found to be 0.62 eV | 2 | Supported | — | Medium |
| E-02 | giving corrected barriers of 0.47 eV and 0.51 eV… | 2 | Supported | — | High |
| E-03 | The calculated O–D stretching frequency of 2332 cm−1 agrees… | 2 | Partially Supported | Minor | Medium |
| E-04 | corresponding to room-temperature diffusion distances of approximately 5.1 µm… | 2 | Supported | — | High |
| E-05 | The calculations, however, qualitatively support the conclusions that H… | 2 | Contradicted | Major | High |
| E-06 | the annealing behavior of interstitial hydrogen in our GeO2… | 2 | Supported | — | Medium |
| E-07 | The absence of its hydrogen counterpart, Hi, is explained… | 2 | Partially Supported | Major | High |
| E-08 | The diffusion barrier is found to be 0.62 eV,… | 1 | Supported | — | Medium |
| F-01 | All nominally undoped, Al-doped, and (Al,Ga)-codoped r-GeO2 single crystals… | 1 | Unsupported | Minor | Medium |
| F-02 | Sb-doped r-GeO2 crystals exhibit very high free-electron concentrations,2 demonstrating… | 1 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | S. Chae, J. Lee, K. A. Mengle, J. T. Heron, E. Kioupakis, Rutile GeO2: An ultrawide-band-gap semiconductor with ambipolar doping, Appl. Phys. Lett. 114, 102104 (2019) | full_text | confirmed |
| C-002 | K. Bushick, K. A. Mengle, S. Chae, E. Kioupakis, Electron and hole mobility of rutile GeO2 from first principles, Appl. Phys. Lett. 117, 182104 (2020) | full_text | confirmed |
| C-003 | S.-M. Thomas, M. Koch-Müller, P. Reichart, D. Rhede, R. Thomas, R. Wirth, S. Matsyuk, IR calibrations for water determination in olivine, r-GeO2, and SiO2 polymorphs, Phys. Chem. Miner. 36, 489-509 (2009) | abstract | confirmed |
| C-004 | F. Herklotz, E. V. Lavrov, V. V. Melnikov, Z. Galazka, V. F. Agekyan, Comprehensive study of the interstitial hydrogen donor in SnO2, Phys. Rev. B 108, 205204 (2023) | abstract | confirmed |
| C-005 | F. Herklotz, I. Chaplygin, E. V. Lavrov, V. V. Melnikov, Z. Galazka, L. Vines, Transition metal-hydrogen complexes in SnO2, Phys. Rev. B 111, 195208 (2025) | abstract | unverified |
| C-006 | F. Bekisli, M. Stavola, W. B. Fowler, L. Boatner, E. Spahr, G. Lupke, Hydrogen impurities and shallow donors in SnO2 studied by infrared spectroscopy, Phys. Rev. B 84, 035213 (2011) | abstract | confirmed |
| C-007 | A. J. Hupfer, E. V. Monakhov, B. G. Svensson, I. Chaplygin, E. V. Lavrov, Hydrogen motion in rutile TiO2, Sci. Rep. 7, 17065 (2017) | full_text | confirmed |
| C-008 | H. Li, J. Robertson, Behaviour of hydrogen in wide band gap oxides, J. Appl. Phys. 115, 203708 (2014) | abstract | confirmed |
| C-009 | R. S. Katiyar, P. Dawson, M. M. Hargreave, G. R. Wilkinson, Dynamics of the rutile structure. III. Lattice dynamics, infrared and Raman spectra of SnO2, J. Phys. C 4, 2421 (1971) | abstract | confirmed |
| C-010 | J. B. Bates, R. A. Perkins, Infrared spectral properties of hydrogen, deuterium, and tritium in TiO2, Phys. Rev. B 16, 3713 (1977) | abstract | confirmed |
| C-011 | Z. Galazka et al., Bulk single crystals and physical properties of rutile GeO2 for high-power electronics and deep-ultraviolet optoelectronics, Phys. Status Solidi B 262 (2025) | abstract | confirmed |
| C-012 | C. A. Niedermeier, K. Ide, T. Katase, H. Hosono, T. Kamiya, Shallow valence band of rutile GeO2 and p-type doping, J. Phys. Chem. C 124, 25721 (2020) | abstract | confirmed |
| C-013 | S. Chae et al., Toward the predictive discovery of ambipolarly dopable ultra-wide-band-gap semiconductors: The case of rutile GeO2, Appl. Phys. Lett. 118, 260501 (2021) | abstract | confirmed |
| C-014 | F. Herklotz, E. V. Lavrov, J. Weber, Infrared absorption of the hydrogen donor in rutile TiO2, Phys. Rev. B 83, 235202 (2011) | abstract | confirmed |

## Appendix C: Limits of this review

- Full texts not reached: references 25, 38, 39, 42, 46, 47 (no open copy listed by OpenAlex or found by arXiv title search for 25, 38, 39, 42; publisher pages not opened). References 2 and 8 (Niedermeier) were judged from abstracts; the open copy listed for 2 was not fetched.
- Thomas et al. (2009) was seen only as title and a search-engine summary of the abstract; the publisher page returned 503 and the gfzpublic copy was blocked by this session's network settings. A-04 rests on it.
- References 7 and 3 were read as preprints (reference 3 as arXiv v2, whose values match the published abstract; v1 differs). Reference 45 was read in full at PubMed Central.
- The SnO2 cross-section values used on p. 3 were not checked against references 38 and 39; all concentrations here inherit them, and reference 39 is marked unverified. The 0.59 eV the paper quotes from reference 38 differs from the "around 0.57 eV" of its abstract; the full text was not read.
- Figure values were digitized from the PDF's vector curves; areas carry roughly ±5–10 % from baseline choice.
- No raw data, supplementary material or code exists to check. The O–H temperature data and the O–H region of the Fig. 6 treatment are "not shown".
- The capture and f(H) = f(D)^6 estimates are this review's own, with stated assumptions.
