# Phase 5: Methods

## Topic 1: NV imaging and wave-vector extraction

**What the paper does.** Static maps of ESR contrast from interference of spin-wave and drive fields; 2D FFT with Hann window, zero-padding and Gaussian peak fit (SS 2, Figs. S1, S9).

**What standard practice requires.** The same approach is used in prior work [C-001]. Peak choice should follow a stated rule; the ±k ambiguity of a real map should be resolved by a stated physical assumption.

**Assessment.** Sound for single-peak maps (Figs. S1, S9 J-L). Gap: multiple comparable peaks (S9 E, F, H) with a judgement-based choice; no FFTs for Figs. 3 and 5; the uncertainty rule has no formula.

**Claims affected.** A-03, D-01, D-05, E-01.

**What would close it.** Selection rule, all peaks with uncertainties, raw maps.

## Topic 2: Resonance condition and calibration

**What the paper does.** Magnet-position model fitted to ESR spectra, 0.3 mT (SS 1).

**What standard practice requires.** Stated (B, f) pairs should satisfy the NV ground-state Hamiltonian [C-002].

**Assessment.** Most captions agree with the aligned-axis line to within about 0.04 GHz. Gaps: Fig. 2 (13 mT, 2.75 GHz, second orientation; computed 2.81 GHz for nominal alignment, reachable with a diamond rotated about 10°, which is not stated); Fig. S19 (12.9 mT, 2.5184 GHz; computed 2.427 GHz, and nearly the same frequency as Fig. S17 at 10.1 mT). No calibration spectra shown.

**Claims affected.** A-04, B-07, and the fit behind B-04 and B-06.

**What would close it.** ESR spectra for each setting and the values entered in each fit.

## Topic 3: Controls

**What the paper does.** Above-Tc maps for Figs. 2, 3, 5C (S20) and a field series (S7); laser and microwave power checks (S5, S6).

**What standard practice requires.** A comparison in which the effect should be absent, analysed the same way.

**Assessment.** Sound and informative for temperature tuning and for wavefront shaping. Gap: the above-Tc field series (S7 E, F) shows oblique fronts in the covered region that are not analysed against the negative-refraction maps (S8 J-L). The 6 mW heating threshold is not shown.

**Claims affected.** A-05, A-06, D-01, E-06.

**What would close it.** FFTs of S7 next to S9; a temperature series at 13.3 mT.

## Topic 4: Dispersion model and fitting

**What the paper does.** Smit-Beljers dispersion with cubic and uniaxial anisotropy, tilted magnetisation and superconducting back-action (SS 3); sequential fits for B_u and λ_L (SS 4).

**What standard practice requires.** One parameter set tested against data it was not fitted to.

**Assessment.** The model is written out in detail, a strength. Gap: λ_L = 0.27, 0.4 and 0.8 µm and B_u^YIG = −6.7 and +1.5 mT on one film; λ_L for Fig. 3 is fitted to the data the curve is compared with; the Fig. 4D negative k⊥ is about nine times smaller than measured; Fig. 2E points lie on their curve by construction; B_u^SC is frozen at 15 mT although it varies with temperature above Tc.

**Claims affected.** B-04, B-06, C-05, C-06, D-03, F-01.

**What would close it.** A global fit with stated residuals, then a parameter-free prediction of Figs. 3B and 4E. Code release would let others do it.

## Topic 5: Uncertainty, replication and availability

**What the paper does.** Error bars in Figs. 2D, 3, S2, S3 (±1 s.d.), Monte Carlo propagation of k and B (SS 4). One chip, six angle devices, one map per condition. No data or code statement.

**What standard practice requires.** Propagated uncertainty including model assumptions; available data.

**Assessment.** Partial. Fit uncertainties omit the fixed-B_u systematic and the device spread (bare-YIG |k| varies by about 10% between devices, Fig. S3). Fig. 4E has no error bars. Data are not stated to be available.

**Claims affected.** B-04, C-01, C-05, D-05.

**What would close it.** Repeat maps, error budget, data repository.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 5 |
| P-2 | Analysis repeatable | not enough detail to tell | A-03; Topic 1 |
| P-3 | Uncertainties stated | departs | A-04; Topic 5 |
| P-4 | Assumptions propagated | departs | B-04; Topic 4 |
| P-5 | Effect absent above Tc | departs | Topic 3; D-01 |
| P-6 | Alternatives tested | departs | D-01, E-08 |
| P-7 | Processing stated | departs | Topic 1 |
| P-8 | Robust to processing | not enough detail to tell | Topic 1 |
| P-9 | Conclusions match results | departs | C-05, F-01 |
| P-10 | Consistent conditions | not enough detail to tell (Fig. 2); departs (Fig. S19) | B-07; Topic 2 |
| P-11 | Numbers recomputable | departs | C-01, C-03 |
| P-12 | Figures match text | departs | A-05, C-03, E-06 |
| P-13 | Replication | not enough detail to tell | Topic 5 |
| P-14 | Scatter against errors | departs | C-05 |
| P-15 | NV resonance condition | not enough detail to tell (Fig. 2); departs (Fig. S19) | B-07; Topic 2 |
| P-16 | Fringe reading unambiguous | departs | D-01; Topic 1 |
| P-17 | λ_L consistency | departs | B-04, C-06 |
| P-18 | Anisotropy consistency | departs | B-06 |

## Effect on verdicts

No verdict changed in Phase 5. Phase 7 revised several (see 07_verification.md).
