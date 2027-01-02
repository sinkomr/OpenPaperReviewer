# Phase 5: Methods deep-dive

## Topic 1: Growth and structural characterization

**What the paper does.** Two-step MBE on BaF2(111), 20 ± 2 nm; XRD (Fig. 1b); AFM of Bi2Te3 (Fig. 1c); composition by XPS (supplement).

**What standard practice requires.** Composition and thickness stated per film with uncertainty [C-003 uses calibrated fluxes and RBS].

**Assessment.** Sound for phase and orientation. Gap: composition data unavailable here; thickness per film not given; no capping layer or air-exposure time.

**Claims affected.** A-01, A-02, A-04.

**What would close it.** XRR thickness and XPS fits for each film; AFM roughness for all six.

## Topic 2: Magnetotransport and extraction of n and µ

**What the paper does.** Van der Pauw Rxx and Rxy, ±1 T, single-band analysis (Figs. 2, 3).

**What standard practice requires.** Near compensation, two-carrier analysis or an explicit effective-value statement [C-003].

**Assessment.** Internally sound: recomputing n and µ from Figs. 2 and 4b reproduces Fig. 3 within reading error. Gap: linear low-field Hall data cannot exclude two carriers; no uncertainties or replicates; the step near 200 K in x = 0 is not discussed.

**Claims affected.** B-05, B-09, C-01, C-04, C-05.

**What would close it.** Hall to high field, two-carrier fits, a second film per key composition.

## Topic 3: ARPES

**What the paper does.** One cut at 6.997 eV of x = 0.62 on TiN (Fig. 3c).

**What standard practice requires.** Dispersion fits and comparison with known bands [C-002].

**Assessment.** Gap: qualitative only; different substrate from the transport films.

**Claims affected.** D-01, D-02.

**What would close it.** MDC fits with a Dirac-point uncertainty.

## Topic 4: Infrared transmission and its interpretation

**What the paper does.** T_film/T_substrate, 8-13 um average; cause assigned to carrier density and εopt.

**What standard practice requires.** Optical constants obtained by fitting or ellipsometry before assigning causes [C-001].

**Assessment.** The relative measurement is sound for ranking films on one substrate type. Gap: no optical model.

**Reviewer's estimate (calculation, not a fit).** For a film with d much less than the wavelength on a substrate of index n_s:

T_rel = |(1 + n_s) / (1 + n_s + Z0 d (σ(ω) - i ω ε0 (ε∞ - 1)))|², σ(ω) = σ_dc / (1 - iωτ), τ = µ m*/e.

Units: Z0 [Ω] × d [m] × σ [S/m] is dimensionless. Inputs: n_s = 1.40 (BaF2, assumed), d = 20 nm, σ_dc and µ at 300 K from Figs. 4b and 3b, average over 8-13 um. Interband and phonon terms are neglected. m* (in electron masses) and ε∞ are unknown and swept. The table gives T_rel (%):

| m*, ε∞ | x=0 | 0.26 | 0.45 | 0.62 | 0.81 | 1 |
|---|---|---|---|---|---|---|
| 0.07, 1 | 72 | 78 | 97 | 95 | 92 | 93 |
| 0.07, 50 | 71 | 76 | 92 | 90 | 89 | 91 |
| 0.07, 85 | 67 | 71 | 84 | 82 | 82 | 84 |
| 0.15, 1 | 82 | 87 | 99 | 98 | 97 | 98 |
| 0.15, 50 | 82 | 86 | 94 | 93 | 93 | 94 |
| 0.15, 85 | 77 | 80 | 85 | 84 | 85 | 86 |
| 0.4, 50 | 93 | 93 | 94 | 94 | 94 | 95 |
| measured | 83.5 | 79.4 | 86.8 | 86.7 | 84.2 | 92.3 |

Reading: for m* about 0.07-0.15 and ε∞ ≤ 50, equal optical constants already put Sb2Te3 13-21 points above Bi2Te3 through τ alone (observed 8.8, so the model overshoots). The estimate is sensitive to m* (the contrast vanishes by m* = 0.4, where the ε∞ term dominates) and to ε∞, and it does not reproduce x = 0.45-0.81 relative to x = 1 or x = 0.26 relative to x = 0. It shows that τ is a live alternative to εopt, not that it is the explanation. It would be falsified by fits giving m* ≥ 0.4 for these films, or a measured ε∞ much larger for Sb2Te3 than for Bi2Te3.

**Claims affected.** E-01, E-03, E-07, G-02.

**What would close it.** Drude-Lorentz fits of each spectrum with the substrate measured, extended to longer wavelengths than 13 um.

## Topic 5: Figure of merit and benchmarking

**What the paper does.** FOM = -1/(R□ ln T); compares with ref. 16.

**What standard practice requires.** Same definition, band and normalisation; correct quoted values [C-001].

**Assessment.** The paper's own FOM values recompute correctly. Gap: two of four literature values disagree with ref. 16's main figure; ref. 16's main text does not state its substrate normalisation; band (8-13 vs 8-12 um) and substrates differ; FOM near T = 1 is sensitive (1 point in T changes Sb2Te3's FOM by about 13 %).

**Claims affected.** F-01, F-02, B-04, C-06, E-09.

**What would close it.** A comparison table with thickness, temperature, band and T definition for each entry.

## Topic 6: Replication, uncertainty and availability

**What the paper does.** One value per composition; no error bars; no data statement.

**What standard practice requires.** Stated replication and uncertainty [core cards C-STATISTICS, C-UNCERTAINTY].

**Assessment.** Gap: matters most where differences are small (x = 0.45 vs 0.62; transmittance steps of a few points).

**Claims affected.** C-01, C-05, E-03, E-05.

**What would close it.** Replicate growths, thickness per film, deposited spectra and transport data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 6 |
| P-2 | Consistency and recomputation | departs (A-03, B-06, F-02, G-04); n, µ, FOM recompute | Topics 2, 5 |
| P-3 | Controls and alternatives | departs | E-03, E-07; Topic 4 |
| P-4 | Evidence in proportion | departs for G-02, G-03 | Group G |
| P-5 | Processing described | complies in part: normalisation given, FTIR settings sparse | E-01 |
| P-6 | Replication and choices | departs | Topic 6 |
| P-7 | Uncertainties and calibration | departs | Topic 6 |
| P-8 | Two-carrier treatment | departs, with the caveat stated | B-09, C-04 |
| P-9 | Surface vs bulk separation | departs | B-08, G-05 |
| P-10 | Like-for-like benchmarks | departs | Topic 5 |
| P-11 | εopt determined | departs | E-07, Topic 4 |
| P-12 | Dirac cone analysis | departs | Topic 3 |

## Effect on verdicts

No verdict changed.
