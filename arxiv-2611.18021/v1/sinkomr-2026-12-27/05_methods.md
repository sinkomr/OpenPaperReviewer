# Methods deep-dive

## Topic 1: Cantilever calibration and pull-off protocol

**What the paper does.** Calibrates beams against a precision balance (Fig. 1c), uses one soft beam for most forces, runs four cycles on each of 50 pairs, and varies repeats, load, speed and dwell (Fig. 2).

**What standard practice requires.** A calibration consistent with beam theory or an explanation, and protocol sensitivity tests; direct pull-off of two grains on a cantilever is an established approach [C-001].

**Assessment.** Sound for the soft beam: its slope matches Eq. (1) with a plausible modulus and replicate beams agree. Sensitivity tests are a strength, though each is one contact of one coating. Gap: two calibration curves are about three times Eq. (1) for their labels, with a non-zero intercept.

**Claims affected.** A-02, A-03, A-04, B-01 to B-04.

**What would close it.** A table of beam dimensions, stiffness and zero offsets.

## Topic 2: Catapult kinematics

**What the paper does.** Releases the beam from a razor blade, stops it on a second blade, tracks at 24 000 fps and fits constant-acceleration segments (§4.1).

**What standard practice requires.** A velocity scale checked in frame, and control of other routes to separation; rebound-velocity analysis with a critical energy is used for wet impacts [C-002].

**Assessment.** Direct imaging of both grains is a sound design. Gaps: post-impact acceleration of 8.9 m/s² in the example; fibre rebound of about 137 µm; contact load and dwell before launch not stated.

**Claims affected.** D-01, D-03, D-04.

**What would close it.** Acceleration for every shot, a damped stop, and a fixed, stated preload.

## Topic 3: Threshold fit, uncertainty and statistics

**What the paper does.** Fits v_f = √(v_i² − v0²) and converts to E = m v0²/2.

**What standard practice requires.** A threshold defined on attach/detach outcomes with its width, and one stated uncertainty.

**Assessment.** The fitted values are reproducible from the plotted points (0.173, 0.347, 0.516 m/s as mean v_i² − v_f²), and the data separate the coatings clearly. Gap: they are means, not minima; the error bars and Δv disagree; mass per material is not given; shot counts for wet (16 plotted) and PEHA (21) are small and attached shots are not shown.

**Claims affected.** D-02, D-06, D-07, D-09, F-04.

**What would close it.** Detach probability against v_i, raw data, masses.

## Topic 4: Bridge model

**What the paper does.** Lumped cylindrical bridge with capillary force and a Maxwell stress (App. D).

**What standard practice requires.** A stated detachment or rupture criterion and parameter sensitivity.

**Assessment.** The limits of the interpolated stress are correct (I checked the lubrication and extensional limits and the non-dimensionalisation). Gap: no rupture criterion, so no finite escape velocity exists; the simulation window sets the reported value; panels a–c and d of Fig. D.11 appear to use different parameters.

**Claims affected.** E-04, E-05, E-06, E-02.

**What would close it.** Rupture length, code, and a parameter table per panel.

## Topic 5: Force against energy

**What the paper does.** Compares quasi-static force and launch energy on the same material batches.

**What standard practice requires.** Matching rate and contact history before attributing a difference to material physics.

**Assessment.** The non-unique relation is visible in the data. Gap: rates differ by 10³ to 10⁵, the interaction range is not measured, and no bulk property is measured.

**Claims affected.** E-01, E-02, F-05, F-06.

**What would close it.** Force–separation curves over a range of speeds; a flow test.

## Topic 6: Samples and availability

**What the paper does.** Describes coating and synthesis in appendices.

**What standard practice requires.** One consistent sample list and accessible data.

**Assessment.** Preparation of PEHA is detailed. Gaps: coating values differ between sections (100/110 nm, 140/200 nm upper limit, 196/199 µm); no data or code statement.

**Claims affected.** C-05, A-01.

**What would close it.** One sample table and a data repository.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code availability | departs | Topic 6 |
| P-2 | uncertainties on headline quantities | departs | D-07, Topic 3 |
| P-3 | calibrations consistent | departs | A-02, D-04 |
| P-4 | release by other causes | departs | D-03, Topic 2 |
| P-5 | alternatives tested | departs | E-02, F-05 |
| P-6 | fitting range and robustness | not enough detail to tell | D-02, C-05 |
| P-7 | evidence matches strong wording | departs | F-05, F-06 |
| P-8 | conclusions match results | departs | F-04 |
| P-9 | same samples and values | departs | C-05, B-03, Topic 6 |
| P-10 | numbers recompute | departs | A-02, E-05 |
| P-11 | figures match text | departs | B-03, A-02 |
| P-12 | independent units stated | not enough detail to tell | D-06, Topic 3 |
| P-13 | scatter fits uncertainty | departs | D-07, B-02 |
| P-14 | protocol tests per material | departs | B-04, Topic 1 |
| P-15 | threshold from boundary | departs | D-02 |
| P-16 | rupture distance in work estimate | departs | E-01 |
| P-17 | cutoff-free detach criterion | departs | E-04, E-05 |

## Effect on verdicts

No verdict changed.
