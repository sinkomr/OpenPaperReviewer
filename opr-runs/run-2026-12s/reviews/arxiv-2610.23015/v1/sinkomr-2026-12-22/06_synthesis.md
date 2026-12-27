# Review of "Crystal Field-Phonon Coupling in ErFeO3 Single Crystal Via Inelastic Neutron Scattering"

| | |
|---|---|
| Paper | arXiv:2610.23015v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports triple-axis neutron scans on an ErFeO3 crystal along a transverse and a longitudinal line from (2,0,4) at 300, 650 and 750 K, and concludes that Er3+ crystal-field (CF) excitations couple strongly to acoustic phonons. The measurements show a clear transverse acoustic phonon, weak features near the known CF energies, and a shift of about 1 meV of the upper feature between 300 K and high temperature. They do not establish coupling. The single most important reason is that no anticrossing, coupling constant or uncoupled model is shown, and the offered signatures are only partly in the paper's own fitted values: the fitted intensity of the upper peak on the transverse line is lower, not higher, at high temperature; widths do not narrow consistently on the longitudinal line; and the slope likened to the phonon's rests on two points. Relative to 300 K, the thermal weakening that would make the surviving peaks remarkable is only about 30%.

**In plain language.** The study looks for energy levels of erbium atoms mixing with vibrations of the crystal. The neutron data are a reasonable start and show some changes with temperature. They do not show that the two are mixing: ordinary heating effects and the way the peaks were fitted could produce what is seen.

## 2. What the paper establishes

- A strong transverse acoustic phonon disperses from about 3.3 to 9.8 meV along (2+q,0,4-q), with intensity that grows on heating about as the Bose factor predicts (B-01, B-16).
- At 300 K, weakly dispersing features sit at 5.0-5.35 and 12.0-12.9 meV, consistent with known Er3+ CF levels (B-02), and on the longitudinal line their energies show no anomaly (C-02, C-10).
- The upper feature is still visible at 650 and 750 K (B-08, at somewhat lower energies than quoted). Its fitted energy is about 1 meV below the 300 K value on both lines (narrower form of E-01, E-05).
- On the transverse line at q = 0.3-0.5 it is clearly narrower at high temperature (B-09) and taller, though not larger in fitted intensity (B-10; narrower form of E-02, E-04).
- The instrument configuration and the functional, U values, cutoff and k mesh of the phonon calculation are stated (A-07, D-01). Constant-Q scans at three temperatures with resolution-convoluted fitting (A-08) are a suitable way to approach the question.

## 3. Main problems

### 3.1 Critical

#### I-1: Hybridization is not demonstrated (B-14, E-06; also B-05, B-11)

No mode repulsion, split level or coupling constant is shown, and no model of the uncoupled excitations is compared with the data. The transverse phonon has the same energy at 300 and 750 K within 0.25 meV, so no renormalization of the phonon is seen. The branches stay at least about 1.6 meV apart where coupling is claimed. Where the phonon does cross the lower CF level (q near 0.2, 5.75 meV) one peak is seen and it is not analysed. The paragraph describing an avoided crossing is conditional ("If the observed branches exhibit..."). The difference between small and large q is not a population effect, but it rests on fits with large errors at q = 0.1-0.2. Resolution: a fine q grid through the crossing with adequate resolution, a coupled-mode fit with a coupling constant and its uncertainty, and the same scans at a second momentum.

#### I-2: The thermal and intensity argument does not hold (E-03, E-07; B-06, B-10)

The paper argues that CF peaks should be strongly suppressed at 650-750 K, so their survival and enhancement show borrowing of phonon weight. With the Er3+ level scheme of the cited CF work [C-001, C-002] the ground-doublet population is 0.292, 0.209 and 0.199 at 300, 650 and 750 K. The suppression is strong relative to low temperature, but relative to 300 K ground-state transitions keep about 70% of their intensity (less a Debye-Waller factor not estimated here). The fitted intensity of the 11-12 meV peak at q = 0.3-0.5 is 0.28-0.65 of its 300 K value (Fig. 2b): no more than that expectation within errors. Only the peak height rises, because the width falls. The phonon gains intensity as the Bose factor predicts, so it shows no loss. Resolution: integrated intensities of both modes, corrected for population, on one scale.

#### I-3: The calculation does not support coupling (D-02; also C-01, C-04, C-07)

The DFT phonon calculation contains no CF-phonon interaction. The overlap of phonon and CF energies that it shows is needed for coupling but holds equally without it. Its acoustic energies are above the measured ones by up to 3 meV at q = 0.1-0.3 (Fig. 2a). Longitudinally it gives 6.9 meV at q = 0.1, where a peak at 3.75 meV (3.0-3.2 meV in the high-temperature scans) is called the LA phonon; the transverse mismatch is of similar proportion, so the assignment is plausible but untested. The later LA assignment at 10 meV and the statement that the CF dispersion "closely resembles" the LA branch (offsets of 0.7-2 meV) use the same calculation. Resolution: a resolution-convoluted comparison of calculated and measured intensity, a scan at a second longitudinal zone, and a coupled model.

#### I-4: The claim of coupling to an unobserved LA phonon (C-08; also D-04)

A CF peak that persists to q = 0.5 at high temperature is what an isolated CF level does, given I-2. Its fitted energy does fall by about 1.1 meV from q = 0.3 to 0.5 at high temperature but not at 300 K; this is worth following up, but another calculated branch (Fig. 5b shows intensity near 12.5-13.5 meV at negative q), excited-state transitions and the background are not excluded. Resolution: the momentum dependence of the 11 meV intensity at a second, smaller |Q|.

### 3.2 Major

#### I-5: The stated signatures are only partly seen (E-02, E-04, E-05)

The downward temperature shift is seen on both lines and the narrowing on the transverse line. Fitted intensity on the transverse line falls. On the longitudinal line the widths at 650 and 750 K (2.85-5.3 meV) are not consistently smaller than at 300 K (3.15-3.8 meV at q = 0.2-0.5), and intensities scatter both ways (Fig. 4b, c). No coupling measure is plotted against temperature, and 650 and 750 K agree within errors. The colour legend of Fig. 4c is reversed relative to Fig. 4b, which does not change this. Resolution: state the signatures line by line from the fitted values.

#### I-6: Size of the energy shifts and the CF dispersion (E-01, B-12, B-13)

At high temperature the only rise that follows the phonon is between q = 0.4 and 0.5: about 0.4 meV, near twice the fit error, at about half the phonon's rate. A renormalization of the first CF level is not shown: it is not fitted on the transverse line at high temperature and on the longitudinal line changes only in one feature (I-7). At 300 K the softening of the upper peak starts at q = 0.4, not 0.3 (B-03, minor).

#### I-7: The first CF level at high temperature (C-05; also B-07)

The paper reads a feature near 7 meV as the first level shifted upward. It coincides with the transition between the first and second excited levels, tentatively reported on heating ErFeO3 near 7.5 meV [C-002]; with this paper's energies it is 7.2 meV. The disappearance of the first peak on the transverse line is attributed to thermal effects, which the population estimate does not explain (B-07, minor). Resolution: follow the intensity with temperature and momentum.

## 4. Minor and cosmetic points

- A-08 (supported, with a caveat): background, line shape and constraints are not given; in Fig. 1c, and at q = 0.4 in Fig. 1b, the data lie above the curves from about 2 to 7 meV and below them from 14 to 18 meV, which may affect widths and intensities of the weak broad peaks. State one model, include a 5 meV component and show residuals.
- B-03: the 300 K softening starts at q = 0.4 and reaches 12.05, not 11.8 meV.
- B-07: depopulation does not explain the missing 5.5 meV peak on the transverse line.
- C-04: the 10 meV LA assignment is a weak test and Fig. 4a labels it a CF peak.
- D-04: the CF assignment of the 11 meV peak is plausible; other calculated branches are not excluded.
- A-02 (cosmetic): the Er3+ ground term is 4I15/2, printed as 7I15/2.
- A-03: one opened preprint gives Fe order below 640 K, against "approximately 670 K"; both high temperatures would then be paramagnetic.
- A-01: the reference for the CF scheme is a model study; the measurement is in earlier work.
- A-06: references [9] and [10] are magnetic studies; [8] alone covers the three spin ices.
- B-04: no significant narrowing at 300 K.
- B-08, C-06: quoted energies (11.8, 11.4 meV) differ from the plotted fits.
- B-15: the 650 K, q = 0.2 transverse scan is missing from Fig. 1b.
- C-03: the low peak at q = 0.1 is near 3.1 meV at high temperature, not 3.7.
- C-09: the proposed merging of the first CF level with the LA mode rests on unsettled assignments.
- Also: Fig. 5b's axis reads (2+q,0,4+2q) while scans are at (2-q,0,4-2q); the 650 K transverse phonon at q = 0.1 sits about 1 meV above the 300 and 750 K values (B-16); "antimagnetic" (p. 3); a bare "2" after "linewidth" (p. 5).

## 6. References

[14] supports the CF scheme in part [C-001]. [8] supports the spin-ice statement; [9] and [10] could not be judged beyond their abstracts, which concern other things [C-006, C-007]. The abstracts of [1] and [2] support the CeAl2 history. [16] supports the use of the fitting software. Other references were checked as records only. Relevant uncited work: a Raman report of optical-phonon coupling to Er3+ CF levels in ErFeO3 [C-004], an INS study giving the excited-state transition [C-002], and a recent INS CF scheme [C-003].

## 7. Methods

Sound: a suitable instrument and scan geometry, a well-resolved transverse phonon, three temperatures, stated main DFT settings. Gaps: fit model, resolution and background not described; no control momentum or uncoupled model; no population correction; DFT settings (supercell, magnetic state, 4f treatment) not stated and agreement with data limited; several figure and label inconsistencies; no data availability statement.

## 8. What would settle the open questions

The first three form the smallest set that would resolve the Critical findings.

1. A fine constant-Q grid through the TA/first-CF crossing near q = 0.2 and toward q = 0.5, with resolution able to show or bound a gap.
2. The same scans at a smaller equivalent |Q|, where CF weight rises and phonon weight falls.
3. A common fit of all scans with a stated background and a coupled-mode model, giving a coupling constant with uncertainty at each temperature.
4. Population-corrected intensities for the CF features and the phonon.
5. A resolution-convoluted DFT comparison, with the settings and axis signs stated.
6. The missing 650 K scan, corrected legends, a table of fitted parameters and the raw data.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| E-01: renormalization of both CF levels on both lines | established in part |
| E-02: coupling grows to 650 K, falls at 750 K | established in part |
| E-03: weakened CF peaks re-emerge through phonons | not established |
| E-04: energy shift, intensity enhancement, narrowing | established in part |
| E-05: signatures on both TA and LA lines | established in part |
| D-02: DFT supports coupling | not established |
| B-14: strong second-CF/TA hybridization | not established |
| C-08: second CF coupled to unseen LA phonon | not established |
| E-07: spectral-weight transfer | not established |
| E-06: compelling evidence for strong coupling | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | CF scheme from earlier work | 1 | Partially Supported | Minor | High |
| A-02 | Er3+ ground term | 1 | Contradicted | Cosmetic | High |
| A-03 | Fe ordering temperature | 1 | Contradicted | Minor | Medium |
| A-04 | CF energies overlap phonons | 1 | Supported | none | High |
| A-05 | CeAl2 history | 1 | Supported | none | Medium |
| A-06 | Vibronic states in spin ices | 1 | Partially Supported | Minor | Medium |
| A-07 | Spectrometer configuration | 1 | Supported | none | Medium |
| A-08 | Resolution-convoluted fits | 1 | Supported | none | Medium |
| A-09 | Crystal check | 1 | Supported | none | Medium |
| B-01 | TA phonon identified | 1 | Supported | none | High |
| B-02 | Two CF peaks at 300 K | 1 | Supported | none | Medium |
| B-03 | Softening of the second CF level | 2 | Partially Supported | Minor | Medium |
| B-04 | Narrowing at 300 K | 2 | Unsupported | Minor | High |
| B-05 | Interaction with TA at 300 K | 2 | Unsupported | Major | Medium |
| B-06 | Thermal suppression of CF peaks | 2 | Partially Supported | Major | Medium |
| B-07 | First CF peak disappears | 2 | Partially Supported | Minor | Medium |
| B-08 | Second CF remains visible | 1 | Partially Supported | Minor | High |
| B-09 | Sharper at high temperature | 2 | Supported | none | Medium |
| B-10 | More intense than at 300 K | 2 | Contradicted | Major | High |
| B-11 | Beyond thermal effects | 2 | Partially Supported | Major | Medium |
| B-12 | CF follows the TA dispersion | 2 | Partially Supported | Major | Medium |
| B-13 | Comparable slopes | 2 | Partially Supported | Major | Medium |
| B-14 | Strong CF-TA hybridization | 2 | Unsupported | Critical | High |
| B-15 | Small-q peak hardly seen | 1 | Partially Supported | Minor | High |
| B-16 | Phonon intensity rises | 1 | Supported | none | High |
| C-01 | LA phonon at 3.7 meV | 2 | Partially Supported | Major | Medium |
| C-02 | No anomaly at 300 K | 1 | Supported | none | High |
| C-03 | Change at q = 0.1 on heating | 1 | Partially Supported | Minor | High |
| C-04 | 10 meV peak is LA | 2 | Partially Supported | Minor | Medium |
| C-05 | First CF shifts to 7 meV | 2 | Unsupported | Major | Medium |
| C-06 | Softening and suppression at large q | 1 | Partially Supported | Minor | Medium |
| C-07 | Follows calculated LA branch | 2 | Partially Supported | Major | Medium |
| C-08 | CF coupled to unseen LA phonon | 2 | Unsupported | Critical | Medium |
| C-09 | First CF merges with LA | 2 | Unsupported | Minor | Medium |
| C-10 | Flat intensity at 300 K | 1 | Supported | none | Medium |
| D-01 | DFT procedure | 1 | Supported | none | Medium |
| D-02 | DFT supports coupling | 2 | Unsupported | Critical | High |
| D-03 | LA intensity falls | 1 | Supported | none | Medium |
| D-04 | 11 meV is the second CF | 2 | Partially Supported | Minor | Medium |
| E-01 | Renormalization of both levels | 2 | Partially Supported | Major | Medium |
| E-02 | Temperature trend of coupling | 2 | Partially Supported | Major | Medium |
| E-03 | Weakened peaks re-emerge | 2 | Unsupported | Critical | High |
| E-04 | Signatures of hybridization | 2 | Partially Supported | Major | High |
| E-05 | Both TA and LA branches | 2 | Partially Supported | Major | High |
| E-06 | Compelling evidence | 2 | Unsupported | Critical | High |
| E-07 | Spectral-weight transfer | 2 | Unsupported | Critical | High |
| E-08 | Model system | 2 | Supported | none | Medium |
| E-09 | Hybridization theory | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Deng, Internal and external field effects upon crystal field excitations in REFeO3 (RE = Nd3+, Er3+, Yb3+, Pr3+, and Ho3+), Physica B: Condensed Matter 726, 418310 (2026) | full_text | confirmed |
| C-002 | O'Brien, Deng, Ma, Feng, Ren, Cao, Yu, McIntyre, Ulrich, Giant Shifts of Crystal-field Excitations in ErFeO3 Driven by Internal Magnetic Fields, arXiv:2109.07667 (2021) | full_text | confirmed |
| C-003 | Bhosale, Fabrykiewicz, Adroja, Meven, Schneidewind, Stekiel, Magnetic excitation spectrum and hierarchy of magnetic interactions in ErFeO3, arXiv:2604.27857 (2026) | full_text | confirmed |
| C-004 | Wu et al., Observation of cooperative strong coupling between optical phonon and crystal-field excitations in a pseudo Jahn-Teller system, arXiv:2511.18862 (2025) | full_text | confirmed |
| C-005 | Gaudet et al., Magnetoelastically induced vibronic bound state in the spin-ice pyrochlore Ho2Ti2O7, Physical Review B 98, 014419 (2018) | abstract | confirmed |
| C-006 | Matsuhira, Hinatsu, Tenya, Sakakibara, Low temperature magnetic properties of frustrated pyrochlore ferromagnets Ho2Sn2O7 and Ho2Ti2O7, J. Phys.: Condens. Matter 12, L649 (2000) | abstract | confirmed |
| C-007 | Zhou et al., Chemical Pressure Effects on Pyrochlore Spin Ice, Physical Review Letters 108, 207206 (2012) | abstract | confirmed |
| C-008 | Loewenhaupt, Rainford, Steglich, Dynamic Jahn-Teller Effect in a Rare-Earth Compound: CeAl2, Physical Review Letters 42, 1709 (1979) | abstract | confirmed |
| C-009 | Thalmeier, Fulde, Bound State between a Crystal-Field Excitation and a Phonon in CeAl2, Physical Review Letters 49, 1588 (1982) | abstract | confirmed |
| C-010 | Čermák, Schneidewind, Liu et al., Magnetoelastic hybrid excitations in CeAuAl3, PNAS 116, 6695 (2019) | abstract | confirmed |
| C-011 | Deng, McIntyre, TasVisAn and InsPy: Python packages for triple-axis spectrometer data visualization, analysis, instrument resolution calculation and convolution, J. Appl. Cryst. 58, 2149 (2025) | abstract | confirmed |

## Appendix C: Limits of this review

- No raw data or supplementary material exists; all values were read from plot images, with the reading uncertainties given in the extraction.
- Sources C-005 to C-011 were read as abstracts only.
- The population estimate uses a low-temperature CF scheme and assumes it holds at 650-750 K.
- The lattice constants in the sound-velocity estimate (C-01) are recalled, not checked.
- Fit-model effects were judged from the figures; no refit was possible.
- References [3]-[7], [11]-[13], [15], [17]-[25] were not read.
