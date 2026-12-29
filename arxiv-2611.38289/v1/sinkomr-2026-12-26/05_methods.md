# Methods deep-dive

## Topic 1: LTEM, SITIE and processing

**What the paper does.** Fresnel images at 500 µm defocus, bandpass filtered, reconstructed by SITIE, ridges detected and gaps closed (Sec. III.A).

**What standard practice requires.** Parameters of each step, the unfiltered image, and a noise floor; SITIE assumes a uniform film and its error grows with defocus [C-007].

**Assessment.** Gap. Accelerating voltage, pixel size, filter cut-offs and the thickness used for tesla are not stated; no raw image or noise floor is shown. Fig. 2(b) is filled with arcs and streams of similar shape; the marked feature is brighter than most ring-free areas but much fainter than the Type-I rings (claim C-02). Calculation: sqrt(λ·Δf) = 31 nm (300 kV) to 35 nm (200 kV), and π·λ·Δf/d² ≈ 2 to 2.5 for d = 40 nm, so features of that size are outside the small-phase regime of the transport-of-intensity approximation. The sound part: single-image reconstruction is a published method suited to a field sweep, and the bright Type-I rings are clear.

**Claims affected.** C-02, C-03, C-04, B-04.

**What would close it.** Raw and unfiltered images, saturated-state noise map, result versus filter band, a smaller defocus check.

## Topic 2: Selection and classification

**What the paper does.** Keeps only Type-II/III traced to a stripe; classifies by eye on one criterion (Sec. III.A).

**What standard practice requires.** A stated threshold, blinding or automation, agreement between raters.

**Assessment.** Gap for blinding and threshold; sound in stating the eligibility rule and in disclosing that the labels are projected signatures.

**Claims affected.** B-03, D-01, C-02.

**What would close it.** Automated metric tested on simulated images with experimental noise.

## Topic 3: Population statistics

**What the paper does.** Mann-Whitney U with Benjamini-Hochberg over four properties; energy-distance permutation test (Sec. III.B).

**What standard practice requires.** Stated sampling unit, effect sizes, control of selection.

**Assessment.** The tests are appropriate for n = 14 and 11, medians are given, and the area test recomputes. Gaps: fields of view, sweeps and specimens not stated; area and radial distance are redundant size measures; selection effects dominate over sampling error.

**Claims affected.** D-01 to D-05.

**What would close it.** Size-matched analysis; number of independent sweeps.

## Topic 4: Micromagnetic model

**What the paper does.** MuMax3, 80 nm slab, 3.2 nm cells, α = 1, 0 K analyzed, one run (Sec. III.C, Fig. 5).

**What standard practice requires.** Stated Ms, Ku, A matched to the sample; checks against damping, mesh, temperature and seed. Parameters in [C-001] are for ×80 films.

**Assessment.** Gap. Parameters are not stated; 80 nm against a 90 nm stack; collapse field 2.1 times the measured one; no robustness runs shown. Sound: large periodic area giving tens of bubbles, depth-resolved tracking, a cell below the exchange length sqrt(2A/(μ0 Ms²)) ≈ 7 nm for the [C-001] values.

**Claims affected.** E-01 to E-04, F-03, G-01, G-04, G-05.

**What would close it.** Parameter table; runs versus α, Δx, seed, thickness and temperature.

## Topic 5: Energy analysis

**What the paper does.** Layer-resolved Zeeman, exchange and demagnetizing wall energies 4 ns after nucleation (Fig. 7).

**What standard practice requires.** Energies along the path (time series or minimum-energy path, as used in [C-006]), all terms, a stated normalization.

**Assessment.** Gap: the snapshot follows the II→I conversions (Fig. 6e), anisotropy is omitted, and normalization and reference are not stated. The layer-resolved view itself is informative about the end states.

**Claims affected.** F-01, F-02, F-03.

**What would close it.** Time-resolved total energy per unit wall length per trajectory.

## Topic 6: Availability

**What the paper does.** States that analysis code is on GitHub [32]; no data statement.

**What standard practice requires.** Images, simulation input scripts and outputs deposited with identifiers.

**Assessment.** Gap. The repository was not opened in this review.

**Claims affected.** none directly.

**What would close it.** Deposit of images, crops, labels and MuMax3 scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data available | departs | Topic 6 |
| P-2 | code and analysis detail | not enough detail to tell | Topic 6 |
| P-3 | consistent values | departs | claim E-04; Topic 4 |
| P-4 | recomputable numbers | complies | claims B-02, D-02; E-04 excepted |
| P-5 | figures match text | departs | claims C-02, D-04 |
| P-6 | separate data in panels | departs | claim C-02 (Fig. 3e repeats Fig. 2f, unstated) |
| P-7 | null control | departs | claims F-02, G-03 |
| P-8 | blinding | departs | Topic 2 |
| P-9 | alternatives tested | departs | claim C-03 |
| P-10 | processing described | departs | Topic 1 |
| P-11 | unprocessed data | departs | Topic 1 |
| P-12 | processing robustness | departs | Topic 1 |
| P-13 | uncertainties | not enough detail to tell | claim B-01 |
| P-14 | calibrations | departs | claim B-01; Topic 1 |
| P-15 | unit of replication | not enough detail to tell | Topic 3 |
| P-16 | effect sizes | complies | claim D-02 |
| P-17 | selection rules | complies | Topic 2 |
| P-18 | scatter against noise | not enough detail to tell | claim F-01 |
| P-19 | proportionate evidence | departs | claims C-04, G-01 |
| P-20 | established limits | departs | claim G-05 |
| P-21 | forward modelling | departs | claim C-03 |
| P-22 | defocus for SITIE | not enough detail to tell | Topic 1 |
| P-23 | parameters stated and matched | departs | Topic 4 |
| P-24 | simulation robustness | departs | Topic 4 |

## Effect on verdicts

No verdict changed.
