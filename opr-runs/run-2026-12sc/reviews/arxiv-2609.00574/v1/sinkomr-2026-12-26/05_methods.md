# Phase 5: Methods deep-dive

## Topic 1: Single-crystal structure

**What the paper does.** Room-temperature Mo Kα data on one 0.097 × 0.095 × 0.035 mm crystal, twin-model refinement in Pbca, deposited as CSD 2479415 (Table 1, §4.1).

**What standard practice requires.** Refinement statistics, residual analysis, a validation report [C-001].

**Assessment.** Sound in outline: statistics and coordinates are given, the approximation from twinning is stated, and the coordinates reproduce 152.4° and reasonable Ni bond-valence sums (about 2.7 outer, 2.9 inner, with a Ni3+ reference R0 = 1.686 Å; this sum is indicative only). Gap: twin law, extinction evidence and occupancies are not in the main text; residuals of +3.1/−5.1 e Å−3 are attributed to truncation without a test.

**Claims affected.** A-03, A-05, A-06, A-07.

**What would close it.** Publish the checkCIF report, twin law and fraction, and precession images.

## Topic 2: Phase purity and oxygen content

**What the paper does.** PXRD finds 9.827 wt.% Sm2NiO4; EDS gives Sm:Ni = 4:2.82; δ is not measured (§2, p. 5).

**What standard practice requires.** Purity of the specimens used for each bulk measurement, and an oxygen content where transport depends on it (unverified judgement).

**Assessment.** Gap. The impurity was quantified on ground crystals, but which impurity content the magnetization sample, pellet and DAC pieces had is not stated, and δ is unknown.

**Claims affected.** B-04, B-05, B-06, B-11, D-01.

**What would close it.** TGA or iodometry for δ; PXRD of the pellet and magnetization sample.

## Topic 3: Ambient-pressure transport

**What the paper does.** R(T) on intergrown crystals and ρ(T) on an O2-annealed pellet, cooling and heating (Fig. 2a, b).

**What standard practice requires.** Single-crystal resistivity with geometry, or stated limits of the specimens used.

**Assessment.** Partly sound: two specimen types show the anomaly in the same window, and cooling and heating are shown. Gaps: the intergrown specimen gives only R; the pellet ρ(300 K) of about 0.4 Ω cm is far above published single-crystal values of the Pr analogue (1.55 mΩ cm in plane) [C-006] and is not discussed; cooling and heating curves in Fig. 2a are offset between about 50 and 180 K (consistent with thermometer lag on a steep R(T), which is a judgement), also not discussed.

**Claims affected.** B-01, B-04, B-05.

**What would close it.** Four-probe resistivity on one crystal with dimensions and sweep rate.

## Topic 4: Magnetometry

**What the paper does.** χ(T) at 20 kOe, M(H) at 2 K, low-field data in the SI (Fig. 2c, d).

**What standard practice requires.** Fit parameters with a temperature-independent term and, for Sm3+, Van Vleck paramagnetism [C-017].

**Assessment.** The data are self-consistent in units (Fig. 2d converts to the χ(2 K) scale of Fig. 2c). Gap: the Curie-Weiss description gives an unphysical constant (claim B-08), and the sample is not described.

**Claims affected.** B-08, B-10, B-11.

**What would close it.** State mass and form of the sample; refit with χ0; AC susceptibility.

## Topic 5: High-pressure transport

**What the paper does.** DAC, 200 µm culet, van der Pauw, KBr medium, ruby at room temperature, 13 pressures to 80 GPa (§4.2, Fig. 3).

**What standard practice requires.** Medium stated and its hydrostaticity considered [C-002]; number of runs.

**Assessment.** Sound for the null observation: a wide pressure range, many pressures, smooth systematic evolution. Gaps: number of loadings not stated; a solid medium is not hydrostatic, and the paper notes that homogeneity matters (p. 9) without applying this to its own null; no TDW values or criterion.

**Claims affected.** C-01, C-03, D-01, D-04.

**What would close it.** Run with a gas medium; tabulate TDW(P) by one criterion.

## Topic 6: DFT

**What the paper does.** PAW-PBE on the experimental ambient structure, 9×9×2 k-grid, 580 eV; DFT+U in the SI.

**What standard practice requires.** State the treatment of 4f electrons, spin polarisation and U (unverified judgement).

**Assessment.** Gap in description; basic settings are given.

**Claims affected.** E-01, E-02, E-05, E-06.

**What would close it.** State the Sm potential, magnetic state and U; provide input files.

## Topic 7: Data availability

**What the paper does.** "Data will be made available on request"; crystal data deposited (p. 15, p. 13).

**What standard practice requires.** Data for main results in a repository.

**Assessment.** Gap for transport, magnetization and DFT; the supplementary material was not available to this review.

**Claims affected.** A-12, B-10, E-04.

**What would close it.** Deposit raw R(T), M(T,H) and input files.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 7 |
| P-2 | Analysis reproducible | not enough detail to tell | Topic 6; B-03 |
| P-3 | Uncertainties quoted | departs | A-08, C-03 |
| P-4 | Uncertainty propagation | departs | A-08, A-09 |
| P-5 | Calibrations described | not enough detail to tell | Topic 5 (ruby only) |
| P-6 | Comparison where effect absent | departs | E-05, A-11 |
| P-7 | Alternatives measured | departs | B-01, B-04, D-01 |
| P-8 | Processing described | not enough detail to tell | derivatives and tangents, C-03 |
| P-9 | Unprocessed data shown | complies | Figs. 2, 3 show R(T), M |
| P-10 | Robust to processing | departs | C-03 |
| P-11 | Evidence proportionate | departs | B-01, D-01, F-03 |
| P-12 | Independent methods | departs | B-01 (two bulk probes, none of the order) |
| P-13 | Conclusions match results | departs | D-02, F-03 |
| P-14 | Values beyond usual range | departs | Topics 3, 4 |
| P-15 | Values consistent everywhere | departs | B-02 (156/157 K), E-04 |
| P-16 | Derived numbers recomputable | complies | A-06; Table 1; Fig. 2c, d |
| P-17 | Figures show what text says | departs | B-05, E-02 |
| P-18 | Separate panels, separate data | complies | Fig. 2a, b and Fig. 3 curves differ |
| P-19 | Independent samples stated | departs | Topic 5 |
| P-20 | Effect sizes | departs | C-03 |
| P-21 | Selection disclosed | not enough detail to tell | Topic 2 |
| P-22 | Scatter consistent | complies | Figs. 2, 3 (derivative noise present) |
| P-23 | Structure validation | not enough detail to tell | Topic 1 |
| P-24 | Phase purity and its effect | departs | Topic 2 |
| P-25 | Pressure medium hydrostaticity | departs | Topic 5 |
| P-26 | Curie-Weiss plausibility | departs | B-08 |
| P-27 | AC susceptibility for spin glass | not enough detail to tell | B-10 (SI) |

## Effect on verdicts

No verdict changed.
