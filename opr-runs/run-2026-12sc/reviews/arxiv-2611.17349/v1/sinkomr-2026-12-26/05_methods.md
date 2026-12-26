# Phase 5: Methods deep-dive

## Topic 1: Transmission measurement
**What the paper does.** Monitors with a PM16-144, states "actual optical losses" from a handheld PM20; Fig. 4 is normalised to the initial value (p.3–4).
**What standard practice requires.** Input and output power at a stated reference plane, warm and cold, with uncertainty; cold insertion loss quoted as in [C-001].
**Assessment.** Gap: no source description, reference plane, calibration or uncertainty; absolute values not traceable to Fig. 4; 38 %, 75 % and 55–70 % do not agree. Sound: the output is followed continuously through cooling, and coupler losses are stated to make warm losses upper limits.
**Claims affected.** B-07, B-08, D-03, D-07.
**What would close it.** Raw readings for each cooldown and an in-cryostat fiber-only reference.

## Topic 2: Cooldown controls and loss diagnosis
**What the paper does.** One active and one passive cooldown (Fig. 4); manual alignment.
**What standard practice requires.** A stated number of repeats and, for diagnosis, scans of one degree of freedom at a time and a filter spectrum.
**Assessment.** Sound: the passive run is a direct control showing that realignment is needed for this bench. Gap: repeats are asserted without values; no spectrum, motor log, pressure record or vibration measurement.
**Claims affected.** B-02, B-03, C-02, C-04.
**What would close it.** Motor positions and filter-angle scans against temperature; several cooldowns with end values.

## Topic 3: Black-body model and NEP projection
**What the paper does.** Eq. (1) without fiber losses or curling, ideal passband; Eq. (2); Figs. 1 and 2.
**What standard practice requires.** A stated window and hardware; comparison with measured spectra as in [C-005]; η and dark-count rate from one operating point [C-004].
**Assessment.** Fig. 1 recomputes correctly. Gaps: the 10⁻⁴ Hz figure does not follow from the stated window; 1550 nm results assume a filter not in the bench; no out-of-band leakage term. The geometric étendue differs from the single-mode λ² per polarisation by less than a factor 2, which changes no decade-level statement.
**Claims affected.** A-01, D-01, D-02, D-03.
**What would close it.** A measured cold filter spectrum folded with the 300 K spectrum and the TES window.

## Topic 4: Comparison with earlier cold filters
**What the paper does.** Plots whole-system efficiency of earlier detectors (Fig. 2) and compares this bench's loss with it (p.4).
**What standard practice requires.** Insertion loss against insertion loss, with linewidth and temperature.
**Assessment.** Gap: unlike quantities; earlier 20 nm cold filters lost 2.7 and 3.9 dB [C-002, C-001], below 4.2 dB, and a 100 GHz stack lost 4.5 dB [C-001], slightly more.
**Claims affected.** A-03, A-05, D-06, D-07.
**What would close it.** A table of loss, width, wavelength and temperature.

## Topic 5: Data processing and availability
**What the paper does.** Fig. 4 data sampled at 10 s and "further averaged"; no availability statement.
**Assessment.** Gap: averaging window not given; no data or code. Eqs. (1) and (2) are simple enough to reproduce.
**Claims affected.** B-02, B-07.
**What would close it.** Deposit the photodiode and temperature logs.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 5 |
| P-2 | Transmission values agree | departs | B-07, B-08, D-02 |
| P-3 | Derived numbers recompute | departs | A-01, B-08, D-03 |
| P-4 | Figures match text | departs | B-05 |
| P-5 | Control without realignment | complies | B-01, C-01 |
| P-6 | Alternative loss causes tested | departs | C-02, C-04 |
| P-7 | Conclusions match results | departs | D-02, D-06 |
| P-8 | Processing described | not enough detail to tell | Topic 5 |
| P-9 | Number of cooldowns stated | departs | Topic 2 |
| P-10 | Uncertainty and calibration | departs | Topic 1 |
| P-11 | Like-for-like insertion loss | departs | Topic 4 |
| P-12 | Cold filter spectrum | departs | C-02, C-03, D-01 |
| P-13 | Window and measured spectrum | departs | A-01, D-01 |
| P-14 | Same operating point | departs | A-04, D-03 |

## Effect on verdicts

No verdict changed.
