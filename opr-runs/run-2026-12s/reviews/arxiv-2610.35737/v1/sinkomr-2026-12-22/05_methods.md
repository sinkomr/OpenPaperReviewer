# Phase 5: Methods

## Topic 1: Josephson detection and calibration

**What the paper does.** Reads Shapiro steps and Ic suppression with a low-frequency circuit and matches Ic to an RSJ model (Figs. 1, 6; SI 7.4).

**What standard practice requires.** An estimate of the coupled power, for example by fitting a junction model [C-001], with uncertainty and frequency dependence.

**Assessment.** Sound for step positions and for an effective current (review RSJ check, claim B-05). Gap: no coupling calibration versus frequency and no uncertainties.

**Claims affected.** A-03, A-04, B-06, C-01.

**What would close it.** Response versus frequency at a calibrated field.

## Topic 2: Resonator spectroscopy against transmission

**What the paper does.** Compares VNA traces (Fig. 2c) with ΔIc (Fig. 2d).

**What standard practice requires.** Both on the same axis, with the probe's loading of the circuit checked.

**Assessment.** Qualitative agreement sound. Gaps: a 0.6 MHz offset at low power is not discussed; the plotted transmission quantity is not defined well enough to check; the tip position during the VNA sweep is not given.

**Claims affected.** C-02, C-03, C-04.

**What would close it.** Simultaneous acquisition and a tip-retracted reference.

## Topic 3: Scanning and static channels

**What the paper does.** Records height, ΔIc and dV/dI together (Fig. 3).

**What standard practice requires.** Null measurements (microwave off, field reversal) before a contrast is given a physical identity.

**Assessment.** The ΔIc maps are clear. Gaps: the topograph is noisy and unlevelled; no control separates static from microwave contrast in dV/dI.

**Claims affected.** D-01, D-02, D-03, D-04, F-04.

**What would close it.** Microwave-off and field-dependent images; a levelled topograph.

## Topic 4: Electromagnetic model and point spread function

**What the paper does.** Sonnet current distribution, Biot-Savart fields, integration over two arm surfaces (SI 7.5).

**What standard practice requires.** A probe response that includes the superconductor's screening, as in PSF work [C-006].

**Assessment.** Useful and shows the right trend. Gaps: no screening, no electric coupling, normalized comparison, no resolution number. The 4.8 GHz model frequency against 4.10 GHz measured is stated and unexplained.

**Claims affected.** E-01, E-02, E-03, E-05.

**What would close it.** A screening-inclusive calculation compared in absolute units.

## Topic 5: Replication, uncertainty and availability

**What the paper does.** One device, one probe; no error bars; no data or code statement.

**What standard practice requires.** Stated uncertainties and a data statement.

**Assessment.** Gap. For an instrument demonstration one device is acceptable; missing uncertainties and data limit checking.

**Claims affected.** A-01, A-03, B-05, B-06.

**What would close it.** Deposit raw dV/dI, height and S21 data with scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code | departs | Topic 5 |
| P-2 | uncertainties and calibration | departs | Topics 1, 5 |
| P-3 | controls and nulls | departs | D-02, D-03, C-07 |
| P-4 | processing and raw data | not enough detail to tell | Topic 3; C-03 |
| P-5 | internal consistency | departs | C-03, D-06, A-01 |
| P-6 | replication | departs | Topic 5 |
| P-7 | conclusions match results | departs | F-02, F-04, C-01 |
| P-8 | step parity | complies | B-01 |
| P-9 | frequency response | departs | Topic 1 |
| P-10 | point spread function | departs | Topic 4 |
| P-11 | probe loading | departs | Topic 2 |
| P-12 | magnetic versus electric | departs | C-05 |

## Effect on verdicts

No verdict changed in Phase 5. Later changes are logged in `07_verification.md`.
