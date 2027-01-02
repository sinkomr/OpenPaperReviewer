# 05 Methods

## Topic 1: Transport characterization and the topological gap protocol

**What the paper does.** Localization length from 14 wires (Fig. 3(b)); TGP on one 3 µm test wire (Fig. 3(c,d)).

**What standard practice requires.** Both-junction data over cutter settings, a gap map and device statistics, as in [C-002].

**Assessment.** Gap: no gap-magnitude map; the displayed cut lacks a right-end zero-bias peak; one test wire; no lever arm.

**Claims affected.** B-01 to B-05, E-02.

**What would close it.** Gap map, both-junction cuts per cutter setting, several wires.

## Topic 2: rf spectroscopy and extraction of E_M

**What the paper does.** Parity injection from one dot, readout at the other, up to 15 transitions, both directions (Figs. 4, 5).

**What standard practice requires.** A stated noise floor, lever-arm calibration and threshold robustness [C-003].

**Assessment.** Sound in design (reversing roles of the dots and using non-local injection are good built-in checks). Gap: lever arm from simulation without uncertainty; resolution estimated rather than measured; no threshold variation; positive bias of a shift magnitude near zero.

**Claims affected.** C-01 to C-07, E-12.

**What would close it.** Null measurement of the shift estimator; measured lever arm; thresholds varied.

## Topic 3: Parity time traces and dwell statistics

**What the paper does.** 200 ms integration, two-threshold classification, pooled dwell histogram, exponential fit (Fig. 6(d,e)).

**What standard practice requires.** Goodness of fit on the intervals, censoring treatment, between-trace spread, stated field and temperature; compare [C-001], [C-003].

**Assessment.** The hysteresis thresholding is a sound guard against drift. Gap: single-exponential fit does not describe the plotted histogram (D-03); ±1 s is fit error only; conditions of the run unstated.

**Claims affected.** D-02 to D-05, E-06, E-11.

**What would close it.** Per-trace statistics, unbinned likelihood with censoring, mixture or rate-drift test.

## Topic 4: Interferometry and parity control

**What the paper does.** Square-wave injection via QD4 with flux maps (Fig. 6(b,c)).

**What standard practice requires.** Flux period against loop area and a null at minimum visibility [C-003].

**Assessment.** Sound: the driven signal vanishes between flux maxima and the period matches h/2e. Gap: the long traces have no corresponding flux null.

**Claims affected.** D-01, D-02, D-06.

**What would close it.** Long traces at several flux values with injection off.

## Topic 5: Comparison design and attribution

**What the paper does.** Compares with earlier Al devices [C-001], [C-003].

**What standard practice requires.** A comparison changing one factor, or a statement of what else changed.

**Assessment.** Gap: superconductor, substrate, well, layout and possibly setup changed together; shielding alone can change quasiparticle density strongly [C-007].

**Claims affected.** E-01, E-02, E-08, E-09, E-10.

**What would close it.** Al/Pb pairs of one layout in one setup.

## Topic 6: Availability

**What the paper does.** No data or code statement.

**What standard practice requires.** Data for main results and analysis code or equivalent detail.

**Assessment.** Gap. Dwell intervals, raw traces and TGP data are not available; the review's readings of Figs. 3, 5 and 6 are from raster images.

**Claims affected.** D-03, D-04, B-03.

**What would close it.** Deposit traces, dwell lists, conductance data and analysis scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code | departs | Topic 6 |
| P-2 | uncertainties carried through | departs | D-04; Topic 2 |
| P-3 | controls present | not enough detail to tell | D-02, E-08; Topic 4 |
| P-4 | alternatives tested | departs | D-05, E-08 |
| P-5 | thresholds robust | departs | C-07 |
| P-6 | evidence matches tier | departs | E-01, D-05 |
| P-7 | conclusions match results | departs | C-08, E-11 |
| P-8 | limits and records | complies | E-06; E-12 |
| P-9 | consistency, recomputation | departs | E-13; Fig. 4 caption |
| P-10 | figures match text | departs | B-03, D-03 |
| P-11 | sample counts | departs | B-05, E-15 |
| P-12 | scatter against fit | departs | D-03 |
| P-13 | TGP disclosure | departs | B-01 to B-04 |
| P-14 | E_M resolution shown | departs | C-02, C-04 |
| P-15 | dwell analysis | departs | D-03, D-04 |
| P-16 | flux period | complies | D-01 |

## Effect on verdicts

No verdict changed.
