# Phase 5: Methods deep-dive

## Topic 1: Gap determination by symmetrized EDCs

**What the paper does.** Fermi-Dirac-divided maps, symmetrized EDCs at kF and a phenomenological spectral-function fit (Figs. 1-2), 7 eV photons, 2.5 meV resolution.

**What standard practice requires.** Fit parameters, the treatment of resolution and the origin of error bars stated; momentum dependence for symmetry statements [C-002].

**Assessment.** The low-temperature gap is sound: two clear peaks and back-bending. Gap: fit parameters and error procedure are missing; the 60 K point is unconstrained; one momentum.

**Claims affected.** B-01, B-03, B-04, C-01.

**What would close it.** Publish parameters and fits; measure the gap against Fermi-surface angle on each sheet.

## Topic 2: Thermodynamics from ARPES

**What the paper does.** (i) Weight within ±5 meV on the single diagonal cut and an entropy integral of the measured intensity; (ii) a BCS entropy from Δ(T).

**What standard practice requires.** Summation over all sheets and momenta, background and linearity corrections, resolution treatment, and comparison with calorimetry [C-001].

**Assessment.** Gap. Route (i) uses one cut with no uncertainty or replicate, and its γ shows no jump. Route (ii) is a calculation that this review reproduced from the Fig. 2c values, so it is not independent data.

**Claims affected.** D-01 to D-07, F-04.

**What would close it.** Zone-summed analysis with repeats and error bars, or calorimetry.

## Topic 3: Samples, transfer and transport

**What the paper does.** PLD growth, cooling below 160 °C and UHV cryogenic transfer; one resistance curve.

**What standard practice requires.** Transport on the measured piece after ARPES, or a demonstration that transfer preserves it; number of films stated.

**Assessment.** Growth is described in detail, and the cited growth paper adds structural data and screening [C-003]. Gap: it is not said which film was measured, how many, or whether it was still superconducting with the same onset. Screening sets in only near 20 K, far below the temperatures at which the gap is discussed.

**Claims affected.** A-02, B-04, B-05.

**What would close it.** Post-ARPES transport and a list of films.

## Topic 4: Data processing and availability

**What the paper does.** Fermi-Dirac division, symmetrization, normalized differences; data "in the main text or the extended data".

**What standard practice requires.** Stated windows, normalization and backgrounds; data and code in a repository.

**Assessment.** Gap. The extended data are cited and are not in the v1 file; no repository; the Fig. 3 normalization and background are not described.

**Claims affected.** B-01, D-02, D-03, E-06, F-05.

**What would close it.** Post the extended data and the spectra.

## Topic 5: Strain series and calculation

**What the paper does.** Four substrates, one photon energy for cuts, 103 eV maps for β; a PBE slab calculation with rigid doping.

**What standard practice requires.** Fitted momentum positions with uncertainties; EDC analysis before assigning a Fermi crossing; electron counts for doping statements; calculation parameters stated.

**Assessment.** Sound: the β evolution is visible directly in the data, and the series spans compressive to tensile strain. Gap: γ crossing, doping and calculation details.

**Claims affected.** E-02, E-05, E-06, F-01.

**What would close it.** EDCs and maps at γ for all films; Luttinger counts; composition and doping level of the calculation.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 4 |
| P-2 | Processing steps described | departs | Topic 4; D-02 |
| P-3 | Unprocessed spectra shown | complies | Figs. 1e, 3a; Topic 1 |
| P-4 | Robustness to analysis choices | not enough detail to tell | D-02, E-02 |
| P-5 | Uncertainties carried through | departs | D-03, D-04 |
| P-6 | Calibration described | not enough detail to tell | Topic 2 |
| P-7 | Control with effect absent | departs | B-04, D-02 |
| P-8 | Alternatives tested | departs | B-04, D-05, E-02 |
| P-9 | Tier-3 evidence excludes ordinary explanations | departs | B-04, C-01, D-05 |
| P-10 | Independent lines of evidence | departs | D-05 |
| P-11 | Conclusions match results | departs | C-01, C-03, D-07 |
| P-12 | Consistency of values and figures | departs | E-04, E-06 |
| P-13 | Separate panels, separate data | complies | Fig. 4a and 4d replot Fig. 1c and 1d without saying so |
| P-14 | Number of films and replicates | departs | Topic 3 |
| P-15 | Scatter against error bars | not enough detail to tell | D-02 |
| P-16 | Gap momenta sufficient for symmetry | departs | C-01 |
| P-17 | Spectral-weight test for pseudogap | departs | B-04 |
| P-18 | Zone-summed entropy, calorimetric check | departs | Topic 2; D-03 |
| P-19 | TC of measured film verified | not enough detail to tell | Topic 3 |

## Effect on verdicts

No verdict changed.
