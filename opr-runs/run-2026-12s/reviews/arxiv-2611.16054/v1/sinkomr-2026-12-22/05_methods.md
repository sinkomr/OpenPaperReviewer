# Phase 5: Methods deep-dive

## Topic 1: Gap geometry

**What the paper does.** Separates x-ray heating from compression with a 200-µm gap (Fig. 1(a)) and probes at 10 ns.
**What standard practice requires.** Evidence that the probed state is uncompressed.
**Assessment.** Sound. A kinematic estimate supports it; the VISAR record is not shown.
**Claims affected.** A-01, A-02, B-08.
**What would close it.** Show a VISAR trace.

## Topic 2: Diffraction thermometry and its zero

**What the paper does.** Ambient shot before each drive shot, geometric distance correction, Le Bail fit with Gaussian peaks, Au expansion model (§II).
**What standard practice requires.** A verified reference lattice parameter and a model used within its data [C-001].
**Assessment.** Sound: ambient references per shot; reflections agree with each other. Gap: ambient values and patterns are absent; the drawn ambient lines in S1 and S2 sit about 0.2% in strain from the zero implied by the legends, across the whole temperature range; several values exceed the reference data.
**Claims affected.** B-01, B-02, B-03, B-06, C-03.
**What would close it.** Per-shot table of ambient and driven lattice parameters.

## Topic 3: Uncertainty and replication

**What the paper does.** Six terms in quadrature (§II B), plus about 100 K for asymmetric peaks (§II C).
**What standard practice requires.** A stated budget and replicates.
**Assessment.** Gap: no term values; 1% volume does not equal 100 K; no irradiance uncertainty; few repeated conditions; no shot count.
**Claims affected.** B-04, B-07, C-05, D-07.
**What would close it.** Budget table, shot table, repeat shots.

## Topic 4: Depth gradients and phase identification

**What the paper does.** Quotes one volume-averaged temperature; marks solid+liquid shots.
**What standard practice requires.** A stated criterion for liquid and a treatment of the depth profile.
**Assessment.** Gap: no criterion; symbols and text disagree (Fig. 3 against §III A; Fig. 4 inset against main panel); gradients not modelled.
**Claims affected.** B-05, C-06, D-06, D-07.
**What would close it.** Stated liquid criterion; depth-profile fit.

## Topic 5: Gap-correction modelling

**What the paper does.** MCNP and two analytic emission laws; states that spectrum and angular distribution are assumed.
**What standard practice requires.** Assumptions declared and cross-checked.
**Assessment.** Sound. Two methods agree; Eq. (2) checks numerically; limits are stated. No measured spectrum.
**Claims affected.** E-01 to E-04.
**What would close it.** Gap scan or spectrometer data.

## Topic 6: Availability

**What the paper does.** No data or code statement.
**What standard practice requires.** Data and analysis detail for the main results.
**Assessment.** Gap: no shot list, raw patterns for most shots, MCNP input or fits.
**Claims affected.** B-01, B-07, C-02.
**What would close it.** Deposit patterns, shot table and MCNP input.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 6 |
| P-2 | Analysis repeatable | not enough detail to tell | Topic 2 |
| P-3 | Uncertainty components | departs | B-07; Topic 3 |
| P-4 | Uncertainty propagation | departs | B-04 |
| P-5 | Calibrations described | complies | Topic 2 (detector, spectrum); laser energy calibration not described |
| P-6 | Null comparisons | complies | C-01, C-02 |
| P-8 | Alternatives tested | not enough detail to tell | A-01, D-09 |
| P-10 | Second line of evidence | complies | D-01 (liquid scattering) |
| P-11 | Conclusions match results | departs | F-01, D-07, F-07 |
| P-12 | Values beyond limits | departs | B-02 |
| P-13 | Processing described | not enough detail to tell | Topic 4 |
| P-14 | Reference data shown | departs | B-01 |
| P-15 | Processing robustness | not enough detail to tell | B-04 |
| P-16 | Number of shots | departs | Topic 3 |
| P-17 | Effect sizes with uncertainty | complies | §III |
| P-18 | Exclusions | departs | C-05 |
| P-19 | Scatter against bars | departs | B-07 |
| P-20 | Consistency of values | departs | C-06, D-06, E below |
| P-21 | Numbers recompute | departs | A-04, B-04 |
| P-22 | Figures match text | departs | B-01, D-07 |
| P-23 | Separate panels, separate data | complies | S1 and S2 curves differ |
| P-24 | Reference model range | departs | B-03 |
| P-25 | Reference lattice verified | not enough detail to tell | B-01 |
| P-26 | Stress state | not enough detail to tell | not discussed; reflections agree (B-01) |
| P-27 | Depth gradients | departs | B-05 |
| P-28 | Irradiance uncertainty | departs | B-07 |
| P-29 | Source spectrum | departs | E-01 (stated by the paper) |

Further consistency points under P-20: Fig. S2 gives r324 at 1.91e13 W/cm2, above the 1.2e13 maximum (Fig. 3 places it near 1.19e13); §IV gives 352 K (ΔT 54) where Fig. 3 and S2 give 355 K (ΔT 57).

## Effect on verdicts

No verdict changed in Phase 5. Phase 7 changes are logged in 07_verification.md.
