# Phase 5: Methods deep-dive

## Topic 1: X-ray reflectivity and fitting

**What the paper does.** Measured curves fitted in X-Ray Calc with a two-layer period (Sec. 5-6, Fig. 5a); the reference with thickness distributed through the stack.

**What standard practice requires.** The fit yields thickness, density and roughness per layer [C-008][C-007]; these are reported, with wavelength and instrument.

**Assessment.** Periods: sound. A refraction-corrected peak-position fit made in this review (Cu K-alpha assumed; positions read from Fig. 5a) gives 6.863, 8.256, 6.700 and 6.815 nm for reference, runs 2, 4, 5, against 6.854, 8.254, 6.695, 6.796. Gap: no wavelength, instrument, layer densities, roughnesses, fit uncertainties or goodness of fit, so layer thicknesses, Gamma and rates cannot be judged. S6.6 says several fitted widths exceed the layer they bound, which shows the interface model is not physical in those fits. Visible misfit remains between the 4.5° and 8° minima in Fig. 5a.

**Claims affected.** C-02, D-01, D-02, D-06.

**What would close it.** A table of all fitted parameters with uncertainties and the fit files.

## Topic 2: Controls and design

**What the paper does.** Scores against the target with a historical reference; the human-written control was planned and not deposited (Sec. 6).

**What standard practice requires.** A concurrent reference deposition to separate recipe, software and chamber effects.

**Assessment.** Gap, stated by the paper for the recipe and format question. It also leaves the 20% initial error unexplained.

**Claims affected.** B-02, B-03, E-02.

**What would close it.** Human recipe in current software, same sessions.

## Topic 3: Rate calibration and correction

**What the paper does.** Rates from historical multilayer fits (Table S2); then a rate and dead-time model from runs 2-3 (Sec. 7.3).

**What standard practice requires.** Several dwell times per material to separate rate from offset (unverified judgement; algebra).

**Assessment.** Gap: one bilayer dwell per material for three unknowns (the adhesion dwell was not used and disagrees with the rule); Ru part contradicted by runs 4-6. The single-film check (run 6) is a sound and useful measurement.

**Claims affected.** D-01, D-04, D-05.

**What would close it.** Single-material films at three or more dwells.

## Topic 4: Replication and uncertainty

**What the paper does.** One replicate pair at the first recipe (0.8%); three historical reference runs (1.7%); none at the corrected recipes.

**What standard practice requires.** Uncertainty on reported quantities [C-011] and replicates before differences are attributed.

**Assessment.** Gap for the 2.26% to 0.79% step and the pass margin of run 4; sound for the 20% offset.

**Claims affected.** C-04, C-05, D-04.

**What would close it.** Repeats of runs 4 and 5; uncertainty on d.

## Topic 5: Protocol, provenance and record keeping

**What the paper does.** Pre-stated metric, scoped agent credential tested for refusal (S6.4), amendments logged (S6.2), decisions tabulated (Table S4).

**What standard practice requires.** A dated record of the pre-registration and disclosure of departures.

**Assessment.** Largely sound and unusually detailed. Gaps: no time-stamped record shown; profiler screen overridden in runs 4-5; measurement files appear to sit in the agent's writable project.

**Claims affected.** A-04, B-04, B-06.

**What would close it.** Publish the logged record.

## Topic 6: Availability

**What the paper does.** Curves "available from the corresponding author"; recipes and logs on reasonable request.

**What standard practice requires.** Deposit data and code in a repository [C-012].

**Assessment.** Gap. The agent-written recipes, the object of study, are not published.

**Claims affected.** A-01, E-02.

**What would close it.** Repository with recipes, instructions, logs, curves and fit files.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | public data and recipes | departs | Topic 6 |
| P-2 | fit analysis described | not enough detail to tell | Topic 1 |
| P-3 | uncertainties stated | departs | Topic 4 |
| P-4 | uncertainties propagated | departs | D-04 |
| P-5 | calibrations described | not enough detail to tell | Topic 3 |
| P-6 | concurrent control | departs | B-02, Topic 2 |
| P-7 | protection against expectation | not enough detail to tell | A-04, B-04 |
| P-8 | alternatives tested | departs | B-02, D-01 |
| P-9 | raw data and processing shown | complies | Fig. 5a; Topic 1 |
| P-10 | evidence proportionate | departs | D-01, D-04 |
| P-11 | numbers consistent | departs | E-01, E-04 |
| P-12 | replicates | departs | Topic 4 |
| P-13 | departures disclosed | complies | B-06 (disclosed in Table S4 only) |
| P-14 | periods from peaks, wavelength | departs | Topic 1 (wavelength unstated; periods agree) |
| P-15 | layer parameters reported | departs | Topic 1 |
| P-16 | enough dwells for parameters | departs | D-01 |
| P-17 | drift against tolerance | departs | C-05 |

## Effect on verdicts

No verdict changed.
