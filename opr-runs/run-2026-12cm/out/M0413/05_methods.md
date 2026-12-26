# Methods deep-dive

## Topic 1: Precision Hall resistance measurement and its quantization tests

**What the paper does.** DCC comparison of one Hall-voltage pair against a 1000 Ω standard with current reversal (p. 2-3, Fig. 2); one value per temperature (Fig. 3).

**What standard practice requires.** Rxx on both sides at the operating current, contact resistances, dependence on current and on position in the plateau, agreement between contact pairs, and correction through s if Rxx is finite [C-002] [C-003].

**Assessment.** Gap. None of these is shown at the measurement temperatures; the quoted minimum Rxx (≈100 mΩ) is 7.7×10^-6 of RH. The scatter of 10^-7 to 10^-6 across temperature is the visible symptom.

**Claims affected.** A-02, C-01, C-03, C-05, C-06, E-05.

**What would close it.** The five-step procedure of the companion guide at 50 K and at 77 K or above.

## Topic 2: Uncertainty budget and statistics

**What the paper does.** Four terms summed to 34×10^-9 (p. 3); error bars described as measurement standard deviation; N = 50.

**What standard practice requires.** A stated Type A estimator that handles autocorrelation, and all components [C-002].

**Assessment.** Gap, with a sound part: the combination arithmetic is right and calibration against institute standards is named. The Type A term is ambiguous: the Fig. 2c panel shows 66 readings with "standard deviation 0.02315 ppm" but a max-min span of 621 ppb, more than the 264 ppb possible for 66 readings of that standard deviation. The abstract quotes this term alone.

**Claims affected.** B-01, B-03, C-02.

**What would close it.** Release the reading series; give SD, standard error, Allan deviation; state which data entered N = 50.

## Topic 3: Leakage and wiring

**What the paper does.** Gate current maps with a source meter at 5 T (Fig. 3b,c).

**What standard practice requires.** Leakage resistances of order 10^14 Ω for gate leads in gated devices [C-003].

**Assessment.** Gap. DC gate current does not bound the bias-dependent leakage that survives current reversal.

**Claims affected.** A-05, B-03.

**What would close it.** Leakage resistance of each lead and gate at operating conditions.

## Topic 4: Devices, replication and operating-point selection

**What the paper does.** One device (S23); operating gate voltages not stated; the authors mention selecting "optimal gate voltages" (p. 4).

**What standard practice requires.** A stated selection rule and repeated cooldowns [C-002].

**Assessment.** Gap. With a per-temperature choice of gate point that is not disclosed, the two near-zero temperatures cannot be distinguished from selection.

**Claims affected.** C-01, C-04, C-05.

**What would close it.** Fixed rule, repeats, a second device.

## Topic 5: Availability

**What the paper does.** Data on publication; code on request (p. 8).

**Assessment.** Gap: the raw DCC series are not available now.

**Claims affected.** B-03, C-01.

**What would close it.** Deposit the reading series and gate settings.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code available | departs | Topic 5 |
| P-2 | combined uncertainty and components | departs | claims B-03, C-02 |
| P-3 | bridge and standard calibration | not enough detail to tell | claims B-01, B-02 |
| P-4 | selection and stopping rules | departs | Topic 4 |
| P-5 | controls and alternatives | departs | claim C-05 |
| P-6 | replication and independent evidence | departs | Topic 4 |
| P-7 | scatter against error bars | departs | claim C-01 |
| P-8 | processing steps and raw data | not enough detail to tell | Topic 2 |
| P-9 | consistent values across paper | departs | claims C-02, C-03, D-02 |
| P-10 | evidence proportionate to claims | departs | claims C-06, E-05 |
| P-11 | Rxx and s correction | departs | claim A-02 |
| P-12 | contact resistances | not enough detail to tell | claim A-03 |
| P-13 | current, plateau, contact-pair independence | departs | Topic 1 |
| P-14 | leakage bound | departs | claim A-05 |
| P-15 | autocorrelation in Type A | departs | claims B-01, B-03 |

## Effect on verdicts

No verdict changed.
