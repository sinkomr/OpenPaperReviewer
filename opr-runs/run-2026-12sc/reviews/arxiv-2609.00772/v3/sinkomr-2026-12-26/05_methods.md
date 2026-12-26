# Methods

## Topic 1: Flux detector and its calibration

**What the paper does.** A SQUID-terminated resonator is probed while an added detector flux is scanned (Fig. 4, p.7). The dip marks the scan value that compensates the cell's output.

**What standard practice requires.** A stated probe frequency and flux calibration, and an account of both crossings per period (judgement; no source).

**Assessment.** Sound in principle: it reads all three cells in situ and resolves single steps (Fig. 9b). Gap: probe frequency and calibration are not given, and the two branches in Figs. 8c and 9b are not explained. Fig. 5b's line spacing (0.54 and 0.46 Φ0, summing to one period) is consistent with two crossings.

**Claims affected.** B-03, B-04, E-02, E-04.

**What would close it.** A detector calibration sweep and the mapping from scan flux to Φdevice.

## Topic 2: Step-size extraction and design comparison

**What the paper does.** Table 1 gives design and experimental steps without extraction method or uncertainty.

**What standard practice requires.** An uncertainty, with the method used to get the value and its uncertainty from the data [C-006]; model omissions stated beside the design comparison (judgement).

**Assessment.** Gap. The flux-lock value matches the figures; the htron value does not (36.0 against 43.8 mΦ0); the SJJ value is not reproduced by Fig. 7a under the paper's frequency law (about 3.8 mΦ0, sensitive to f_max). Kinetic inductance is omitted from the design.

**Claims affected.** D-04, E-01, E-02, E-04, E-05.

**What would close it.** Per-device fits with uncertainties and a re-simulation including kinetic inductance.

## Topic 3: Retention and powering off

**What the paper does.** One 34 h record of one SJJ-biased transmon, supplies off (Fig. 7b).

**What standard practice requires.** Repeats, and a test of the escape mechanism against temperature or bias [C-004].

**Assessment.** Sound as a demonstration that a bias persists for a day; the 1-minute record would show a single-quantum jump. Gap: one event, cause untested, final state not shown, no record of the source state, other two cells not timed.

**Claims affected.** A-03, B-10, B-11, B-12, F-02, F-09.

**What would close it.** Repeated retention runs per cell type with sources physically disconnected.

## Topic 4: Selection, margins and arrays

**What the paper does.** Single cells driven by α and Δ (Figs. 5-9); grid drawn in Fig. 2.

**What standard practice requires.** State unchanged under partial selection, with margins across device spread [C-001].

**Assessment.** Gap: no margin, half-select or array data. Flux-lock noise sensitivity is mentioned (p.10: current noise of order Ic can lower thresholds), which bears directly on margins.

**Claims affected.** F-04, F-05, A-10.

**What would close it.** Margin maps and a small addressed array.

## Topic 5: Device parameters, controls and reproducibility

**What the paper does.** Gives no Ic, L, Mc, shunt, transmon or heater parameters, device counts, or data statement.

**What standard practice requires.** Parameters sufficient to recompute thresholds and capacities.

**Assessment.** Gap. It blocks checks of the 86% threshold, capacities, barrier heights and htron dissipation. Fig. 8a,b label the Δ bias in mA (130-360 mA), implausibly large for on-chip lines beside µA-scale htron and transmon settings; possibly µA (hypothesis). "Increased tunability" for the flux lock (p.12) has no defined measure. The room-temperature comparison in Fig. 6 is a useful control showing the same transmon arc.

**Claims affected.** A-09, C-02, D-05, D-06.

**What would close it.** A parameter table, corrected units and released data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | uncertainties on values | departs | Topic 2 |
| P-2 | uncertainty in design comparison | departs | Topic 2; E-01 |
| P-3 | parameters and calibration | departs | Topics 1, 5 |
| P-4 | processing described | departs | Topic 2 |
| P-5 | plot features explained | departs | B-09, B-11 |
| P-6 | null or control | not enough detail to tell | Topic 5; F-01 |
| P-7 | half-select and margins | departs | Topic 4 |
| P-8 | powered-off state documented | not enough detail to tell | F-02 |
| P-9 | retention repeats and mechanism | departs | Topic 3 |
| P-10 | cycles, reset, capacity | departs | A-08, D-05 |
| P-11 | write energy and speed | departs | A-12 |
| P-12 | simulation overlaid | departs | B-01, B-04 |
| P-13 | internal consistency | departs | A-05, B-03, E-04, F-07 |
| P-14 | qubit coherence | departs | F-09 |
| P-15 | device and run counts | departs | A-03 |
| P-16 | data and code | departs | Topic 5 |
| P-17 | detector calibration | not enough detail to tell | Topic 1 |

## Effect on verdicts

No verdict changed.
