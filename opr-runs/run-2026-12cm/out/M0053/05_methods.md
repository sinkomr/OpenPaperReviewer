# Phase 5: Methods deep-dive

## Topic 1: Samples and where the current flows

**What the paper does.** One Al2O3 film per orientation, sputtered at 670 °C on annealed SrTiO3 (p. 3). Carriers beyond the interface are assumed to "overflow" into the bulk (p. 8).

**What standard practice requires.** A processed substrate without the film, or removal of substrate, to locate the conduction; reduced SrTiO3 can conduct through its whole thickness [C-001].

**Assessment.** Gap. No control, no depth measurement, no substrate thickness. The two-dimensional analysis of every mechanism depends on this.

**Claims affected.** A-05, A-07, B-07, B-10, B-12, C-12.

**What would close it.** Identically processed bare substrates, back-thinning, quantum oscillations at several angles, several films per orientation.

## Topic 2: Background subtraction and WAL fitting

**What the paper does.** Subtracts (k²B² + a²)^0.5 − a and fits the remainder with HLN times a free α (pp. 4–6).

**What standard practice requires.** A signal of quantum size and a diffusive regime [C-002, C-004].

**Assessment.** Gap. The residual is about 10⁵–10⁶ G0 and l/Lso is about 10³. Fit ranges and uncertainties are not stated; no other background is tried. The data themselves (Fig. 2) are clear.

**Claims affected.** B-01 to B-11.

**What would close it.** Raw and subtracted curves together, alternative backgrounds, and a multiband orbital fit of ρxx and ρxy jointly.

## Topic 3: Parallel-field and tilted-field measurements

**What the paper does.** Rotates the sample in an x–z plane containing the current (Fig. 6b), so θ1 = 90° is field along current. Fits Δσ// with Eq. (4).

**What standard practice requires.** The regime conditions of the source theory [C-002], and classical alternatives for a thick conductor [C-005, C-008].

**Assessment.** Gap for the interpretation; the angle sweeps themselves are dense, smooth and consistent with the field sweeps at 2 K. Parallel MR at 10 K differs between Fig. 7a and Fig. S4b.

**Claims affected.** C-03, C-05 to C-11, C-13, C-14.

**What would close it.** Field both along and across the current at all temperatures, contact-geometry variation, stated free parameters.

## Topic 4: Planar Hall analysis

**What the paper does.** Averages Rxy over ±B, fits Rxy and Rs separately with angular offsets (pp. 14–16).

**What standard practice requires.** The two amplitudes agree where symmetry ties them (isotropic film, or a threefold (111) surface); on a fourfold (001) surface they may differ and are fitted and reported separately. Artefacts are tested by contact permutation.

**Assessment.** Gap. The paper's model has one amplitude; the data differ from it by about 2 (S001, allowed by symmetry) and 13 (S111, not allowed by the surface symmetry). One current direction only.

**Claims affected.** D-05, D-07, D-08.

**What would close it.** Contact permutation (Onsager check), Hall-bar dimensions, several current directions.

## Topic 5: Uncertainties and reproducibility

**What the paper does.** Quotes fit values without uncertainties; no data or code statement.

**What standard practice requires.** Uncertainties carried into derived quantities; accessible data.

**Assessment.** Gap. Hall-bar dimensions, measurement current, film thickness, gas and pressure are also missing.

**Claims affected.** B-07, C-10 (verdicts rest on other grounds).

**What would close it.** Deposit raw curves and fit scripts; state the missing parameters.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and analysis repeatable | departs | Topic 5; claim A-01 |
| P-2 | Uncertainties propagated | departs | Topic 5 |
| P-3 | Bare-substrate control | departs | Topic 1 |
| P-4 | Alternatives tested | departs | Topics 1–4 |
| P-5 | Processing described and robust | departs | Topic 2 |
| P-6 | Independent evidence | departs | B-07, C-07 |
| P-7 | Values beyond limits | departs | B-07, B-01, C-07 |
| P-8 | Consistency of values | departs | C-03, A-06, D-03, C-13 |
| P-9 | Recomputable numbers | complies | B-07, C-10 arithmetic reproduces |
| P-10 | Number of samples | departs | Topic 1 |
| P-11 | Size of quantum correction | departs | B-01, C-07 |
| P-12 | Diffusive condition | departs | B-01, B-07 |
| P-13 | Parallel-field regime | departs | C-07, C-10 |
| P-14 | Conduction depth | departs | Topic 1 |
| P-15 | Planar Hall amplitude relation | departs | D-05, D-08 |

## Effect on verdicts

No verdict changed.
