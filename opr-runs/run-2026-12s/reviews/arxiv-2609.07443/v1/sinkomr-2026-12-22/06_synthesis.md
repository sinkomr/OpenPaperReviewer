# Review of "Direct Realization of Near-Ideal Carbyne in Ultrathin Boron Nitride Nanotubes"

| | |
|---|---|
| Paper | arXiv:2609.07443v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that annealing HC10H-loaded boron nitride nanotube (BNNT) films gives carbyne chains whose Raman C mode clusters near 1875 cm−1, and argues that they are near-ideal. The spectra support the formation of long, carbyne-like chains, and the overtones of four chains fit the known anharmonicity trend. The stronger statements are not established. The narrow distribution is shown, but it comes from one excitation energy that is resonant at about the frequency found. The "order of magnitude" narrowing compares a full range with a fitted width. The anharmonicity trend holds for perturbed chains as well, and the bond length alternation (BLA) is a model re-expression of the frequency using a gap calibrated on carbon nanotubes (CNTs). The most important reason is that no measurement separates a near-ideal chain from a chain shifted by its surroundings.

**In plain language.** The authors appear to have made very long carbon chains in a new kind of tube. The chains' vibration is more uniform than in carbon tubes, but less dramatically than stated. Whether these chains are close to the "ideal" carbon chain has not yet been shown.

## 2. What the paper establishes

- Annealing the loaded film produces sharp C-mode bands near 1875 cm−1 with overtones and strong polarization anisotropy (B-03, B-04; A-06 in part).
- The 2C and 3C redshifts of four chains are consistent with the published trend (C-04). The numbers in Table S.2 reproduce.
- At 532 nm, the 245 measured frequencies cluster at 1875 cm−1 with a fitted FWHM of 10.3 cm−1 (B-06), several times more uniform than the CNT histogram shown (B-08 in part).
- The sp2 carbon by-products are reported openly (A-09), and the PL conclusion is worded as consistency only (E-02). The BLA is stated to be a re-parametrization, and Table S.3 reproduces.
- Framing statements F-01, F-02, F-03 and F-06 stand, F-01 and F-03 with low confidence.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Chains inside BNNTs is inferred, not shown (A-06)

There is no structural imaging and no anneal without accessible tubes or without precursor (Fig. S.4 shows only the film before infiltration). The C modes show that chains exist, not where. Controls and TEM with spectroscopy would settle it.

#### I-2: One excitation energy, and convergence not shown (B-07)

All 245 frequencies are at 532 nm (p. 9). With the paper's own gap relation that laser is resonant at 1872 cm−1, and resonance widths are about 0.1 eV [C-003]. CNT data at the same wavelength reach 1772 cm−1, and weaker higher resonances exist [C-003], so this is a weighting of unknown size, not a proven artefact. No free-chain or second-host reference measures the BNNT shift.

#### I-3: The factor of ten is not like-for-like (B-08, D-04)

Read from Fig. 4a, CNT against BNNT widths differ by 3.2 in standard deviation, 3.0 in central 95% range, 4 in interquartile range and 1.7 in full range. Ten arises from the CNT range (110 cm−1) over the BNNT FWHM (10.3 cm−1); the BLA version does the same (0.033 against 0.003 Å). The CNT data are not sourced or described.

#### I-4: Neither test of near-ideality discriminates (C-06, D-01, D-02)

CNT chains and polyynes lie on the same anharmonicity law [C-001], so agreement with it does not show weak perturbation. The BLA uses Eg = 2.35 eV from a CNT calibration, while the DMC free-chain calculation with BLA 0.136 Å has an optical gap of 3.30 eV [C-004]; with Δr ∝ √Eg that gap would give 0.153 Å. Experimental extrapolations (2.18–2.56 eV [C-008]) do bracket 2.35 eV, so this shows that the match depends on the gap scale, not that the true BLA is higher. The SI calls 0.1288 Å a lower bound, which cannot then establish a match.

#### I-5: "Near-ideal" and "nearest to ideal" (F-04, F-05)

Endgroup, length and host effects are not independently measured, and the ideal frequency is unknown. What stands is a new host with chains slightly above the CNT range on average.

## 4. Minor and cosmetic points

- Band 1 extends to about 4 nm, with about a third of its fitted distribution above 1.5 nm (A-01, A-02).
- UV-Vis does not show high crystallinity (A-03); polyyne location and the redshift comparison need controls (A-04, A-05).
- No 450 °C data or conversion statistics (A-07); h-BN removal at 300 °C is not shown (A-08).
- Polarization correction not described (B-01); single-chain assignment rests on diffraction-limited data, with an 18.3 cm−1 width (B-05).
- "Narrower than any reported" unchecked (B-09); host-subset independence unshown (B-10); about 28% of BNNT counts fall within the CNT range (B-11).
- "Longest wires reach 1881-1890" holds for the Pt wires only; the longest Tr* and Py* members are near 1918 and 1922 cm−1 (C-01). The bounds rest on assumptions (C-02, C-03); the four-chain test has limited power (C-05).
- D-03, D-05, D-06: a benchmark environment unverified, the lower-bound argument partial, and Fig. S.7 plots PBE0 near 1910 against 1880.7 in Table S.4, with offset reference labels.
- PL limit of 8% is not derived, spectra are not subtracted, and SI S.6 cites the substrate panel (E-01); quenching by other carbon is not excluded (E-03).
- No data or code statement.

## 6. References

[36], [14], [16] and [7] support the values or statements cited; [34] supports its relation for CNT chains within its range. Ref. [14] carries a 2023 correction notice that was not opened. [36] does not make the trend a test of near-ideality. [61], opened in verification, gives the experimental gap range used in I-4. [15] could not be opened.

## 7. Methods

Sorting, annealing, Raman acquisition and the BLA model are described well enough to follow, degradation was measured, and full histograms are shown. Gaps: controls, location, a second excitation energy, the number of samples and maps, the CNT comparison data, spectral resolution, and the polarization correction.

## 8. What would settle the open questions

Smallest set for the Major issues (there are no Critical ones):

1. Maps at two or three excitation energies, with resonance profiles of BNNT chains (also gives the gap).
2. The same anneal without precursor and with inaccessible tubes, and TEM of filled tubes.
3. Matched width statistics against a documented CNT sample.

Then: an independent measure of the host shift (a different non-conjugated host, or a suspended chain), and an error budget for the BLA.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-06: conversion to carbyne in BNNTs | established in part |
| B-06: narrow distribution over 245 positions | established |
| B-08: order of magnitude narrower than CNTs | established in part |
| C-04: anharmonicity on the universal trend | established |
| D-01: gap 2.35 eV, BLA 0.129 Å | established in part |
| D-02: BLA matches free-chain calculations | established in part |
| F-04: near-ideal regime | established in part |
| F-05: nearest realization to date | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Two diameter fractions | 1 | Partially Supported | Minor | High |
| A-02 | Wall number of Band 1 | 1 | Partially Supported | Minor | Medium |
| A-03 | Film presence and crystallinity | 1 | Partially Supported | Minor | Medium |
| A-04 | Polyyne encapsulation | 2 | Partially Supported | Minor | Medium |
| A-05 | Smaller redshift than in CNTs | 2 | Partially Supported | Minor | Medium |
| A-06 | Conversion to chains inside BNNTs | 3 | Partially Supported | Major | Medium |
| A-07 | Optimum anneal temperature | 1 | Partially Supported | Minor | Medium |
| A-08 | Removal of h-BN at 300 °C | 2 | Unsupported | Minor | Medium |
| A-09 | Origin of sp2 carbon | 1 | Supported | none | Medium |
| B-01 | Handling of photodegradation | 1 | Partially Supported | Minor | High |
| B-02 | Decay assigned to chains | 1 | Supported | none | Medium |
| B-03 | Single Lorentzian C mode | 1 | Supported | none | High |
| B-04 | Polarization dependence | 1 | Supported | none | Medium |
| B-05 | Individual chains | 2 | Partially Supported | Minor | Medium |
| B-06 | Distribution of 245 positions | 2 | Supported | none | High |
| B-07 | Convergence to an intrinsic value | 3 | Unsupported | Major | Medium |
| B-08 | Order of magnitude narrower | 2 | Partially Supported | Major | High |
| B-09 | Narrower than any reported | 2 | Cannot Evaluate | Minor | Low |
| B-10 | Independence from host subset | 2 | Unsupported | Minor | Medium |
| B-11 | Above the CNT range | 2 | Partially Supported | Minor | High |
| C-01 | Longest wires reach 1881-1890 | 1 | Partially Supported | Minor | High |
| C-02 | CNT edge as lower bound | 2 | Partially Supported | Minor | Medium |
| C-03 | 1870-1881 window | 3 | Partially Supported | Minor | Medium |
| C-04 | Four chains on the trend | 2 | Supported | none | High |
| C-05 | No host distortion of potential | 2 | Partially Supported | Minor | Medium |
| C-06 | Test of near-ideality | 3 | Unsupported | Major | High |
| D-01 | Model-derived gap and BLA | 3 | Partially Supported | Major | Medium |
| D-02 | Match to free-chain BLA | 3 | Partially Supported | Major | High |
| D-03 | CNT range against theory | 2 | Partially Supported | Minor | Medium |
| D-04 | BLA spread ratio | 2 | Partially Supported | Major | High |
| D-05 | BLA as lower bound | 2 | Partially Supported | Minor | Low |
| D-06 | PBE0 as screened calculation | 2 | Cannot Evaluate | Minor | Low |
| E-01 | No photoluminescence | 2 | Partially Supported | Minor | Medium |
| E-02 | Consistency with selection rule | 2 | Supported | none | Medium |
| E-03 | No quenching by host | 2 | Partially Supported | Minor | Low |
| F-01 | Ideal carbyne unmeasured | 1 | Supported | none | Low |
| F-02 | CNT host renormalization | 1 | Supported | none | Medium |
| F-03 | First in BNNTs | 2 | Supported | none | Low |
| F-04 | Near-ideal regime | 3 | Partially Supported | Major | Medium |
| F-05 | Closest realization to date | 3 | Partially Supported | Major | Medium |
| F-06 | Record Raman cross section | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Lechner (doi:10.1038/s41467-025-59555-y) | full_text | confirmed |
| C-002 | Ramberger (doi:10.1039/D0CP06607A) | full_text | confirmed |
| C-003 | Martinati et al. (doi:10.1016/j.carbon.2021.12.059) | full_text | confirmed |
| C-004 | Mostaani (doi:10.1039/c5cp07891a) | full_text | confirmed |
| C-005 | Tschannen et al. (doi:10.1021/acs.nanolett.0c02632) | full_text | confirmed |
| C-006 | Romanin et al. (doi:10.1021/acs.jpclett.1c02964) | metadata | unverified |
| C-007 | Candiotto et al. (arXiv:2312.08139) | full_text | confirmed |
| C-008 | Zirzlmeier et al. (doi:10.1038/s41467-020-18496-4) | full_text | confirmed |

## Appendix C: Limits of this review

- Ref. [15] (C-006) was not opened, so D-06 and part of D-03 are open.
- Refs. [6], [18], [24], [25], [33], [50], [60] and the redshift sources [29], [53-58] were not read. Statements about the molecular series rest on Fig. 4b as plotted.
- Histogram values were read from the vector bars of Fig. 4a (bin width 3 cm−1); series values in Fig. 4b were read from the figure, to about 3 cm−1.
- [C-002] carries a 2023 correction notice that could not be opened; the RPA values used (BLA 0.13 and 0.09 Å) were read in the arXiv version.
- F-01, F-03 and the ordinary stability of h-BN (A-08) rest partly on recollection.
- Raw data and code are not available.
