# Phase 5: Methods deep-dive

Eight topics. No measurement was made for this paper: the experimental inputs come from an earlier paper [15] (C-001), so the methods of this paper are the simulation, the search and the uncertainty handling.

## Topic 1: Experimental inputs (sensor shift, alpha_P)

**What the paper does.** Takes the TLF's gate-referred voltage shift from a flank-biased charge-sensor measurement of [15] and converts it with alpha_P = 0.053 eV/V (p. 3). Quotes "200 µV" once, in App. A (p. 7). Fig. 3 uses 20 and 50 µV only as assumed noise.

**What standard practice requires.** A constraint used in an inversion is given with a value and an uncertainty and its calibration is stated [C-001 for how the source treats it].

**Assessment.** Gap. The value and interval entering the acceptance rule are not given; the source says "approximately 200 µV" and shows tuning-dependent aliasing and thermal-broadening effects (Fig. S14 to S16); alpha_P is not found in the text of [15] that was read. The sensor shift is one of six constraints and removes the 6 eÅ solution in Fig. 8.

**Claims affected.** B-01, B-04, C-01, C-02, C-08, E-01.

**What would close it.** State the value, interval, tuning and sampling conditions of the sensor-shift input, and the alpha_P value with its uncertainty.

## Topic 2: Detuning lever arms from the earlier work

**What the paper does.** Quotes five lever arms with asymmetric 95 % bounds and summarises their extraction as detailed balance with a "linear fit" (p. 3).

**What standard practice requires.** Calibrations that come from a model fit are quoted with their model dependence and correlations [C-001].

**Assessment.** Sound for the values (all five match Table I of [15], arXiv version; B-02) and a gap for their use. The bounds come from a 12-parameter fit with a sensor-heating model and are marginal intervals treated as independent; three of five include zero; the full-rate fit in [15] fixes S and T1 at values outside the Table I intervals; the sign convention against simulation is not discussed.

**Claims affected.** B-02 (Supported), B-03, B-05, C-01, E-01.

**What would close it.** The joint confidence region of the five lever arms, and the search rerun with the fixed values used in the full-rate fit of [15]; a statement of the sign convention.

## Topic 3: Electrostatic simulation and device model

**What the paper does.** Self-consistent Schroedinger-Poisson simulation of an "exact device", with a semiclassical electron density (1D states in z, 2D Thomas-Fermi in xy) under accumulation gates, 18 electrons in the sensor dot, eps_r = 10 for the oxide, local mesh refinement and spline interpolation (pp. 2, 7 to 8).

**What standard practice requires.** The simulated geometry is documented to the accuracy that the claimed position needs, with its source and tolerances [C-002 notes localization is sensitive to the distance to screening metal and 2DEG].

**Assessment.** Gap in documentation, sound in method. The layer stack matches [15]; the paper does not say how the overlapping multi-layer gates, inter-gate oxide, gate thickness and gate edges (3 to 4 nm from the final cluster) are modelled or sourced; gate voltages are not given. The plane-capacitor estimate in C-01 gives about 3.2 eÅ from the P lever arm, consistent with the result, which supports the electrostatics at the order-of-magnitude level.

**Claims affected.** A-01, A-05, C-01, E-02.

**What would close it.** The geometry description, edge sources and sensitivity to edge shifts.

## Topic 4: TLF model and search space

**What the paper does.** A point charge hops between two close locations; three axis-aligned orientations; displacement 1 to 10 Å in 1 Å steps; positions on a 1 nm grid in x -200 to -10 nm, y 160 to 300 nm, z 0 to 79 nm, excluding the well and interfaces (p. 2).

**What standard practice requires.** The model class is wide enough that the data, not the model design, decide the conclusion; assumptions that control absolute localization (charge or dipole, orientation, distance to screening) are varied or justified [C-002].

**Assessment.** Gap. Orientation is discrete, the effective charge is fixed at e, the interfaces are excluded by design, and the grid pitch equals the stated sizes. The dipole range exceeds the measured range for alumina above about 3 eÅ [C-003]. A tilted dipole or fractional charge would trade against position and magnitude.

**Claims affected.** A-02, A-04, C-01 to C-04.

**What would close it.** Continuous orientation and effective charge, interfaces included, and a justification of the range from measured dipoles for ALD alumina.

## Topic 5: Acceptance rule and uncertainty propagation

**What the paper does.** A configuration passes if the simulated interval (from the numerical uncertainty) overlaps the experimental 95 % interval for each of six observables. Uncertainty sources: eps_r (10 to 8), electron number (16, 18, 20), mesh (3 % and 0.1 %) (p. 3, App. B).

**What standard practice requires.** A likelihood or chi-squared surface with a stated confidence region, with the main systematic inputs propagated [C-006 gives a probability density with 68 % and 95 % regions for a triangulation].

**Assessment.** Gap. The pass/fail intersection has no stated coverage (about 0.74 if six independent 95 % tests were required; unknowable here); the budget includes two inputs of small effect (Fig. 6) and leaves out gate geometry, thickness and permittivities; the relative deviation is taken at one linecut at the dot centre; the mesh test is for one plane. Depth resolution of 4 nm is not reachable from the P lever arm alone (E-02 estimate), so it leans on other gates and the proximity to a gate edge.

**Claims affected.** C-01, E-01, E-02, E-03.

**What would close it.** A chi-squared surface, the geometry perturbations and a stated region confidence.

## Topic 6: Validation with synthetic fluctuators

**What the paper does.** Five synthetic fluctuators; two uncertainty levels (50 µV and 1 µeV/mV; 20 µV and 0.1 µeV/mV) for the circled one; four more in App. D with the true location marked (pp. 3, 4, 8).

**What standard practice requires.** A known-answer test, including cases where the data come from a different model from the one searched, with the truth shown.

**Assessment.** Sound for a same-model known-answer test: in Fig. 7 the truth lies in or at the edge of the surviving set for all four cases and tighter inputs give smaller regions (D-03). Gap for robustness: no model mismatch, the truth is shown in Fig. 3 only as an arrow in panel (a), not on the results in (b) and (c), no synthetic case is placed at the real position, only two vertical cases support "generally more effective", and the horizontal cases leave regions of tens of nm with all dipole magnitudes.

**Claims affected.** D-02 to D-07, C-01.

**What would close it.** Mismatch tests, synthetic cases near the real position, and a table of lever arms per synthetic fluctuator.

## Topic 7: Internal consistency

**What the paper does.** Quotes 31 x 1 x 4 nm, x/y/z bounds and 3 to 4 eÅ in the abstract, introduction, results, conclusion and captions.

**What standard practice requires.** One value per quantity; figures that show what the text says.

**Assessment.** Sound for values (the same numbers recur; Fig. 2d matches the text; trap ratio 2.4 mV / 0.2 mV = 12 matches "an order of magnitude"; alpha_P x 200 µV = 10.6 µeV agrees with [15]'s step heights). Gaps: Fig. 6 does not state its dipole size; the Fig. 7 caption and App. D point to "Fig. 6(a)" and "Fig. 6(b)" where Fig. 3(a) and Fig. 7(b) are intended; the Fig. 4d counts imply about 95 % against 70 to 75 % detectability, not "much more likely" (D-05); references [19] to [36] are not cited in the text.

**Claims affected.** C-05, D-05, D-06.

**What would close it.** Correct the cross-references and state the Fig. 6 dipole size.

## Topic 8: Availability of data, code and supplementary material

**What the paper does.** Gives no data or code statement. The experimental inputs are in [15], whose data are "available from the corresponding author upon reasonable request" (C-001). No supplement.

**What standard practice requires.** A repository or a stated reason, and analysis detail sufficient to repeat [no outside source relied on].

**Assessment.** Gap. The search, the simulated observable maps, the interpolation and the acceptance rule cannot be repeated from the paper.

**Claims affected.** C-01, C-05, D-01.

**What would close it.** The simulated observable tables and the search code, or an equivalent description.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 8 |
| P-2 | Code or analysis detail | departs | Topic 8; A-01, D-01 |
| P-3 | Uncertainty on each headline quantity | departs | Topic 1, 5; B-04, C-01 |
| P-4 | Uncertainty carried through | departs | Topic 5; E-01 to E-03 |
| P-5 | Calibration described | not enough detail to tell | Topic 1; B-01 |
| P-6 | Known-answer or control comparison | complies | Topic 6; D-02 |
| P-7 | Analysis fixed in advance or disclosed (merged with P-22) | not enough detail to tell | Topic 4, 5 |
| P-8 | Alternatives tested | departs | Topic 4; C-02, C-04 |
| P-9 | Every processing step described | departs | Topic 2; B-03 |
| P-10 | Intermediate or raw data shown | departs | Topic 8; D-06 |
| P-11 | Robustness to processing choices | departs | Topic 5; E-03, E-04 |
| P-12 | Evidence matched to tier-3 claims | departs | C-01, C-02 |
| P-13 | Independent lines of evidence | departs | Topic 2; C-07, B-05 |
| P-14 | Conclusions matched to results | departs | C-04, D-04, D-05, F-06, F-07 |
| P-15 | Values beyond established limits | departs | A-04, C-03 |
| P-16 | Same quantity, same value | complies | Topic 7; C-05 |
| P-17 | Numbers recomputable | complies | Topic 7; C-08, D-05 (counts read from figure) |
| P-18 | Figures show what text says | departs | Topic 7; D-02, E-02 |
| P-19 | Separate measurements, separate data | complies | Topic 7; D-02 |
| P-20 | Sample size and unit of replication | departs | Topic 6; D-04 |
| P-21 | Effect sizes with uncertainty, not a threshold | departs | Topic 5; E-01 |
| P-22 | Merged with P-7 | not enough detail to tell | Topic 4, 5 |
| P-23 | Scatter and uncertainties compatible | not enough detail to tell | D-03 |
| P-24 | Simulated against measured values and a confidence region at the result | departs | Topic 5; C-01, E-01 |
| P-25 | Assumptions controlling localization varied or justified | departs | Topic 4; C-04, F-02 |
| P-26 | Searched dipole range matches measured dipoles | departs | Topic 4; A-04 |
| P-27 | Lever-arm extraction: heating, validity, sign | departs | Topic 2; B-03 |
| P-28 | Sensor shift free of aliasing and broadening, with an uncertainty | departs | Topic 1; B-04 |
| P-29 | Validation with model mismatch, truth shown | departs | Topic 6; D-02 |

## Effect on verdicts

No verdict changed in Phase 5. Phase 7 later changed D-02 and D-07 to Supported; see `07_verification.md`.
