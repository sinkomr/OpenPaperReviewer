# Phase 5: Methods deep-dive

## Topic 1: Interferometer and fringe analysis

**What the paper does.** Two Raman–Bragg pulses (or RB plus RF for vy), Fourier-transform phase retrieval (pp.2–3).

**What standard practice requires.** A description of the filter window, unwrapping and averaging, and a noise floor. Basis: general measurement practice (cards C-UNCERTAINTY, C-PROCESSING, C-CONTROLS); no further outside source.

**Assessment.** Sound in principle: the stationary null (Fig. 2a) and two known flows. Gap: unwrapping is needed (about 8.5 rad at 6.3 mm/s) and not described; no velocity noise or single-shot result.

**Claims affected.** A-01, A-02, A-03, B-04.

**What would close it.** State the processing chain; give rms apparent velocity per shot and after N shots on a stationary cloud.

## Topic 2: Calibration of rT, φRB and offsets

**What the paper does.** Pulse kinematics for rT (supplement); φRB from a boundary condition or zero mean; static offsets below 0.1 mm/s subtracted for vortices.

**What standard practice requires.** Uncertainty on rT and on the subtraction; reproducibility of the offset map. Basis: general measurement practice (cards C-UNCERTAINTY, C-PROCESSING, C-CONTROLS); no further outside source.

**Assessment.** Kinematics recompute (A-05). Parameter-free agreement in Figs. 4c and 7 (q = 2, 4) supports the scale. Gap: beyond about 16 µm the vortex signal is below the 0.1 mm/s bound quoted for the offset, and the offset's stability is not shown.

**Claims affected.** C-02.

**What would close it.** Show the offset map and its change between sessions; quote an rT uncertainty.

## Topic 3: Interaction phases

**What the paper does.** First pulse set to 0.69π so that µ↑ = µ↓ (supplement).

**What standard practice requires.** A measured check, for example a scan of T or density. Basis: general measurement practice (cards C-UNCERTAINTY, C-PROCESSING, C-CONTROLS); no further outside source.

**Assessment.** Algebra sound (A-04). No measurement varies T for the same flow. vy uses T = 0.5 ms, longer than ħ/µ.

**Claims affected.** A-04, A-06.

**What would close it.** Velocity of one vortex or rarefaction state at two or more T.

## Topic 4: Vortex preparation

**What the paper does.** Chopstick method, then merging (pp.4, 9).

**What standard practice requires.** Sequence, success rate, selection of shots, core images and hold times. Basis: general measurement practice (cards C-UNCERTAINTY, C-PROCESSING, C-CONTROLS); no further outside source.

**Assessment.** The single-vortex data are consistent with near-unit success. Gap: none of the sequences or rates is given; q = 3 reads about 2.7 quanta; multiply charged cores are not shown.

**Claims affected.** C-04, C-05, C-06.

**What would close it.** Report per-shot vortex counts and core images against hold time.

## Topic 5: Statistics and uncertainty

**What the paper does.** Means of 11, about 20 and about 300 shots.

**What standard practice requires.** Error bars or bands and exclusion rules. Basis: general measurement practice (cards C-UNCERTAINTY, C-PROCESSING, C-CONTROLS); no further outside source.

**Assessment.** Scatter between curves and points is small and consistent with heavy averaging; no uncertainty is given on any velocity or circulation.

**Claims affected.** B-02, B-03, C-03.

**What would close it.** Bootstrap bands over shots.

## Topic 6: Availability

**What the paper does.** No data or code statement.

**What standard practice requires.** Deposit of data and analysis code, or a statement. Basis: general measurement practice (cards C-UNCERTAINTY, C-PROCESSING, C-CONTROLS); no further outside source.

**Assessment.** Gap.

**Claims affected.** none.

**What would close it.** Release phase-retrieval code and the averaged fields with some raw interferograms.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | departs | Topic 6 |
| P-2 | Uncertainties carried to comparisons | departs | Topic 5; B-02 |
| P-3 | Calibrations described | complies | Topic 2 |
| P-4 | Stationary null shown | complies | A-01 |
| P-5 | Alternative phase sources measured | not enough detail to tell | Topics 2, 3 |
| P-6 | Processing steps described | departs | Topic 1 |
| P-7 | Raw interferograms shown | departs | Fig. 2 only; none for Figs. 3, 4 |
| P-8 | Evidence matched to claims | complies | A-01, B-01, C-01; C-05 departs |
| P-9 | Values consistent across paper | complies | A-05, B-06 |
| P-10 | Derived numbers recompute | complies | A-04, A-05, B-05 |
| P-11 | Shots and exclusions stated | departs | approximate shot numbers only |
| P-12 | Phase unwrapping described | departs | A-01 |
| P-13 | Finite shear and resolution limits | complies | A-02; C-03 |
| P-14 | Interaction phases accounted for | complies | A-04, A-06 |
| P-15 | Vortex success and stability shown | departs | C-04, C-05 |

## Effect on verdicts

No verdict changed.
