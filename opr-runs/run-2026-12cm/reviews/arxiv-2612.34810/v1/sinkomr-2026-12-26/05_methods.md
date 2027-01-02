# Phase 5: Methods

## Topic 1: Acquisition with zero-loss filtering

**What the paper does.** A CEFID filter with a 5 eV slit before a hybrid-pixel detector, F and U scans on neighbouring areas at equal dose (pp. 3–5).

**What standard practice requires.** Equal dose, stated detector settings, and replication where each area tolerates one exposure.

**Assessment.** Sound for dose matching and recording order; the as-cast film has replicates and a filtered scan after the unfiltered ones. Gap: the annealed film has one F/U pair, so its F/U ratios carry area-to-area variation. Convergence angle and specimen height are nominal (15% difference between films), which the paper states.

**Claims affected.** C-01, C-02.

**What would close it.** Two or three F/U pairs on the annealed film.

## Topic 2: Noise reference, zero-beam model and false-alarm calibration

**What the paper does.** α from the three-fold harmonic, ZB mean anisotropy subtraction plus ridge regression, thresholds from a reflection-free band, a check in a second band and an antisymmetric in-band test (pp. 7–8, 17–18).

**What standard practice requires.** A null measured on the data, checked away from where it was set.

**Assessment.** Sound, and unusually thorough: odd orders 5 and 7, quiet patterns and the antisymmetric template test the assumptions. Open: whether the three-fold excess near the beam also adds two-fold noise (stated by the paper). The antisymmetric test sees only odd-symmetry fluctuations.

**Claims affected.** C-02, E-03, E-04.

**What would close it.** A vacuum or amorphous-film scan processed identically gives the even-order false rate directly.

## Topic 3: Comparator methods

**What the paper does.** vDF sectors and polar peak finding, each as 'original' and 'matched' (pp. 10–11).

**What standard practice requires.** Comparators run as published, including the published method for the same case [C-003].

**Assessment.** Gap: the MAD score attributed to Wu et al. is not in its main text [C-003]; that source's template matching for face-on domains is not compared. The matched versions separate pooling and normalization from basis, which is done well.

**Claims affected.** B-07, D-02.

**What would close it.** Point to the source of the MAD score; add the template matching.

## Topic 4: Injection benchmark

**What the paper does.** Template pairs added to measured polar data, with recovery at the right angle, baseline subtraction, width mismatch and quiet blocks (pp. 11, 14–15).

**What standard practice requires.** A signal that does not favour one method, or a mismatch test.

**Assessment.** Sound in design, with stated limits (no charge sharing, centring exact). Radial shape equals the GLRT template and was not varied; azimuthal width was. Quiet blocks are defined by the GLRT.

**Claims affected.** D-04, D-05, D-06.

**What would close it.** Radial-width mismatch and pixel-level injection with charge sharing and centring jitter.

## Topic 5: Pooling and the meaning of a detection fraction

**What the paper does.** Gaussian pooling σ = 1 pitch before detection (eq. 2), about 17 nm resolution (p. 14).

**What standard practice requires.** A detection fraction read as an area fraction needs the detection footprint.

**Assessment.** Gap. See F-01 for the dilation estimate (about 3–8 positions detected from one strong position).

**Claims affected.** F-01.

**What would close it.** A synthetic map with known domain sizes through the whole pipeline.

## Topic 6: Availability

**What the paper does.** Raw data of four scans and scripts on Zenodo, a package on Zenodo and PyPI [C-005].

**Assessment.** Sound for the main results; replica and extra-area raw scans are absent. The record was opened; the code was read in part and not run.

**Claims affected.** F-06.

**What would close it.** Deposit the other six scans.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs (replicas) | F-06; Topic 6 |
| P-2 | Numbers agree and recompute | departs | A-03, C-07, D-05, F-02, F-03 |
| P-3 | Replicate or independent support | departs for annealed pair | C-01; Topic 1 |
| P-4 | Conclusions match results | departs | D-02, F-05 |
| P-5 | Nulls and controls | complies, one gap | E-02; Topic 2 |
| P-6 | Processing and robustness | complies | Topic 2; B-03 |
| P-7 | Uncertainties, area variation | departs | C-02, E-05 |
| P-8 | Unit of replication | complies | C-06 |
| P-9 | Analysis choices disclosed | complies; tuned on annealed film, stated | Methods p. 3 |
| P-10 | Pooling and detection fractions | departs | F-01; Topic 5 |
| P-11 | In-band false-alarm calibration | complies for harmonics, GLRT | D-01, E-04; Topic 2 |
| P-12 | Injection fairness | not enough detail on radial mismatch | D-04, D-06; Topic 4 |
| P-13 | Comparator as published | not enough detail to tell | B-07; Topic 3 |
| P-14 | Thickness and inelastic fraction | departs in one sentence | A-02, A-03 |

## Effect on verdicts

No verdict changed.
