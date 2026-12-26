# Phase 5: Methods

## Topic 1: Amplitude scan and its baseline

**What the paper does.** Scans frequency for five pulse types, tuning to under 10 Hz detuning (p. 2; Fig. 4).

**What standard practice requires.** Comparison of each pulse at its own best setting, with per-cavity spread, since responses differ between cavities [C-002].

**Assessment.** Sound as a design: a live comparison on the accelerator cavities under one RF condition, with a common completion criterion. Gap: Fig. 4 names no cavity, the reference pulse for "factor of two" is not named, and residual detuning per configuration is not reported.

**Claims affected.** C-02, C-04, C-05.

**What would close it.** Per-cavity best frequency, amplitude and residual detuning for every pulse type.

## Topic 2: Energy figures

**What the paper does.** Fig. 5 (mJ, per cavity) and Table 1 ("mW", station).

**What standard practice requires.** A definition of the energy (measured ∫v·i dt or estimated from V²), and agreement between the two places.

**Assessment.** Per-cavity display of all measured values is good practice. Gap: no definition; Table 1's 0.71 matches neither Fig. 5 mean; two positions empty. The driver paper describes a hardware monitor that multiplies voltage and current, with a phase of 87° that makes it delicate [C-001]; whether it was used is not said.

**Claims affected.** B-01, C-06.

**What would close it.** Definition, calibration and repetition rate; the data for Fig. 5 and Table 1.

## Topic 3: Current and inrush

**What the paper does.** Table 1 "max. inrush [mA/s]".

**What standard practice requires.** A current or slew value consistent with i = C dv/dt [C-001].

**Assessment.** Gap: unit inconsistent with a millisecond pulse on a µF load; definition missing.

**Claims affected.** D-01, E-04.

**What would close it.** Monitored current waveforms for both drives.

## Topic 4: Spline shaping

**What the paper does.** Eqs. (1), (2), Fig. 3.

**Assessment.** The construction is sound (C² joins at both ends, four cubic segments, one free knot). Gap: Eq. (2) is unit dependent and penalises voltage slope; T0 and knot values are not given.

**Claims affected.** B-03, B-04, D-01.

**What would close it.** Normalised cost function, knots and T0.

## Topic 5: Thermal and lifetime premises

**What the paper does.** Takes temperature and humidity as constant and voltage as the lifetime factor (pp. 1-2).

**What standard practice requires.** Attention to self-heating of pulsed-LFD piezos in vacuum [C-005], [C-006].

**Assessment.** Gap: no temperature, dissipation or ageing data; cited lifetime sources unread here [C-003], [C-004].

**Claims affected.** A-07, A-08, E-01, E-04.

**What would close it.** Piezo temperature estimate and ageing or failure records.

## Topic 6: Uncertainty, data and consistency

**What the paper does.** Table 1 gives ± values; Figs. 4 and 5 give none; no data or code statement.

**Assessment.** Gap: ± undefined; no data availability statement. Fig. 1's time axis disagrees with the stated frequencies; Fig. 2 parameter units disagree with the Hz threshold.

**Claims affected.** A-06, B-02, D-02.

**What would close it.** Definition of ±, corrected Fig. 1, data deposit.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | departs | Topic 6 |
| P-2 | Analysis repeatable | departs | Topics 2, 4; B-04 |
| P-3 | Uncertainties defined | departs | Topic 6 |
| P-4 | Uncertainties in factors | departs | C-05 |
| P-5 | Energy, current calibration | not enough detail to tell | Topics 2, 3 |
| P-6 | Like-for-like baseline | departs | C-04, C-05, C-06 |
| P-7 | Alternatives tested | departs | A-09, E-01 |
| P-8 | Processing steps stated | departs | Topic 2 |
| P-9 | Conclusions match results | departs | E-01, E-03, E-04 |
| P-10 | Values physically plausible | departs | D-01 |
| P-11 | Same samples, values | departs | B-01, A-06 |
| P-12 | Numbers recompute | complies | A-01, D-01; 80 % follows from Table 1 |
| P-13 | Figures match text, units | departs | A-05, A-06, B-02 |
| P-14 | Sample size, exclusions | departs | B-01 |
| P-15 | Per-cavity optimum compared | departs | C-02, C-05 |
| P-16 | Equal compensation shown | not enough detail to tell | Topic 1 |
| P-17 | Current consistent with C dV/dt | departs | D-01 |
| P-18 | Self-heating considered | departs | A-07, Topic 5 |

## Effect on verdicts

No verdict changed.
