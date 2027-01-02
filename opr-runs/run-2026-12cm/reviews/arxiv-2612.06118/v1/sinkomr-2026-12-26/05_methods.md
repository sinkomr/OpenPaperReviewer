# Phase 5: Methods deep-dive

## Topic 1: Independent recalculation of the theory

**What this review did.** It computed the stationary position correlation of a trapped sphere with Basset memory and added mass, from the roots of Ms² + γ√τf s^{3/2} + γs + K, and applied Gaussian regression directly to positions and velocities. Inputs: a = 3.4 µm, K = 78 µN/m (paper); sphere density 4200 kg/m³, acetone 0.32 mPa s and 790 kg/m³, 293 K (from [41], C-001).

**Assessment.** Sound. The black curves of Fig. 3 (2.6 pm at 0.75 µs, 384 pm peak), Fig. 4 (1.2e-22 m² at 1.5 µs, 2.9e-19 peak) and Fig. 5 (1.7e-23, 1.3e-19) are reproduced. The closed form equals the integral of Eqs. 27-28. The printed Eqs. 25, 30, C6 and B12 contain errors that the curves evidently do not share. Fitting the hydrodynamic trap theory of Clercx and Schram to data is reported by Huang et al. [C-003].

**Claims affected.** C-01, C-02, C-03, E-01.

**What would close it.** Release of the code.

## Topic 2: Velocity estimate and conditioning at short lags

**What the paper does.** A finite-difference velocity (stencil not stated); theory assumes instantaneous velocity; the first Fig. 3 points are attributed to the differencing.

**What standard practice requires.** Apply the same estimator to the model correlations, since a linear filter of a Gaussian process is computed exactly.

**Assessment.** Gap. [41] used an eighth-order difference [C-001]. This review modelled a central eighth-order stencil (an assumption): the conditional mean at 0.75-3 µs becomes 0.2-9 pm (ideal 2.6-17, data 0.55-15), and the 1-versus-3 variance difference becomes negative at 0.75 and 1.5 µs and about 5e-21 m² at 10.5 µs (ideal 1.2e-20, data close to ideal). So the estimator plausibly explains the sign of the short-time misses and the absent 0.75 µs points, but this model does not reproduce the data quantitatively, and the real processing (filter inversion, averaging to 750 ns, velocity rescaling) is not fully specified. With a ±3 µs stencil, predicted samples at lags of 3 µs or less also enter the conditioning velocities.

**Claims affected.** D-05, E-01, E-02.

**What would close it.** Theory curves computed with the actual estimator, and a signed linear plot including 0.75 µs.

## Topic 3: Controls and alternatives

**What the paper does.** Shows both signs of v(-6 µs) and compares with hydrodynamic theory.

**What standard practice requires.** A case where the effect should vanish.

**Assessment.** Sound in substance. The sign reversal is a useful internal check. This review tested the main alternative: a memoryless trapped sphere with the same mass, drag and stiffness, eighth-order differenced velocities and the same selection gives -0.3 to -7 pm (first-order: similar; second-order central: up to -29 pm), opposite in sign to the observed +370 pm. An empty-trap or shuffled null would still be worth showing.

**Claims affected.** D-04, E-05.

**What would close it.** Null analysis on shuffled conditioning signs.

## Topic 4: Uncertainty and statistics

**What the paper does.** Spread of six records (Fig. 3); blocking errors (Figs. 4-5); fitted a and K quoted with uncertainties.

**What standard practice requires.** Named error statistic, calibration uncertainty propagated to theory, correlated points acknowledged.

**Assessment.** Gap, minor. Bars in Fig. 3 are not defined beyond "variance". Theory has no band: ±0.1 µm in a changes the Fig. 4 curve by about 10 %, ±200 kg/m³ by about 7 %, ±4 µN/m in K by at most 5 % at long lags. Long-lag points are unconstrained. Event counts are not given.

**Claims affected.** D-01, D-03, E-01.

**What would close it.** Definition of bars, theory bands, counts.

## Topic 5: Reproducibility and availability

**What the paper does.** Points to a Dryad record of the earlier study; parameters and procedure partly in [41].

**Assessment.** Gap. Particle density, fluid properties, temperature, stencil, Δv and record length are not in this paper; no code. The Dryad record could not be opened from this run.

**Claims affected.** D-01, F-07.

**What would close it.** A parameter table and code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data available | not enough detail to tell | F-07 |
| P-2 | code or full description | departs | Topic 5 |
| P-3 | uncertainties stated | complies | Topic 4 |
| P-4 | calibration into theory | departs | Topic 4 |
| P-5 | calibration described | complies | ref [41], Topic 5 |
| P-6 | effect-absent case | complies (sign reversal) | Topic 3 |
| P-7 | protection from expectation | not enough detail to tell | Topic 4; theory has no parameters fitted to conditioned data |
| P-8 | alternatives tested | departs | Topic 3; D-04, E-05 |
| P-9 | processing described | departs | D-01, C-03 |
| P-10 | raw data available | not enough detail to tell | F-07 |
| P-11 | robustness to processing | departs | Topic 2 |
| P-12 | proportionate evidence | complies | D-02, E-02 |
| P-13 | second line of evidence | not applicable (one record, one technique) | Topic 3 |
| P-14 | conclusions match results | departs in part | E-03, F-03 |
| P-15 | established limits | complies | velocity variance 98 % of equipartition |
| P-16 | same values everywhere | departs | B-04; 98 % as std or variance (ref_41) |
| P-17 | formulas recomputable | departs | B-03, C-02, C-03 |
| P-18 | figures match text | departs | B-02, E-03 |
| P-19 | separate panels separate data | complies | Figs. 3-5 |
| P-20 | independent units stated | complies (6 records, 1 sphere) | D-03 |
| P-21 | effect sizes with uncertainty | complies | E-02 |
| P-22 | selection rules disclosed | departs | D-01 |
| P-23 | scatter against error bars | departs at short lags | E-01 |
| P-24 | estimator effect on conditioning | departs | Topic 2 |
| P-25 | detector noise in theory | departs | Topic 2, E-05 |
| P-26 | correlated errors | complies (records, blocking) | Topic 4 |
| P-27 | trapped hydrodynamic theory | complies for curves; printed formulas err | Topic 1 |

## Effect on verdicts

No verdict changed.
