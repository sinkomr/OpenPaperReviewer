# Phase 5: Methods deep-dive

## Topic 1: Tracking and linking

**What the paper does.** TrackMate LoG detection and LAP linking with a ~50 µm maximum jump; 500 frames in 50 s (pp.14-15).

**What standard practice requires.** A linking limit matched to the per-frame step and density, with some validation, since dense fields are a known difficulty [C-005].

**Assessment.** Gap. The step is about 3 µm per frame; the limit is about 18 steps. No validation is shown.

**Claims affected.** A-04, B-03.

**What would close it.** Track-length statistics, a manually checked sample, and P_R for a small link limit.

## Topic 2: Event definition and incoming angle

**What the paper does.** Events: entry into a 5 µm zone, then ≥1 s along the edge; θin from a 0.2 s velocity starting at entry (Fig. 1b, pp.3, 15). Initial points follow Supplementary Note 2.

**What standard practice requires.** A selection rule that separates independent arrivals from returns of the same cell, and a test of robustness to the rule.

**Assessment.** Gap. 0.2 s at 28 µm/s is 5.6 µm of travel, more than the zone width, so θin can include wall-induced turning. A wall-following cell that leaves and re-enters the zone would count again at a grazing angle. The measured reversal depends on |θin| > 60° events. Unsupplied Note 2 may answer part of this.

**Claims affected.** B-03, D-02, D-03, D-04.

**What would close it.** Require arrivals from beyond a larger distance, measure θin before entry, and report P_R against these choices.

## Topic 3: Statistics and replication

**What the paper does.** Pooled fractions and histograms without counts or intervals.

**What standard practice requires.** Number of independent experiments and cells, and intervals that respect repeat events.

**Assessment.** Gap. Event counts recovered from Fig. 2 are 458 to 1374. Under independence: P_R = 0.537 (0.49-0.58), 0.580 (0.55-0.61), 0.523 (0.50-0.55), 0.438 (0.40-0.48). The difference between C = 0.8 and 3.6 is solid (z = 6); individual departures from 0.5 are small.

**Claims affected.** A-05, B-01, B-03, D-01.

**What would close it.** Per-experiment values and a bootstrap over cells.

## Topic 4: Model and simulation

**What the paper does.** Exact circle geometry (Eqs. 1-3, 15) and 2D active Brownian simulations (Eq. 9).

**Assessment.** Sound. The analytical results agree with an independent Monte Carlo, and Fig. 4b is reproduced from the stated equations. Limits: single radius, one Dr, uniform initial conditions, v0 = 25 µm/s against a measured 28.

**Claims affected.** C-01 to C-07.

**What would close it.** Average over the measured radius distribution and initial conditions.

## Topic 5: Data and supplementary availability

**What the paper does.** Data and code on request; supplementary notes not in the arXiv posting.

**Assessment.** Gap. Event lists and Note 2 are needed to check the central analysis.

**Claims affected.** A-03, D-03.

**What would close it.** Deposit event tables (width, experiment, track id, wall, d0, θ0, θin, direction).

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code available | departs | Topic 5 |
| P-2 | uncertainties on results | departs | Topic 3, B-01 |
| P-3 | null or control condition | not enough detail to tell | B-01; no per-wall or flow check shown |
| P-4 | alternatives tested by measurement | departs | D-02, D-04 |
| P-5 | event selection described, robust | not enough detail to tell | Topic 2 |
| P-6 | conclusions match results | departs | E-04 |
| P-7 | text agrees with figures | departs | B-05, B-08, C-07, D-05 |
| P-8 | sample size and replicates | departs | Topic 3 |
| P-9 | linking validated | departs | Topic 1 |
| P-10 | simulation reproducible | complies | C-04 |
| P-11 | handedness matches literature | complies | A-01 |

## Effect on verdicts

No verdict changed.
