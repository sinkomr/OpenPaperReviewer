# Phase 5: Methods deep-dive

## Topic 1: Readout noise and resonator characterization

**What the paper does.** VNA fits for Qi at 100 and 10 mK; open-input noise spectra at 7.1 kHz ramp rate (Sec. III, Fig. 3).

**What standard practice requires.** Open-input noise with channel count and averaging stated, as in Dober et al. [C-009].

**Assessment.** Sound for a functionality check. Gaps: channel count, averaging, ramp-rate scan; no noise spectrum with TESs connected; a different chip from the TES measurements.

**Claims affected.** B-01, B-02, B-03, B-05.

**What would close it.** Those numbers, and spectra on the Sec. IV chip with devices in transition.

## Topic 2: TES DC characterization and background load

**What the paper does.** Bias sweeps, R against bias power; Rp from superconducting-state fits; load inferred from design values and another testbed.

**What standard practice requires.** Devices identified, design values tabulated.

**Assessment.** The curves are clear; the load inference cannot be repeated.

**Claims affected.** C-01, C-02, C-03, E-05.

**What would close it.** A per-device table.

## Topic 3: Probe-tone loading measurement

**What the paper does.** 20 dB attenuator sweep at 0.1 R_N; normal-state data used to remove a phase-dependent offset; large-loop-gain responsivity.

**What standard practice requires.** Responsivity from the small-signal model or IV data [C-010]; a stated confidence level for an upper bound.

**Assessment.** The normal-state null is a sound design. Gaps: confidence level, I, R, loop gain and sign convention not given; one channel; only loading that scales with the varied power is tested.

**Claims affected.** D-02 to D-07.

**What would close it.** As in D-05.

## Topic 4: Pulse data and processing

**What the paper does.** One coincident record; a visual rate of small events; pulse contamination noted in IV curves and in the loading data.

**What standard practice requires.** Bias point stated for pulse records; baseline and pulse-rejection procedure described.

**Assessment.** Coincidence is visible. Gaps: current scale against bias point (C-06), baseline treatment, trigger definition.

**Claims affected.** C-05, C-06, C-08, D-04.

**What would close it.** Trigger and baseline procedure, bias point, raw phase of the record.

## Topic 5: Filter measurements

**What the paper does.** Component transmission at 10 mK unshielded and at 300 K shielded and unshielded.

**What standard practice requires.** Test in the circuit where the filter is to act (reviewer judgement, unverified).

**Assessment.** Gap: no in-circuit test; the two panels differ in level without explanation.

**Claims affected.** A-05, A-06, A-08.

**What would close it.** Identification of each setup; loading sweep with filter.

## Topic 6: Consistency of scales, and availability

**What the paper does.** Current noise, flux noise and projections.

**Assessment.** 34 pA/√Hz and 3.8 µΦ0/√Hz agree with a 227 pH coupling. Disagreements: O(1) against O(0.1) Ω; caption 30 dB against plotted -21 dB; 150 against about 200 MHz chip band (cosmetic). The Fig. 4 current scale is not reconciled with the bias powers. No data or code statement.

**Claims affected.** A-05, A-07, C-06, E-04.

**What would close it.** Corrected values and a data deposit.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and analysis availability | departs | Topic 6 |
| P-2 | Uncertainties and calibration | departs | D-04, D-05, B-02 |
| P-3 | Controls and nulls | complies for loading, not for filters | D-02; Topic 5 |
| P-4 | Processing described | not enough detail to tell | Topic 4 |
| P-5 | Evidence matches breadth | departs | D-05, E-04, E-05 |
| P-6 | Internal consistency | departs | A-05, A-07, C-06 |
| P-7 | Numbers of devices and events | departs | B-02, C-01, C-08 |
| P-8 | Responsivity validity | not enough detail to tell | D-03 |
| P-9 | Noise method and comparison | complies | B-02, B-04 |
| P-10 | Channel projection against bandwidth | departs | E-04 |
| P-11 | Filter impedance environment | departs | A-08 |
| P-12 | Noise penalty against spectrum | departs | E-01 |

## Effect on verdicts

No verdict changed.
