# Phase 5: Methods deep-dive

## Topic 1: Pulsed-field Sagnac MOKE

**What the paper does.** 1550 nm zero-area-loop Sagnac, 6 µm spot, numerical lock-in, 36 ms pulses to 60 T (p. 2, S1).

**What standard practice requires.** Stated time resolution and noise floor; a reference run; the setup paper gives 0.1 mrad and 13 µs for its own settings [C-001].

**Assessment.** Sound in design (nonreciprocal selectivity, C-002; raw signal shown in Fig. S2; polarity reversal; below-transition control). Gap: time resolution, noise floor and a blank or non-magnetic reference are not given for this work.

**Claims affected.** B-01, C-07, E-01.

**What would close it.** State N and the lock-in frequency; run a reference in the same fixture next to a transition-bearing crystal.

## Topic 2: Background subtraction and zero level

**What the paper does.** One αµ0H per measurement set, fitted to AFM-state data (S2).

**What standard practice requires.** Slope determined per insertion and the zero defined per shot [C-001].

**Assessment.** The linear subtraction is sound and cannot create spikes. Gap: how zero is set per shot is not stated, and in Fig. S6 the second shot's pre-transition level differs by about 2 mrad from the first shot's end.

**Claims affected.** B-03, D-08.

**What would close it.** Publish raw pre-pulse readings per shot.

## Topic 3: Comparison with magnetization and transition fields

**What the paper does.** Compares a surface spot with bulk M from another study and other pulses (Fig. 2d, Fig. 1d).

**What standard practice requires.** Matched temperature and pulse shape; transition fields depend on sweep rate in the related compound [C-006].

**Assessment.** Sound for the qualitative lineshape comparison; gap for transition fields at 25-55 K, where differences reach several tesla.

**Claims affected.** C-02, C-03, C-05, E-03.

**What would close it.** Same-pulse M and MOKE; a stated sample temperature during the pulse.

## Topic 4: Replication and protocol

**What the paper does.** One crystal, one spot; two pulses per low-temperature condition; three 36-T pulses at 35 K.

**Assessment.** Sound for showing that the signal exists and repeats at about 4 K. Gap: no second spot or crystal; wait time, starting temperature and history per shot are not listed.

**Claims affected.** B-07, D-03, D-04, F-01.

**What would close it.** A second spot and crystal; a shot log.

## Topic 5: Separating optical constants

**What the paper does.** Rotation at one wavelength; reflectivity proxy Vm.

**What standard practice requires.** Spectral rotation and ellipticity to separate σxy changes and site selectivity [C-003] [C-004].

**Assessment.** Gap.

**Claims affected.** A-05, B-03, C-03, E-01.

**What would close it.** Kerr spectra or at least a second photon energy.

## Topic 6: Availability

**What the paper does.** No data statement; analysis code named (pmoke 0.5.0, Ref. [40]; repository not opened in this review).

**Assessment.** Gap for data. No claim verdict depends on it.

**What would close it.** Deposit raw waveforms.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data availability | departs | Topic 6 |
| P-2 | analysis repeatable | complies | Topic 6; S2 |
| P-3 | figures match text | departs | D-08, C-05 |
| P-4 | number of shots | not enough detail to tell | Topic 4 |
| P-5 | uncertainties on values | departs | Topic 1; values are read from curves |
| P-6 | processing visible | complies | Fig. S2 |
| P-7 | temperature and field calibration | not enough detail to tell | Topic 3 |
| P-8 | conclusions within results | departs | C-03, E-01, F-01 |
| P-9 | reference run, time resolution | departs | Topic 1 |
| P-10 | zero level and slope stated | departs | Topic 2 |
| P-11 | σxy and site selectivity | departs | Topic 5 |
| P-12 | matched comparison with M | departs | Topic 3 |
| P-13 | position, history, sample varied | departs | Topic 4 |
| P-14 | priority statement | complies | A-01 |

## Effect on verdicts

No verdict changed.
