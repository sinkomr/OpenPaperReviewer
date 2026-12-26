# Phase 5: Methods deep-dive

## Topic 1: Device identification and characterization

**What the paper does.** Reports one Al/AlOx/Al junction with Ic = 0.672 mA and R = 91.5 Ω from an I-V curve (Fig. 1(a)); selected as strongly deviating (Sec. II A).

**What standard practice requires.** Independent capacitance or area, a micrograph, and Ic(T) up to the superconducting transition, so that the switching element is identified. This is the reviewer's judgement.

**Assessment.** Gap. The values are not those of a tunnel junction (217 times the predicted Ic) and the return branch has several steps, so what switches is unknown.

**Claims affected.** A-04, B-01, C-06, E-01.

**What would close it.** SEM of the measured device, Ic(T), and a sample of other devices.

## Topic 2: Pulse-current calibration and readout

**What the paper does.** Current supplied through a series resistor (1 kΩ to 1 MΩ, value not stated), 50 mV threshold (Sec. IV C, D; Fig. 3(b)).

**What standard practice requires.** A stated series resistance and a current measured or calibrated at the sample.

**Assessment.** Gap. Table I (0.35 mA), Fig. 3(b) (about 0.68 mA), the 50 mV threshold (which needs more than 0.55 mA through 91.5 Ω) and the sweep histogram (0.64 mA) disagree.

**Claims affected.** B-04, B-09, B-01, B-06.

**What would close it.** Calibrated current traces and corrected tables.

## Topic 3: Switching statistics and escape theory

**What the paper does.** Histogram of 10,000 sweeps, S-curves at seven temperatures, Eqs. (1)-(3) stated but not fitted.

**What standard practice requires.** A fit of the distributions to escape theory with stated Ic, C and escape temperature; see [C-003] for the rates.

**Assessment.** Gap for the mechanism. Sound in that S-curves were taken at all temperatures and both rates.

**Claims affected.** B-01, B-02, B-06, E-08.

**What would close it.** Fits and residuals.

## Topic 4: Bit acquisition, stationarity and dependence

**What the paper does.** 2 h records at 14 conditions; reports P(1), single-bit entropies and ρ(1) before and after hashing. Reporting raw statistics for all 14 conditions is good practice.

**What standard practice requires.** Entropy estimation on raw data that accounts for dependence, and stationarity checks [C-001].

**Assessment.** Gap. Dependence is left out of H and Hmin; P(1) differs from calibration; the 0.5 kHz records hold up to 6.5% more bits than 2 h at 500 Hz allows (3,832,513 against 3,600,000), and 0.5 kHz with tp = 0.5 ms is not a 50% duty cycle.

**Claims affected.** B-03, B-07, B-08, C-01, C-05.

**What would close it.** Time-resolved statistics, several lags, and the exact timing.

## Topic 5: Conditioning and testing

**What the paper does.** SHA-256, 512 to 256 bits; SP 800-22 on three sequences of 10^6 bits at 1 kHz.

**What standard practice requires.** Compression derived from a measured min-entropy bound [C-001]; many more sequences with P-values reported (reviewer's judgement; SP 800-22 not opened).

**Assessment.** Gap. The extraction itself is clearly described and repeatable.

**Claims affected.** D-01, D-04 to D-08.

**What would close it.** Raw-source entropy estimates and a full test report.

## Topic 6: Data availability

**What the paper does.** No data or code statement.

**What standard practice requires.** Deposited raw bit streams and analysis code.

**Assessment.** Gap. Raw bits would settle C-01, B-03 and D-04 directly.

**Claims affected.** C-01, B-03, D-04.

**What would close it.** A public deposit of the raw records.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code availability | departs | Topic 6 |
| P-2 | uncertainties and calibration | departs | Topics 2, 4 |
| P-3 | control junction or null | departs | E-01, E-03 |
| P-4 | alternative mechanisms tested | departs | B-01, C-06 |
| P-5 | processing described | complies | Topic 5 |
| P-6 | evidence proportional to claim | departs | E-01 to E-05 |
| P-7 | consistent samples and values | departs | B-03, B-07, B-09 |
| P-8 | numbers recompute | departs | A-01, D-03, C-02 |
| P-9 | number of devices | departs | E-01, E-03 |
| P-10 | escape theory comparison | departs | B-01, B-06 |
| P-11 | pulse current calibration | departs | B-09 |
| P-12 | raw-source entropy with dependence | departs | C-01, D-01 |
| P-13 | NIST sample size and P-values | departs | D-04, D-06 |
| P-14 | compression justified | departs | D-08 |

## Effect on verdicts

No verdict changed.
