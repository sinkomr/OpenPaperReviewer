# Methods deep-dive

## Topic 1: Thickness gauging from frequency shift

**What the paper does.** 2D capacitance simulation of a uniform film, scaled to the measured full-fill shift of each phase (III, App. B, Table I).

**What standard practice requires.** A bare-resonator temperature baseline before the shift is read as thickness [C-001], the geometry, and an uncertainty that follows the slope of the calibration.

**Assessment.** Sound as a relative gauge: simulated and measured full-fill shifts agree to a few percent in three of four cases. Gaps: gap widths not given; handling of f0(T), about 2.5 MHz/K (Fig. 5), not described (Fig. 3a suggests it was removed); no inversion uncertainty; values reported where the curve is flat (1 nm, 10 to 100 µm); the solid-phase shortfall against simulation (measured/simulated 0.96 and 0.89) is not explained.

**Claims affected.** B-03, E-02, E-04, E-05, E-06, C-03.

**What would close it.** Publish widths, f0(T), frequency noise, and δt against t.

## Topic 2: Dosing and liquid dynamics

**What the paper does.** Metered doses at 26 K with continuous frequency tracking of two modes (Fig. 2a).

**What standard practice requires.** A temperature and pressure record alongside the trace, and the amount of gas admitted.

**Assessment.** The real-time trace is clear and shows distinct behaviours. Gap: no temperature or pressure record, no neon amount, only the differential mode shown, segments cut.

**Claims affected.** C-03, C-05, C-06, C-08.

**What would close it.** The uncut run with temperature, pressure and cumulative moles.

## Topic 3: Electrostatic tuning

**What the paper does.** DC sweeps of the centre pins; quadratic coefficient against inferred thickness (Fig. 2c).

**What standard practice requires.** A bare-cell sweep and a stated sweep rate; comparison of the size with a force balance, as done for helium [C-011].

**Assessment.** The thickness dependence of α, falling towards zero for thick films, argues against a purely intrinsic resonator effect. Gaps: no bare sweep, no magnitude estimate.

**Claims affected.** D-01, D-02, D-03.

**What would close it.** Bare sweep, up/down traces, and a capillary-plus-electrostatic estimate of Δt.

## Topic 4: Freezing statistics

**What the paper does.** Binned averages of liquid and solid thickness over two cooling rates (Fig. 3).

**What standard practice requires.** Number of trials, exclusions, a spread measure, and censored points marked.

**Assessment.** Showing every trial as a point is a strength. Gaps: counts, spread measure and error-bar definition absent; points piled at axis limits not explained; drive power not given although it changes freezing outcomes in a similar device [C-001].

**Claims affected.** E-02, E-05, E-06, E-07, E-08.

**What would close it.** Binned distributions with counts and a two-sample test.

## Topic 5: Quality factor and loss analysis

**What the paper does.** Loaded Q of two modes against thickness; participation-ratio model (Figs. 4, 6).

**What standard practice requires.** Fit model, background treatment and coupling Q [C-002]; a bare-cell reference on the same plot; a test separating loss channels [C-003].

**Assessment.** Two modes and a simulation-based test of the obvious dielectric explanation are sound. Gaps: fit method absent; hybrid coupling data not shown; no bare point; Fig. 5 and Fig. 4 differ for the differential mode.

**Claims affected.** B-02, F-01, F-03, F-05.

**What would close it.** Fitted traces, coupling Q, bare-cell Q from the same cooldown.

## Topic 6: Availability

**What the paper does.** No data or code statement.

**What standard practice requires.** Data for the main figures and the inversion code or parameters.

**Assessment.** Gap.

**Claims affected.** none directly.

**What would close it.** A repository with traces, per-trial values and the simulation inputs.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 6 |
| P-2 | Same values and ranges everywhere | departs | B-05, C-08, F-03 |
| P-3 | Factors recomputed from plots | departs | B-04, C-03, F-03 |
| P-4 | Figures show what text says | departs | F-02; other traces consistent (C-01) |
| P-5 | Null comparison per effect | departs | D-01, F-03; Topics 3, 5 |
| P-6 | Alternatives tested by measurement | departs | C-02, C-06, F-05 |
| P-7 | Conclusions matched to results | departs | C-08, G-02 complies |
| P-8 | Processing steps described | departs | Topic 1, Topic 5 |
| P-9 | Uncertainty and calibration | departs | B-03, E-05 |
| P-10 | Trials, exclusions, spread | departs | Topic 4 |
| P-11 | Bare-frequency temperature baseline | not enough detail to tell | B-03 |
| P-12 | Drive power and heating | departs | E-08 |
| P-13 | Inversion restricted to resolvable range | departs | B-03, E-06 |
| P-14 | Fit model and coupling Q | departs | B-02, F-01 |
| P-15 | All dielectric channels tested | not enough detail to tell | F-04, F-05 |

## Effect on verdicts

No verdict changed in this phase; Phase 7 changes are logged in 07_verification.md.
