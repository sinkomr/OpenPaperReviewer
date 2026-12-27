# Review of "Crystal Field-Phonon Coupling in ErFeO3 Single Crystal Via Inelastic Neutron Scattering"

| | |
|---|---|
| Paper | arXiv:2610.23015, v1 |
| Notices on the paper | none found on the arXiv abstract page (checked 2026-12-23) |
| Review | standard; 2026-12-23 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: high |
| Tool | Claude Code 2.1.357 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports triple-axis neutron scans of one ErFeO3 crystal at 300, 650 and 750 K along a transverse and a longitudinal path from (2, 0, 4), and concludes that Er3+ crystal-field (CF) excitations are strongly coupled to acoustic phonons. The data show real changes: an excitation at 11–13 meV moves down and, on the transverse path, narrows at high temperature, and a 5.3 meV peak disappears there. They do not show that coupling causes these changes. The central argument, that CF peaks survive or grow although thermal population should strongly suppress them, does not hold. Depopulation reduces these transitions only to about 0.7 of their 300 K strength, and the paper's own Fig. 2b shows the high-temperature intensities at or below that level, and lower than at 300 K at every q from 0.3 to 0.5 on the transverse path; on the longitudinal path the areas scatter about their 300 K values with no significant excess. No anticrossing, branch repulsion or intensity transfer is shown, and ordinary causes, including excited-state CF transitions and the loss of Fe magnetic order below 650 K, are not examined.

**In plain language.** The authors fired neutrons at a magnetic oxide and watched how its electrons and atomic vibrations respond. Some signals change when the crystal is heated. The paper says this is because the two motions mix strongly. The measurements do not yet show that, and simpler explanations have not been ruled out.

## 2. What the paper establishes

- Two excitations near 5.3 and 12–13 meV are present at 300 K with weak momentum dependence, together with an acoustic phonon on the transverse path that disperses from 3.3 to 9.75 meV (C-01, C-02, E-02). The values agree broadly with earlier work (A-10).
- The spectra change with temperature and momentum (F-01). The fitted high-temperature peak near 11–12 meV is narrower than the 300 K peak at q = 0.4–0.5 on the transverse path (D-05).
- The transverse phonon intensity rises on heating, as the Bose factor requires (D-02).
- On the longitudinal path the high-temperature energy of the upper feature falls from 12.0–12.3 to 10.9–11.05 meV between q = 0.3 and 0.5, while at 300 K it stays at 12.5–12.9 meV (E-08; the observation, not its explanation).
- DFT phonon intensity maps show where one-phonon intensity should weaken with q (E-10), and the calculation puts acoustic branches in the energy range of the CF levels (B-03, F-08 in part).
- Methods done well: two symmetry-distinct paths, three temperatures with a common monitor normalisation, a single crystal, and fitted curves drawn over the data with error bars on most parameters (B-01, B-02).

## 3. Main problems

### 3.1 Critical

#### I-1: Thermal depopulation and the intensity argument (D-01, D-06, F-05, F-06; also D-09, D-03)

The paper argues that thermal population "strongly" suppresses CF transitions, so that visible or enhanced peaks must be fed by phonons. Using the Er3+ doublets reported for ErFeO3 (0, 5.79, 13.43, 20.47, 25.64, 49.38, 76.00, 131.31 meV; [C-015]), the ground-doublet population is 0.29, 0.21 and 0.20 at 300, 650 and 750 K. Relative to low temperature that is a large loss. Relative to the 300 K scans, which is the comparison the argument needs, ground-state transitions keep 0.72 and 0.68 of their weight (assumption: levels fixed; a Debye–Waller factor would lower the expectation to about 0.6). Even equal population of all eight doublets would leave about 0.43.

Fig. 2b gives, for the second excitation at q = 0.3, 0.4, 0.5: 2350, 2500, 2380 counts (300 K); 1170, 1455, 1540 (650 K); 640, 1290, 1550 (750 K). The high-temperature areas are 0.27–0.65 of the 300 K areas. So on the transverse path, where pp. 5–6 report the effect, the peak is neither more intense (D-06, F-06) nor re-emerging against depopulation (F-05). It is taller in places because it is narrower. The text's "enhanced peak intensity" could mean peak height, but the Fig. 2 caption calls the plotted areas "peak intensities". On the longitudinal path (Fig. 4b) the areas summed over q = 0.3–0.5 are 0.86 ± 0.21 (650 K) and 0.96 ± 0.21 (750 K) of the 300 K sum: no significant enhancement. There is then no gain for "intensity borrowing" to explain, and no phonon loss is plotted (D-09). The complete loss of the first excitation cannot be depopulation either, since both start from the same state (D-03).

*What would resolve it:* a population-weighted CF spectrum at the three temperatures, compared with fitted areas, including phonon areas.

#### I-2: No signature that identifies hybridisation (D-07, D-08, D-10, D-11, F-02, F-09, F-10; also C-05)

Coupling between a CF level and a phonon is normally demonstrated by an anticrossing, a bound state or a model that reproduces the spectra [C-012] [C-008].

- No repulsion or gap appears in Fig. 2a. The transverse acoustic branch is smooth and stays below the upper CF level. Where it crosses the lower level (q between 0.1 and 0.2) a single peak is reported. The text's "observed branch repulsion", in a conditionally worded sentence, has no counterpart in the figures (D-10).
- At 300 K the upper level shifts down by about 0.6 meV at q = 0.4–0.5. Repulsion from a phonon below it would push it up (C-05).
- The "phonon-like dispersion" is a rise of about 0.4 meV between q = 0.4 and 0.5, about 1.5 to 2 standard errors. A constant energy is not excluded (D-08).
- The q dependence of areas and widths cannot come from population, but it is at most about two standard errors, and overlapping branches, excited-state transitions and background are not excluded (D-07).

The conclusions of strong coupling (D-11, F-02, F-09) and their extension to orthoferrites in general (F-10) therefore go beyond the data. Coupling may well be present; it has not been shown.

*What would resolve it:* dense scans or an intensity map across the crossing of the phonon with the 5.3 meV level, and the same q points in a small-|Q| zone, compared with a coupled CF–phonon calculation.

#### I-3: Longitudinal mode assignments (E-08; also E-01, E-09, E-05)

The q = 0.1 peak assigned to the longitudinal acoustic phonon (3.7 meV; about 3.0 meV at 650/750 K) implies a velocity of about 2.2–2.8 km/s, below the transverse value of about 3.5 km/s from the same crystal, and about half the DFT value. A second assignment of a 10 meV peak at q = 0.2 to the same branch is incompatible with it: a sine-like acoustic branch cannot more than double between q = 0.1 and 0.2. The coupling argument for the upper level rests on its fall from about 12 to 11 meV resembling a DFT branch that falls from 11 to 9 meV (E-08). Other calculated branches lie in the same window. For the lower level there are only two high-temperature energies and no intensities (E-09). The fall of the upper level itself is resolved (about 3 standard errors) and is the paper's most persuasive observation; what it lacks is a test that separates a dispersing CF level from a blend with lattice intensity. The velocity argument uses lattice constants from general knowledge and no measured elastic constants, so its confidence is Medium.

*What would resolve it:* elastic constants or a resolution-convoluted phonon simulation, and the same path at small |Q|.

#### I-4: Temperature trend and the magnetic transition (F-04; also A-07)

The paper gives Fe ordering "below approximately 670 K". A recent neutron study states 620 K [C-016]; the commonly tabulated value is near 635 K (recollection, not checked). Both 650 and 750 K are then paramagnetic, so the 300 K to 650 K comparison also removes the Fe exchange field on Er3+. No measure of coupling strength is defined, the body argues no suppression of coupling at 750 K, and the differences between 650 and 750 K do not go one way (longitudinal areas are higher at 750 K at q = 0.4 and lower at q = 0.5).

*What would resolve it:* magnetic characterisation of this crystal and a temperature series through the transition, with a defined coupling observable.

### 3.2 Major

#### I-5: The 7 meV peak and excited-state transitions (E-06)

The peak near 7 meV at q = 0.3 is read as the first CF level shifted upward. The difference between the first two excited levels is 12.5 − 5.3 = 7.2 meV with the paper's numbers, an earlier ErFeO3 study observed such a transition near 7.5 meV growing on heating [C-015], and at 650–750 K the initial level holds about 0.9 of the ground-level population. This explanation is not considered. A low-|Q| scan would test it.

#### I-6: DFT does not support the interpretation as stated (F-08)

Calculated and measured acoustic energies differ by 50–90% at q = 0.1–0.2 at 300 K (transverse 5.35 against 3.3 and 8.7 against 5.8 meV; longitudinal 6.95 against 3.7 meV, and more than twice the 3.0 meV found at high temperature), agreeing only near the transverse zone edge. The calculation contains no CF–phonon interaction. It shows that energies overlap, not that the modes couple.

#### I-7: Abstract and conclusion broader than the results (F-03, F-07)

A shift of the upper level is seen; renormalisation of the lower level is not. Narrowing is seen on the transverse path only: longitudinal widths at 650/750 K (about 2.9–5.3 meV, Fig. 4c) are not smaller than at 300 K (2.85–3.8 meV).

## 4. Minor and cosmetic points

- The Er3+ ground multiplet is 4I15/2, not 7I15/2 (A-08). The Fe ordering temperature is given as about 670 K, against 620 K in a recent study (A-07).
- At 300 K the upper level moves down, the opposite of repulsion from the TA phonon below it, so the suggested interaction there is not supported (C-05).
- The loss of the 5.5 meV peak is attributed to temperature, but depopulation is only about 30% (D-03).
- The 10 meV peak at q = 0.2 is assigned to the same longitudinal branch as the 3.7 meV peak at q = 0.1, which is inconsistent (E-05).
- References 9 and 10 report magnetometry and chemical-pressure trends, not CF–phonon modes; reference 8 covers those compounds (A-06). Reference 3 could not be opened (A-04).
- Reference 14, as a preprint, tabulates 5.79 and 13.43 meV at low temperature, not 5.5 and 12.5 meV (A-10).
- The 300 K softening starts at q = 0.4, not 0.3, and reaches 12.0, not 11.8 meV (C-03); the 300 K narrowing is one point (C-04).
- The high-temperature peak sits at 11.0–11.55 meV, not "near 11.8" (D-04). The 750 K values are 11.1 and 10.9 meV, not 11.4 (E-07).
- The high-temperature longitudinal q = 0.1 peak is near 3.0, not 3.7 meV (E-04). CF1 intensities and widths are not shown longitudinally (E-03).
- The fit model and background are unstated, and several high-temperature fits miss the background (B-02).
- Fig. 1b lists q = 0.2 at 650 K but shows no such data. The legends of Figs. 4b and 4c assign the 650 and 750 K symbols oppositely. The open square in Fig. 2b is unexplained. "Antimagnetic" (p. 3), "transversion" (heading III A), "650k" (Fig. 1 caption) and a stray superscript "2" (p. 5) need correction.

## 6. References

Deep-dives: reference 8 supports its use and also covers the two compounds attributed to references 9 and 10, which do not support theirs (abstracts). Reference 14 supports its use in part (preprint read). Reference 16 supports its use. Reference 12 supports its use and served as the standard for a demonstration of hybridisation. Reference 3 was not reached. Two sources not cited by the paper bear directly on it: an ErFeO3 study giving the CF level scheme and an excited-state transition (arXiv:2109.07667), and a time-of-flight study giving T_N = 620 K (arXiv:2604.27857). Both are preprints as read.

## 7. Methods

- Measurement: a sound design; final energy, resolution and spurion checks are not stated.
- Fitting: curves and parameters are shown; line shape, background, peak count and exclusions are not.
- Magnetic against lattice scattering: not separated; one zone only and no CF calculation at temperature.
- DFT: inputs incomplete and disagreement with data not discussed; the intensity maps are useful.
- Temperature: the magnetic transition between 300 and 650 K is not considered.
- Uncertainty: error bars are plotted without a stated origin; several claimed changes are 1.5–2 standard errors.
- Availability: no data or code statement.

## 8. What would settle the open questions

The first three form the smallest set that would resolve the Critical findings.

1. A population-weighted CF calculation at 300, 650 and 750 K (including excited-state transitions) compared with fitted areas, energies and widths. Uses existing data.
2. The same q points at a small-|Q| zone (magnetic signal dominant) and at 650 K: tests whether dispersion, the 7 meV peak and the narrowing persist without strong phonons.
3. Dense scans across the phonon–5.3 meV crossing and along both paths, fitted with a coupled-mode model against a no-coupling model.
4. Resolution-convoluted one-phonon simulations from validated force constants, to check the longitudinal assignments.
5. A temperature series through T_N on the same crystal.
6. A table of all fit parameters, the background model, and deposited raw scans.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| F-01: spectra change in energy, weight and width | established |
| F-02: the changes are caused by CF–phonon coupling | not established |
| F-03: both CF excitations renormalised along both directions | established in part |
| F-04: coupling grows to 650 K, falls slightly at 750 K | not established |
| F-05: thermally weakened peaks re-emerge | contradicted |
| F-06: intensity enhancement as a hybridisation signature | contradicted |
| F-07: narrowing and dispersion on both paths | established in part |
| F-08: DFT supports the interpretation | established in part |
| F-09: compelling evidence for strong coupling | not established |
| F-10: orthoferrite CF levels couple strongly to acoustic phonons | not established |
| D-11: strong CF2–TA hybridisation | not established |
| E-08: CF2 remains coupled to the LA phonon | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | CF energy scale | 1 | Supported | — | Medium |
| A-02 | CeAl2 history | 1 | Supported | — | Medium |
| A-03 | YbPO4 and NdBa2Cu3O7 | 1 | Supported | — | Medium |
| A-04 | CeCu2 softening | 1 | Cannot Evaluate | Minor | Low |
| A-05 | vibronic states in other rare-earth compounds | 1 | Supported | — | High |
| A-06 | references 9 and 10 | 1 | Unsupported | Minor | Medium |
| A-07 | Fe ordering temperature | 1 | Contradicted | Minor | Medium |
| A-08 | Er3+ ground multiplet | 1 | Contradicted | Cosmetic | High |
| A-09 | Er ordering and spin reorientation | 1 | Supported | — | High |
| A-10 | CF1 and CF2 energies from earlier work | 1 | Partially Supported | Minor | Medium |
| B-01 | crystal growth and check | 1 | Supported | — | Medium |
| B-02 | resolution-convoluted fitting | 1 | Partially Supported | Minor | Medium |
| B-03 | phonon calculation | 1 | Supported | — | Medium |
| C-01 | TA assignment | 1 | Supported | — | High |
| C-02 | two further peaks | 1 | Supported | — | High |
| C-03 | softening of CF2 | 2 | Partially Supported | Minor | High |
| C-04 | narrowing at 300 K | 2 | Partially Supported | Minor | Medium |
| C-05 | interaction with the TA branch at 300 K | 2 | Unsupported | Minor | Medium |
| D-01 | thermal suppression | 1 | Partially Supported | Critical | Medium |
| D-02 | TA intensity rises | 1 | Supported | — | High |
| D-03 | loss of CF1 | 2 | Unsupported | Minor | High |
| D-04 | peak near 11.8 meV | 1 | Partially Supported | Minor | High |
| D-05 | sharper peak | 2 | Supported | — | Medium |
| D-06 | more intense than at 300 K | 3 | Contradicted | Critical | High |
| D-07 | momentum dependence implies coupling | 2 | Unsupported | Major | Medium |
| D-08 | phonon-like dispersion | 2 | Unsupported | Major | High |
| D-09 | intensity borrowing and lifetime | 2 | Unsupported | Major | High |
| D-10 | branch repulsion observed | 3 | Contradicted | Major | Medium |
| D-11 | strong CF2–TA hybridisation | 2 | Unsupported | Critical | High |
| E-01 | LA phonon at 3.7 meV | 2 | Unsupported | Major | Medium |
| E-02 | two CF peaks at 300 K | 1 | Supported | — | High |
| E-03 | no anomalies at 300 K | 1 | Partially Supported | Minor | High |
| E-04 | q = 0.1 at high T | 1 | Partially Supported | Minor | High |
| E-05 | 10 meV peak as the LA phonon | 2 | Unsupported | Minor | Medium |
| E-06 | CF1 shifts to 7 meV | 3 | Unsupported | Major | Medium |
| E-07 | 11.4 meV at 750 K | 1 | Contradicted | Minor | Medium |
| E-08 | CF2 coupled to the LA phonon | 2 | Unsupported | Critical | Medium |
| E-09 | CF1 coupled to the LA phonon | 2 | Unsupported | Major | High |
| E-10 | calculated LA intensity falls with q | 1 | Supported | — | Medium |
| F-01 | the spectra change | 2 | Supported | — | High |
| F-02 | the changes are caused by CF–phonon coupling | 2 | Unsupported | Critical | High |
| F-03 | both CF excitations renormalised, both directions | 2 | Partially Supported | Major | High |
| F-04 | temperature trend of the coupling | 2 | Unsupported | Critical | High |
| F-05 | weakened peaks re-emerge | 3 | Contradicted | Critical | Medium |
| F-06 | intensity enhancement | 2 | Contradicted | Critical | Medium |
| F-07 | narrowing and dispersion on both polarisations | 2 | Partially Supported | Major | High |
| F-08 | DFT support | 1 | Partially Supported | Major | High |
| F-09 | compelling evidence for strong coupling | 2 | Unsupported | Critical | High |
| F-10 | orthoferrites in general | 2 | Unsupported | Critical | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Loewenhaupt et al. 1979, CeAl2 | abstract | confirmed |
| C-002 | Thalmeier and Fulde 1982 | abstract | confirmed |
| C-003 | Becker et al. 1992, YbPO4 | abstract | confirmed |
| C-004 | Loong et al. 1999, YbPO4 | abstract | confirmed |
| C-005 | Heyen et al. 1991 | abstract | confirmed |
| C-006 | Ruf et al. 1992 | abstract | confirmed |
| C-007 | Witte et al. 2002, CeCu2 | metadata | unverified |
| C-008 | Gaudet et al. 2018 | full text (preprint) | confirmed |
| C-009 | Matsuhira et al. 2000 | abstract | confirmed |
| C-010 | Zhou et al. 2012 | abstract | confirmed |
| C-011 | Sethi et al. 2019 | abstract | confirmed |
| C-012 | Čermák et al. 2019 | full text | corrected |
| C-013 | Ye et al. 2021 | abstract | confirmed |
| C-014 | Deng 2026 (preprint arXiv:2505.04976) | full text | confirmed |
| C-015 | O'Brien et al., arXiv:2109.07667 | full text | confirmed |
| C-016 | Bhosale et al., arXiv:2604.27857 | full text | confirmed |
| C-017 | Deng and McIntyre, arXiv:2506.18216 | abstract | corrected |

## Appendix C: Limits of this review

- Values were read from the figure images (native 190–220 ppi): about ±0.1 meV and ±100 counts. No raw data or fit tables are available.
- References 1, 2, 4–7, 9–11 and 13 were read as abstracts only, and reference 16 as abstract and passages of its preprint; reference 3 was not reached (record confirmed, no abstract available, publisher site blocked). The published version of reference 14 was not opened. References 17, 18, 20, 21, 23 and 24 were not checked.
- The Er3+ level scheme comes from a low-temperature model in a preprint; levels at 650–750 K may differ. The depopulation conclusion holds for any levels near these, because even equal population leaves about 0.43 of the 300 K ground-state weight.
- Lattice constants used for |q|, angles and velocities are from general knowledge.
- Standard texts on triple-axis practice were not opened; checklist items P-20, P-22 and P-24 are unverified judgement.
- No supplementary material was referred to or supplied.
