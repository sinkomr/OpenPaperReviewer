# Phase 5: Methods deep-dive

## Topic 1: Structure and composition

**What the paper does.** XRD, TEM, TGA, EDX, pycnometry (§2.1, S1–S2).

**What standard practice requires.** Independent spacings agree or the difference is explained.

**Assessment.** Sound for XRD and composition: spacings reproduce, and TGA losses match the formulas. Gap: TEM periods are 9–27 % below XRD and unexplained.

**Claims affected.** A-02, A-03, A-04.

**What would close it.** XRD under vacuum and a stated TEM calibration.

## Topic 2: Cross-plane photoacoustic measurement

**What the paper does.** Fits e and D from phase against frequency for 1–3 µm films, then reports k = ρc_pD (S2.4, S2.6).

**What standard practice requires.** Fitted e and D consistent with ρc_p, or the discrepancy carried into k; e = √(kρc_p) and D = k/(ρc_p) by definition.

**Assessment.** Gap. The implied ρc_p differs from the measured one by up to 29 %, and only one fit (MegHc) is shown. Thermal contact resistance is stated negligible; a film resistance of order 3 × 10⁻⁶ m² K W⁻¹ against typical metal-film contacts near 10⁻⁸ supports that (typical value from established knowledge, not checked in this run).

**Claims affected.** B-02, B-03, D-07, D-09.

**What would close it.** Fit sensitivities and covariance, fits for all films, a reference film, the raw phase data.

## Topic 3: In-plane lock-in thermography

**What the paper does.** 2 Hz, vacuum, carbon coating, slope-product correction (S2.3).

**What standard practice requires.** Loss compensation and a thermally thin film.

**Assessment.** Sound as described. Films < 30 µm with D ≥ 0.48 mm²/s cross through-thickness in about 2 ms or less against a 0.5 s period. No reference sample or repeat count is given.

**Claims affected.** B-01.

**What would close it.** Number of films and runs, and a reference foil.

## Topic 4: Hydration state across techniques

**What the paper does.** D∥ in vacuum on free-standing films; D⊥ in He on films on glass; BLS at 50 ± 5 % RH; XRD conditions unstated (S1–S3).

**What standard practice requires.** Quantities that are correlated or modelled together are measured in one stated hydration state, for hydrophilic films.

**Assessment.** Gap. The interlayer cation is hydrophilic (p. 5) and d, φ, k and v may all depend on water content. The size of the effect for these films is not known.

**Claims affected.** B-04, C-04, D-07 (no verdict rests on it alone).

**What would close it.** XRD and BLS in vacuum or dry gas, or k at controlled humidity.

## Topic 5: BLS and elastic analysis

**What the paper does.** Several geometries, refractive indices fitted, five-constant Christoffel fit (S3).

**Assessment.** Sound; the constants and moduli recompute. Caveats: oblique coverage to about 37°, one in-plane point for some modes, 90A values not tabulated.

**What standard practice requires.** Coverage enough to fix all constants, with stated errors.

**Claims affected.** C-01, C-02.

**What would close it.** A table of measured frequencies by geometry.

## Topic 6: Resistor modelling and power laws

**What the paper does.** Parallel and series formulas with k_Meg = 0.181; power-law fits pooling different compositions (§3).

**What standard practice requires.** Model inputs varied, uncertainties propagated, and a model tested with more points than it has free values. Ref 24 fits a series model across a composition series [C-001].

**Assessment.** Gap: one composition each for MegIl and MegKe, k_Meg fixed, errors from k∥ or k⊥ only, exponents not separable from composition.

**Claims affected.** C-05, C-06, D-02, D-03, D-07, D-09.

**What would close it.** A gallery-height series per silicate and k(T).

## Topic 7: Availability and replication

**What the paper does.** Supporting Information is included. No data or code statement; no counts of films or repeats.

**What standard practice requires.** Data for the headline results available [C-010], and the number of independent samples stated.

**Assessment.** Gap: the k⊥ problem cannot be resolved without the phase data.

**Claims affected.** none changes verdict.

**What would close it.** Deposit LIT, PA and BLS data; state replication.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data availability | departs | Topic 7 |
| P-2 | analysis reproducible | not enough detail to tell | Topic 2; C-05 |
| P-3 | uncertainties stated | complies | B-01, B-02 |
| P-4 | propagation into derived values | departs | D-03, D-07 |
| P-5 | calibrations | not enough detail to tell | Topics 2, 3 |
| P-6 | controls | departs | B-08, D-10 |
| P-7 | alternatives tested | departs | C-05, D-10, D-13 |
| P-8 | processing described | complies | Topics 3, 5 |
| P-9 | robustness to analysis choices | departs | B-02, D-07, D-09 |
| P-10 | conclusions match results | departs | D-02, E-02 |
| P-11 | independent support | departs | C-05, D-02 |
| P-12 | values within limits | complies | B-01, C-02 |
| P-13 | consistency of samples and values | departs | A-04, A-07, E-03 |
| P-14 | numbers recompute | complies | A-05, C-02, D-07 |
| P-15 | figures match text | departs | A-07, B-07, C-01 |
| P-16 | separate panels, separate data | complies | Figs. S4, S7, S10 show different data on visual inspection at page resolution |
| P-17 | replication stated | departs | Topic 7 |
| P-18 | scatter against errors | not enough detail to tell | C-04, D-01 |
| P-19 | effect sizes with uncertainty | departs | D-06 |
| P-20 | LIT losses | complies | Topic 3 |
| P-21 | PA self-consistency | departs | B-03 |
| P-22 | equivalent films and hydration | departs | Topic 4 |
| P-23 | BLS coverage | complies | Topic 5 |
| P-24 | interlayer conductivity sensitivity | departs | D-07 |

## Effect on verdicts

No verdict changed.
