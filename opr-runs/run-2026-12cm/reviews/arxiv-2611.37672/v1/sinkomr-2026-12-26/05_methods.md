# Methods deep-dive

## Topic 1: Spatially resolved PL and width analysis

**What the paper does.** Decoupled galvo-scanned confocal TCSPC; second-moment width with excitation variance subtracted (Eq. 1).
**What standard practice requires.** Report excitation density, spatial and temporal response, and test that D does not depend on density [C-010].
**Assessment.** Sound: images and widths show late anisotropy directly, and using a second moment avoids a profile model. Gap: no fluence, sigma_ex, response function, background or window.
**Claims affected.** A-03, C-01, C-02, E-02.
**What would close it.** A fluence series and the line profiles with their noise floor.

## Topic 2: Fitting of the width

**What the paper does.** States L = sqrt(2Dt) (Eq. 2) and plots fits.
**What standard practice requires.** Spreading of an initial distribution adds variances: sigma^2 = sigma0^2 + 2Dt; for fusion-detected PL the recorded density is squared [C-003].
**Assessment.** Gap. The plotted curves follow L0 + sqrt(2Dt), with L0 about 0.1 (early), 0.6 (bright, late), 0.1-0.2 um (dark). Reviewer's digitized refits (D in cm^2/s):

| Zone, axis, window | Paper | L0 + sqrt(2Dt) | variance additive |
|---|---|---|---|
| bright a, >0.1 us | 3.5e-3 | 3.3e-3 | 5.6e-3 |
| bright c, >0.1 us | 1.2e-4 | 1.0e-4 | 4.6e-4 |
| dark a, >0.1 us | 3.78e-3 | 3.9e-3 | 4.1e-3 |
| dark c, >0.1 us | 0.67e-3 | 0.75e-4 | 1.7e-4 |
| bright a, <5 ns | 2.1e-1 (text) | 0.27 | 0.38 |
| bright c, <5 ns | 3.3e-1 (text) | 0.24 | 0.31 |

**Claims affected.** C-02, C-03, C-04, D-04, D-05.
**What would close it.** Variance-additive fits of raw widths, then a diffusion-annihilation model.

## Topic 3: Decay fitting

**What the paper does.** Exponential, power laws and (1+T0 gamma t)^-2 fits on smoothed, binned data.
**What standard practice requires.** Stated windows, offsets, weighting, response function and uncertainties.
**Assessment.** Gap: the curve labelled 3.5 ns decays with 2.4-2.6 ns; neither 0.90 nor 3.10 per us reproduces the bright-zone points well; the -1.45 exponent depends on background removal. Sound: the fusion form follows the late points in all four traces with suitable constants.
**Claims affected.** B-02, B-05, D-02.
**What would close it.** Publish fit windows, residuals and raw decays.

## Topic 4: Quantum-beat extraction

**What the paper does.** Subtracts a monoexponential from one decay and takes an FFT.
**What standard practice requires.** A noise estimate, a null trace and field comparison [C-005].
**Assessment.** Gap: none of these; smoothing not described; onset included.
**Claims affected.** F-01, F-03, F-04.
**What would close it.** Repeats, control spot, field on and off.

## Topic 5: Samples, replication and availability

**What the paper does.** Refers to [10] for preparation; says values are obtained "for various samples"; says raw data are in a repository.
**Assessment.** Gap: number of crystals and spots not given; quoted uncertainties (for example ±0.005e-4) have no origin; no repository identified. Sound: bright and dark sectors of the same crystal type give an internal comparison measured the same way.
**Claims affected.** A-02 and all quantities.
**What would close it.** Sample table, spread between crystals, repository DOI.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data repository named | departs | A-02 |
| P-2 | analysis reproducible | departs | Topics 2, 3 |
| P-3 | uncertainties with origin | departs | C-02, C-03, B-05; Topic 5 |
| P-4 | model uncertainty carried | departs | C-03 |
| P-5 | instrument responses given | departs | Topic 1 |
| P-6 | comparison where effect absent | departs | F-01; D-03 gives one for transport |
| P-7 | alternatives measured | departs | E-01, E-02, D-02 |
| P-8 | processing steps with parameters | departs | A-02, F-01 |
| P-9 | unprocessed data shown | departs (shown only in Fig. 4a) | A-02 |
| P-10 | robust to processing | not enough detail to tell | F-01 |
| P-11 | strength for tier-3 claims | departs | E-01, F-01 |
| P-12 | independent lines | departs for E-01, F-01; complies for B-01 | B-01 |
| P-13 | conclusions match results | departs | C-04, E-05 |
| P-14 | values agree | departs | C-02, C-04, D-05 |
| P-15 | numbers recompute | departs | C-07, D-04 |
| P-16 | figures show the text | departs | B-02, B-05, C-02, D-04 |
| P-17 | sample numbers | departs | Topic 5 |
| P-18 | choices disclosed | departs | B-07, D-02 |
| P-19 | scatter fits measurement | not enough detail to tell | F-01 |
| P-20 | density independence | departs | E-02 |
| P-21 | variance-additive fit | departs | C-03; Topic 2 |
| P-22 | n-squared PL | departs | C-03 |
| P-23 | beats with and without field | departs | F-01 |
| P-24 | band assignment excludes defects | departs | E-01 |

## Effect on verdicts

No verdict changed in this phase.
