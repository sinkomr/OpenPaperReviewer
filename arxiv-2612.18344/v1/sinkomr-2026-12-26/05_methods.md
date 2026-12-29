# Phase 5: Methods deep-dive

## Topic 1: Cap splits and their characterization

**What the paper does.** Three HDP wafers with different residual cap, from STEM/EDX of one site each; ALD wafers characterized in the supplement (Table 1, Fig. 1, p. 3-6).

**What standard practice requires.** Stated process difference for a split, incoming and final thickness with resolution (P-22, unverified judgement).

**Assessment.** Gap. The treatment that produced A1-A3 is not given, and thicknesses are upper bounds only. Sound: direct imaging with elemental profiles of all three HDP wafers.

**Claims affected.** A-01, A-04, A-06, C-02.

**What would close it.** Process split table; measured cap thickness with uncertainty at several sites.

## Topic 2: Percolation fits

**What the paper does.** sigma_xx fitted to a percolation form (Figs. 2d, 5d, 6d-e); no equation, exponent, window or uncertainty is given.

**What standard practice requires.** Exponent (2D value about 1.31) [C-002] and one density window for all devices compared, as the earlier work on this flow did [C-001].

**Assessment.** Gap. In Fig. 2d the A3 fit spans a different window and starts at a higher density than A1 and A2; this alone produces its higher np (Phase 7 refit). Differences of 1e10 cm-2 are interpreted without error bars.

**Claims affected.** C-02, C-03, C-05, E-06, F-03, F-04, F-07.

**What would close it.** Printed fit values with uncertainties and a window-sensitivity test.

## Topic 3: Sampling and replication

**What the paper does.** Cap, hysteresis and millikelvin results use one device per condition; Fig. 5 uses 4-7 devices of one wafer per dielectric, stated as randomly selected.

**What standard practice requires.** Number of independent units behind each comparison.

**Assessment.** Sound for Fig. 5 (distributions, median and IQR, all points shown). Gap elsewhere: null results and dielectric-specific temperature dependence rest on single devices.

**Claims affected.** C-01, C-02, D-03, D-04, F-03, F-04.

**What would close it.** Repeat devices for Figs. 2 and 6.

## Topic 4: Temperature series and charge history

**What the paper does.** 1.5 K and 0.3 K data from two cryostats listed; history and thermal cycling not stated.

**What standard practice requires.** A stated gate-history and cycling protocol, since history changes sub-kelvin mobility on this platform [C-008].

**Assessment.** Gap.

**Claims affected.** F-03, F-05, F-07, F-08.

**What would close it.** Protocol statement; repeat after room-temperature reset.

## Topic 5: Internal bookkeeping

**What the paper does.** Fig. 5 caption gives 4, 6 and 5 devices; the panels show 5, 7 and 5 points. Abstract attributes millikelvin SiO2 data to ALD SiO2; Fig. 6 shows HDP SiO2. Text cites Fig. 4(a-d) for Fig. 5 panels and Fig. 2(c, d) for Fig. 2(b). Fig. 1a labels 12 nm where the text gives a 10 nm oxide. Fig. 6 caption reads "1.5 K <= T <= 0.3 K".

**What standard practice requires.** One consistent sample list (P-11).

**Assessment.** Gap.

**Claims affected.** E-01, E-02, E-06, F-01, F-02, F-03.

**What would close it.** Corrected captions and abstract.

## Topic 6: Dingle analysis

**What the paper does.** Envelope fit of background-subtracted SdH data with m* = 0.19 (Eqs. 1-2, Fig. 6b-c).

**What standard practice requires.** A linear Dingle plot with stated fit constraint and uncertainty [C-010].

**Assessment.** Gap. Plotted points are linear, but their slope (A1) and intercept (both) do not match Eq. 1, the printed tau_q (A1) or the inset amplitudes.

**Claims affected.** F-06.

**What would close it.** Corrected plot, fit constraint, uncertainties.

## Topic 7: Simulation and data availability

**What the paper does.** Schroedinger-Poisson with STEM-derived profiles; data on request; supplement not in the arXiv record.

**What standard practice requires.** Stated boundary conditions and computed quantities; accessible supplement.

**Assessment.** Gap. No onset voltages or boundary conditions; supplement not available. Sound: the simulation uses the measured composition profiles.

**Claims affected.** A-05, B-03.

**What would close it.** Post the supplement; tabulate simulated onsets.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | departs | Topic 7 |
| P-2 | Analysis repeatable as described | departs | Topic 2 |
| P-3 | Uncertainties on headline values | departs | Topics 2, 6; F-07 |
| P-4 | Calibration described | not enough detail to tell | Topic 4 |
| P-5 | Comparison without the effect | complies | B-05, E-02 |
| P-6 | Alternatives tested by measurement | departs | B-04, A-06 |
| P-7 | Device selection and blinding | departs | Topic 3; F-03 |
| P-8 | Evidence proportionate, independent lines | departs | A-01, F-04 |
| P-9 | Abstract matches results | departs | F-01, F-02 |
| P-10 | Values beyond established limits | complies | mobilities and np in line with ref 21 |
| P-11 | Same samples everywhere | departs | Topic 5 |
| P-12 | Derived numbers recomputable | departs | F-06, F-07 |
| P-13 | Figures show what text says | departs | B-07, Topic 5 |
| P-14 | Separate measurements, separate data | complies | Figs. 2, 3, 6 traces differ |
| P-15 | Independent units stated, adequate | departs | Topic 3 |
| P-16 | Scatter fits; calculated curves marked | complies | fit curves dashed; scatter plausible |
| P-17 | Percolation exponent and window | departs | Topic 2 |
| P-18 | Dingle plot consistency | departs | Topic 6 |
| P-19 | Power-law fit range and uncertainty | departs | E-03 (range given, no uncertainty) |
| P-20 | Matched hysteresis protocol | not enough detail to tell | D-03 |
| P-21 | Charge history controlled | not enough detail to tell | Topic 4 |
| P-22 | Cap thickness resolution and sites | departs | Topic 1 |

## Effect on verdicts

No verdict changed.
