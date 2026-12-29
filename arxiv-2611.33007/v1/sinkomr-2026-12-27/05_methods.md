# Methods deep-dive

## Topic 1: Imaging, PIV and segmentation

**What the paper does.** 10× and 20× imaging, PIV flow field as proxy for orientation, area-fraction map by binarizing, threshold at 1.5× the time average, ellipse fit (pp. 11–12).

**What standard practice requires.** PIV window, overlap and validation stated; velocity bias in disordered or sparse regions considered [C-010, unverified].

**Assessment.** Gap for speed magnitudes and the area-fraction formula. The stream-angle measurement is sound: it combines an area-based mask with an independent flow direction.

**Claims affected.** A-03, A-05, A-11.

**What would close it.** Window parameters, particle tracking in dilute regions, the area-fraction formula.

## Topic 2: Controls and the phase-separation design

**What the paper does.** Steady-state images at one voltage and frequency and φ0 ≈ 0.17–0.22.

**What standard practice requires.** Onset and control-parameter dependence to establish a phase separation [C-011, unverified].

**Assessment.** Gap. No time evolution, series, repeat-cell count or control for electrode inhomogeneity or electrohydrodynamic flow.

**Claims affected.** A-09, A-10, D-01.

**What would close it.** Switch-on time lapses, density and voltage series, several cells, flow tracers.

## Topic 3: Statistics and uncertainty

**What the paper does.** 4 streams; values with ± (p. 3); exponent in Fig. 3i without uncertainty.

**What standard practice requires.** Unit of replication and meaning of ± stated.

**Assessment.** Gap, but the stream-angle conclusion does not depend on precision.

**Claims affected.** A-03, A-04, A-06, B-10.

**What would close it.** Per-stream values, frame counts, number of cells.

## Topic 4: Mapping the experiment onto the model

**What the paper does.** Estimated dipoles, frictions and Dr (S1, Table I); φ0 = NA/L² with A not given.

**What standard practice requires.** Measured free-particle speed and noise, and experimental points marked on the model's phase diagram.

**Assessment.** Gap. Sound: the friction estimate recomputes. The dimer Dr is assumed, how v0 was obtained is not stated, and at the quoted experimental (φ0, v0) Fig. 3g shows no streams.

**Claims affected.** B-01, B-13, D-01.

**What would close it.** Dimer tracking for v0 and Dr, dimer area, a simulation at the measured point.

## Topic 5: Coarse-graining and linear stability

**What the paper does.** BBGKY closure with g(r,φ,θ) from simulations, gradient and Fourier truncation, adiabatic elimination (S3, S4).

**What standard practice requires.** All coefficients given; linearisation consistent with the equations; correlation input from the state being tested [C-003, C-004].

**Assessment.** Sound in structure, and the friction, P′ and isotropic-state results hold. Gaps: b undetermined though it enters B; denominator in S.69a inconsistent with Eqs. (4), (5); g from possibly phase-separated states.

**Claims affected.** C-01, C-04, C-05, C-07, C-08, C-09.

**What would close it.** Correct S.68–S.71, state b, sensitivity of B to b and to the state used for g.

## Topic 6: Availability

**What the paper does.** Cites a Zenodo DOI.

**What standard practice requires.** A resolvable deposit with raw data and code.

**Assessment.** Gap: the DOI is not registered [C-009]; movies could not be obtained.

**Claims affected.** E-01, A-07, A-08, B-07.

**What would close it.** Publish the record.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code obtainable | departs | E-01; Topic 6 |
| P-2 | Analysis steps repeatable | departs | A-11, C-09; Topic 1 |
| P-3 | Meaning of ± and units | not enough detail to tell | A-03, A-06; Topic 3 |
| P-4 | Calibration into model mapping | departs | B-01, B-13; Topic 4 |
| P-5 | Comparison without streams | departs | A-10; Topic 2 |
| P-6 | Ordinary alternatives tested | departs | A-10, D-01; Topic 2 |
| P-7 | Processing choices change result | not enough detail to tell | B-09, C-09 |
| P-8 | Conclusions match results | departs | B-13, D-01, D-06 |
| P-9 | Evidence for tier-3 claims | departs | D-02, D-03 |
| P-10 | Consistency of conditions and values | departs | B-12, A-08, B-04 |
| P-11 | Numbers and equations recompute | departs | C-05, B-03 |
| P-12 | Sample selection disclosed | not enough detail to tell | A-01, A-06; Topic 3 |
| P-13 | PIV velocity bias between phases | not enough detail to tell | A-03; Topic 1 |
| P-14 | Phase separation demonstrated | departs | A-10; Topic 2 |
| P-15 | Stability analysis complete, consistent | departs | C-01, C-04, C-05; Topic 5 |
| P-16 | g from the tested state | not enough detail to tell | C-07; Topic 5 |

## Effect on verdicts

No verdict changed.
