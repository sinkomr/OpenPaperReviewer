# Phase 5: Methods deep-dive

## Topic 1: s-NIXS geometry and normalisation

**What the paper does.** One crystal, rotation in one (x,z) plane, ten backscattering analyzers, La N4,5 area as internal reference (p. 2; SM 1–2).

**What standard practice requires.** Energy-integrated Ni M1 intensity against q direction [C-001].

**Assessment.** Sound. The internal reference is measured on the same pixels and volume, and its isotropy follows from the closed 4d shell. |q| and the acceptance angle recompute correctly.

**Claims affected.** None.

**What would close it.** —

## Topic 2: Ni line-shape model

**What the paper does.** A single Gaussian, position and width fixed from near-z spectra, area free (SM 3).

**What standard practice requires.** An integrated intensity that does not presume the line shape [C-001]; the M1 line can depend on orbital [C-002].

**Assessment.** Gap. It is the largest one. Table S2 shows the ratio moving from 1.33 to 0.83 with the imposed common width. No variant lets the shape depend on direction.

Reanalysis (this review; calculation on data digitised from Fig. S2):

| Treatment | FWHM near z / near x (eV) | hz2/hx2−y2 |
|---|---|---|
| Common shape (z fit), no added baseline | 6.15 / 6.15 | 0.94 ± 0.06 |
| Direction-dependent, no added baseline | 6.15 / 7.50 | 0.84 ± 0.05 |
| Common shape, constant baseline | 6.0 / 6.0 | 1.05 ± 0.08 |
| Direction-dependent, constant baseline | 6.0 / 8.0 | 0.78 ± 0.06 |
| Common shape, constant baseline, window to 122 eV | 5.8 / 5.8 | 1.04 ± 0.10 |
| Direction-dependent, constant baseline, window to 122 eV | 5.8 / 8.5 | 0.67 ± 0.06 |

How it was done: marker centres of the 23 panels were read from the embedded raster; refitting each with the paper's shape reproduced the printed Ni/La to about 0.01 for most spectra. Near-z (θ < 30°) and near-x (θ > 60°) spectra were summed with inverse-variance weights; position and FWHM were grid-searched with area by least squares. Each spectrum's width was interpolated between the two by the x²−y² share of the model at its angle, and the angular model was refitted with ±5° averaging and a free offset. Quoted uncertainties are fit errors without the shape uncertainty.

Robustness (checked in Phase 7). Without an added baseline the direction-dependent ratio stays at 0.80–0.85 for group limits of 20–35° and 55–75°, several energy windows, unweighted sums and leaving out any one spectrum; a global two-component fit of all 23 spectra gives 0.83 (a common width there: 0.94). With a constant baseline it ranges from 0.43 to 0.82 with window and grouping, the near-x width reaching the 10 eV search limit for windows ending at 118 eV, and a common width gives 1.0 or more; these variants do not fix the value. A linear baseline is degenerate and is not used.

Limits: the digitised data already had La and background subtracted with the fixed shape. The near-z width found here (6.15 eV) is not the paper's 5.57 eV, and the Gaussian fits the near-z sum poorly. The width difference is 1.35 ± 0.40 eV (resampling of spectra), with a permutation probability of about 0.03. It is suggestive, not proven.

![Summed Ni M1 spectra near z and near x, with the fixed and free Gaussians](figures/lineshape_z_vs_x.png)

*Redrawn from data digitised from Fig. S2 of Saïman et al., arXiv:2611.01118v1; spectra summed by this review.*

**Claims affected.** B-03, C-02, C-04, C-05, D-06, D-11, E-03.

**What would close it.** Refit of raw spectra with position and width free for each direction group, or integration over a fixed window after subtracting La and background.

## Topic 3: La line shape and background

**What the paper does.** La shape from La2−xSrxCuO4 at the same |q|; quadratic background; linear and cubic tested (SM 2–3, Table S2).

**What standard practice requires.** A reference free of the element of interest [C-001].

**Assessment.** Sound in design. The La-free-of-Ni control is well chosen. The stated "1.2 times the noise" does not match Fig. S1c (about 3 times the drawn band). The linear background fits poorly and the cubic gives +0.08, which the systematic range includes.

**Claims affected.** B-02.

**What would close it.** State the noise used.

## Topic 4: Selection of spectra

**What the paper does.** 13 of 36 scans discarded; thresholds, a block exclusion, iterative rejection against the orbital model, and three scans kept by hand above threshold (SM 4).

**What standard practice requires.** Rules fixed in advance or all disclosed (C-STATISTICS card).

**Assessment.** Disclosed, and the listed variants move the ratio by less than 0.04. Rejecting outliers against the model being tested, and keeping three near-minimum points by hand, were choices made with the data in view. No variant keeps all 36.

**Claims affected.** None.

**What would close it.** A fit of all 36 scans with inverse-variance weights.

## Topic 5: Model of the angular dependence

**What the paper does.** Two eg densities, ±5° average, free offset; a dxz term tested; off-diagonal term assumed to cancel by twinning (pp. 2–3; SM 4–5).

**What standard practice requires.** Test of omitted orbitals and domains (P-26, partly unverified judgement).

**Assessment.** Sound for the dxz test. The twin fractions are not measured.

**Claims affected.** A-04.

**What would close it.** Twin refinement.

## Topic 6: Data, code and replication

**What the paper does.** One crystal; data on request; no code.

**What standard practice requires.** Deposited data (C-AVAILABILITY card).

**Assessment.** Gap: the line-shape question could be settled by anyone with the raw spectra.

**Claims affected.** A-05.

**What would close it.** Deposit the 36 spectra and fit script.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | departs | Topic 6 |
| P-2 | Analysis repeatable | complies | SM 1–4 |
| P-3 | Uncertainties stated | complies, except the La noise | B-02 |
| P-4 | Model assumptions propagated | departs | Topic 2 |
| P-5 | Calibration described | complies | SM 1 |
| P-6 | Control measurement | complies | Topic 3 |
| P-7 | Protection against expectation | not enough detail to tell | Topic 4 |
| P-8 | Alternatives tested | departs (line shape) | Topic 2 |
| P-9 | Processing described | complies | SM 1–3 |
| P-10 | Unprocessed data shown | departs | A-05 |
| P-11 | Robust to processing | departs for direction-dependent shape | Topic 2 |
| P-12 | Evidence proportionate | departs for pairing | E-01 |
| P-13 | Second line of evidence | departs (one technique) | E-03 |
| P-14 | Conclusions match results | departs | E-01, E-02, D-04 |
| P-15 | Within established limits | complies | C-04 |
| P-16 | Same sample and values | complies | 00 §4 |
| P-17 | Numbers recompute | complies | C-02, C-04, D-11 |
| P-18 | Figures match text | departs in one place | B-02 |
| P-19 | Separate panels separate data | complies (no repeats seen) | Fig. S2 |
| P-20 | Independent units stated | complies (one crystal) | 00 §4 |
| P-21 | Effect sizes with uncertainty | complies | C-05 |
| P-22 | Exclusions disclosed | complies | Topic 4 |
| P-23 | Scatter fits noise | complies (χ²r 1.09) | C-04 |
| P-24 | Line shape per direction | departs | Topic 2 |
| P-25 | La reference leakage | complies | B-01, Topic 3 |
| P-26 | Twins and off-diagonal terms | not enough detail to tell | A-04 |
| P-27 | Ratio against valence | departs | D-04 |

## Effect on verdicts

The Topic 2 reanalysis was applied when the Phase 3 verdicts were given. Phase 7 changed one verdict (E-02, to Unsupported; see 07).
