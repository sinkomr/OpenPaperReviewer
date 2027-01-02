# Phase 5: methods deep-dive

## Topic 1: probe, height and calibration

**What the paper does.** 80 nm SQUID at 5 K, stand-off 150 nm (reconstruction) or 260 nm (field series), ac gradient detection with 50 nm peak-to-peak.

**What standard practice requires.** Point-spread function and stand-off small against claimed structure [C-023]; stated amplitude convention and height calibration.

**Assessment.** Gap in documentation, sound in result: the reviewer's dc-field regression supports the absolute scale to about 15%. The "calibrated" 150 nm has no stated method. At 260 nm the field series cannot resolve 50–100 nm grains.

**Claims affected.** E-01, E-02, D-01.

**What would close it.** Height calibration procedure; field series at smaller stand-off.

## Topic 2: reconstruction and moment

**What the paper does.** Reverse propagation, Hann filter, sign threshold, MSE over d and Msat; λM picked between two minima.

**What standard practice requires.** Sensitivity to filter and height; non-uniqueness stated [C-024].

**Assessment.** The fit reproduces (reviewer: Fig. 2d recovered from Fig. 2c with r = 1.00). Gaps: interval mislabelled as 95% (C-02); no competing model (C-03); moment conversion wrong by a factor of 3–4 (C-04).

**Claims affected.** C-02 to C-05.

**What would close it.** Corrected conversion; independent Ms; competing-model MSE.

Reviewer's calculation for C-04, with units: A = (√3/2)(0.428 nm)² = 0.159 nm²; layers = 9 nm / 1.02 nm = 8.8; n_V = 8.8 × 0.1 / 0.159 nm² = 5.6 nm⁻²; µ = (2.3 µB nm⁻²)/(5.6 nm⁻²) = 0.41 µB.

## Topic 3: domain-size statistics (reviewer's null test)

**What the paper does.** Watershed sizes of the reconstruction compared with those of a raw AFM-grain random map (Fig. 3d).

**What standard practice requires.** Equal processing of model and data, and a synthetic null (unverified judgement, P-23).

**Reviewer's procedure.** 5 µm periodic domain at 5 nm; random-sign Voronoi grains or 10 nm cells; m = ±2.3 µB/nm²; forward transfer (µ0/2)k² e^(−kd) exp(−k²σ²/2), d = 157 nm, σ = 40 nm; added white noise 40 T/m; inverse without the Gaussian, with Hann 0.5[1 + cos(kλ/2)] for k < 2π/λ; sample at p, threshold at zero; watershed on the distance transform of each sign (40 nm minimum peak separation); central 3 µm; sizes ≤ 500 nm; 3 seeds.

| Input | forward rms (T/m) | median size, λ = 80 nm | 109 nm | 150 nm |
|---|---|---|---|---|
| 10 nm cells | 14 | 68 | 139 | 185 |
| 60 nm grains | 90 | 112 | 161 | 189 |
| 90 nm grains | 128 | 140 | 167 | 188 |
| 150 nm grains | 166 | 178 | 192 | 202 |

Sizes in nm, p = 25 nm; p = 30 nm differs by less than 15 nm. Edge-touching domains are dropped. The same segmentation of the digitized Fig. 3c (the authors' reconstruction) gives 137 nm, and of Fig. 3b passed once through the model 173 nm; the former lies below most entries at λ = 109 nm, so this pipeline does not reproduce the authors' exactly. Measured rms of Fig. 2a: 159 T/m (Fig. 2d: 145).

**Assessment.** Gap. At the paper's λM the median size responds weakly to the input, so agreement of histograms says little. The amplitude argues against much finer structure and mildly favours patches somewhat larger than 60–90 nm grains (speculation: this depends on Msat, which was itself fitted to the binary map, and on the reviewer's grain model).

**Claims affected.** D-01, D-03, D-05, F-01.

**What would close it.** The same test with the authors' code and AFM grains.

## Topic 4: reversal statistics (reviewer's null tests, revised in verification)

**What the paper does.** Binarized differential images at consecutive fields, judged by eye (Figs. 4, S7).

**What standard practice requires.** Separation of new sites from growth, as in ref. 14 [C-014], and a null for chance adjacency.

**Reviewer's procedure.** Data: S7 page at 600 dpi, dark and light red selected by colour, 7×7 opening, interior of each panel (about 3 µm), dilation by 6 px (25 nm) for "touching". Null 1: each new patch of a panel moved to a random place not mainly on old area (100 trials). Null 2: independent Voronoi grains (60, 90, 150 nm), switching fields Gaussian 205 ± 28 mT; forward gradient at d = 260 nm (σ = 40 nm) plus smoothed noise at 0.15 or 0.4 of the half-switched rms; old = threshold of the lower-field image, new = threshold of the difference image outside old, both thresholds set to the data's area fractions; 5×5 opening; 25 nm dilation; 4 seeds. Noise of 0.8 without opening gives the same picture.

| Field pair (mT) | paper | random placement, mean (95th percentile) | independent grains, range |
|---|---|---|---|
| 140–150 | 0.67 | 0.18 (0.34) | 0.10–0.30 |
| 150–170 | 0.81 | 0.34 (0.55) | 0.27–0.46 |
| 170–180 | 0.80 | 0.54 (0.70) | 0.66–0.74 |
| 180–190 | 1.00 | 0.71 (0.84) | 0.78–0.93 |
| 190–211 | 0.96 | 0.82 (0.93) | 0.91–0.97 |

Values are the fraction of newly positive area in patches touching previously positive area. Pairs above 211 mT were not retested; reversed area is large there and the paper's values are 0.99–1.00.

**Assessment.** Adjacency exceeds both nulls in the first two steps and random placement in all five; later it is close to what independent grains give. The paper's inference of neighbour-correlated reversal holds; the mechanism (wall motion through exchange) is not isolated from correlated switching fields or drift between scans. A first version of this test, which differenced binarized images and did not match area fractions, overstated the null and was withdrawn (07_verification.md).

**Claims affected.** E-01, E-02, E-04, F-01, F-03.

**What would close it.** The authors' own null with their threshold and registration, or grain-resolved imaging.

## Topic 5: simulation

**What the paper does.** MuMax3, S VII.

**Assessment.** Gap: anisotropy units misprinted; K apparently chosen to give the coercive field; no instrument response applied; movie not obtained.

**Claims affected.** E-03, E-04.

**What would close it.** Input files; forward-imaged outputs.

## Topic 6: replication and availability

**What the paper does.** One mesa; no data or code statement; no repeat loop reported.

**Assessment.** Gap.

**Claims affected.** all reconstruction and reversal claims.

**What would close it.** Deposit of raw scans and scripts; a second loop or mesa.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data availability | departs | Topic 6 |
| P-2 | code and analysis detail | departs | Topics 3, 4, 6 |
| P-3 | same samples and values | complies | claim A-01 |
| P-4 | derived numbers recompute | departs | C-04 |
| P-5 | figures match text | departs | B-02, B-03, D-02 |
| P-6 | panels separate data | complies | Figs. 1, S3: no duplication seen by eye |
| P-7 | null or control | departs | Topics 3, 4 |
| P-8 | alternatives tested | departs | E-02, F-01 |
| P-9 | analysis fixed in advance | not enough detail to tell | C-01 (λM) |
| P-10 | independent evidence lines | departs | F-01, F-02 |
| P-11 | conclusions match results | departs | F-01, F-02 |
| P-12 | values far from others | departs | C-04, C-05 |
| P-13 | processing described | departs | E-01 |
| P-14 | unprocessed data shown | complies | Figs. S3, S4 |
| P-15 | robust to parameters | departs | Topic 3 |
| P-16 | number of samples | departs | Topic 6 |
| P-17 | effect sizes, uncertainties | departs | D-03, Topic 4 |
| P-18 | exclusions disclosed | departs | E-01 (159, 200 mT) |
| P-19 | uncertainties | departs | C-02, B-04 |
| P-20 | calibration | not enough detail to tell | Topic 1 |
| P-21 | resolution against structure | departs | Topics 1, 3 |
| P-22 | transfer function, uniqueness | departs | C-03, Topic 2 |
| P-23 | like-for-like size comparison | departs | Topic 3 |
| P-24 | simulation parameters and comparison | departs | Topic 5 |

## Effect on verdicts

No verdict changed in Phase 5. Phase 7 replaced the Topic 4 test and changed verdicts that rested on it (07_verification.md).
