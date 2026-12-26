# Phase 5: Methods deep-dive

## Topic 1: Switching-current readout and Ic extraction

**What the paper does.** Shunted bridge, SQUID series array, current sweep through a filtered twisted pair; Ic from intersecting linear fits (p. 3).

**What standard practice requires.** A switching current defined at a stated switching probability from many events at a stated ramp or pulse shape [C-004].

**Assessment.** Sound: the switching steps are sharp and raw sweeps are shown (Fig. 2a, 2c). Gap: ramp rate, step, events per point and shunt value are not given, and the plotted Ic values sit on the sweep grid (0.2525 µA), so the stated fit procedure is not what sets the resolution.

**Claims affected.** B-02, C-04, C-06.

**What would close it.** Report the sweep parameters and the switching distribution width.

## Topic 2: Calibration

**What the paper does.** One curve, Eq. 1, with Tc from one similar device (10 nA resistive transition) and Ic(0) from another similar device on the MXC; applied to all three thermometers (p. 3).

**What standard practice requires.** Calibration of each sensor against a reference thermometer [C-004], with a law justified for its geometry [C-002, C-003].

**Assessment.** Sound: the dashed curve is not fitted to the data it is compared with, so agreement in Fig. 2b is a real test for that bridge. Gap: no per-device calibration, no uncertainties, a transition about 110 mK wide behind Tc, and no geometry to justify Eq. 1. This affects every temperature in Figs. 3 and 4.

**Claims affected.** A-01, A-04, B-03, C-03, C-08, D-02, D-03, D-06, D-07.

**What would close it.** A measured Ic(T) table for each of the three bridges, or per-bridge fits of Ic(0) and Tc with residuals and uncertainties.

## Topic 3: Qubit excited-state thermometry

**What the paper does.** Boltzmann inversion of Pe/Pg, 10,000 shots, two qubits with readout fidelity above 75 % (p. 3–4).

**What standard practice requires.** A protocol that separates thermal population from readout error, a stated floor, and qubit frequencies [C-001].

**Assessment.** Gap: none of the three is given. The calculation under D-04 indicates that the 15 and 30 mK values are below what the stated shot number and fidelity can resolve.

**Claims affected.** D-02, D-04, D-05.

**What would close it.** Raw populations, assignment matrix, frequencies and the analysis used.

## Topic 4: Coherence measurements and the crosstalk test

**What the paper does.** T1 and T2 Ramsey on 10 qubits at each setpoint (Fig. 3); one qubit, 15 baseline and 8 concurrent T2 runs at 80 mK (Fig. 5).

**What standard practice requires.** Effect sizes with intervals, and a test at the condition most sensitive to the effect.

**Assessment.** Sound: distributions are shown rather than single values, and Fig. 5 is described as preliminary. Gap: p-values are not printed, no interval on the difference, T1 and population not tested, 80 mK is already a degraded condition.

**Claims affected.** E-01, E-03, E-05, E-06.

**What would close it.** Interleaved on/off runs at base temperature on several qubits.

## Topic 5: Selection and replication

**What the paper does.** 10 of 16 transmons calibrated; 2 of 10 used for T_eff; one bridge of unstated identity shown in Fig. 2; one chip and one cooldown.

**What standard practice requires.** State the selection rule and show all devices.

**Assessment.** Gap for Fig. 2: the bridge shown reproduces the Thermometer 3 readings, the closest to the references, and this is not said. The readout-fidelity cut for qubits is stated.

**Claims affected.** C-03, C-05.

**What would close it.** Fig. 2b for all three bridges.

## Topic 6: Availability and internal consistency

**What the paper does.** No data or code statement. 

**What standard practice requires.** Data for the main figures available, and values consistent between text and figures.

**Assessment.** Gap: no data statement; abstract says "simultaneous" where methods are sequential; "no dissipative elements" against the self-heating discussion; the 15 mK T2 median differs from Fig. 3.

**Claims affected.** D-01, E-02, E-07.

**What would close it.** A data deposit and corrected wording.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 6 |
| P-2 | Analysis repeatable | departs | Topics 1, 3 |
| P-3 | Uncertainties stated | departs | A-04, D-02; Topic 2 |
| P-4 | Calibration uncertainty carried | departs | Topic 2 |
| P-5 | Calibration described | departs | B-03; Topic 2 |
| P-6 | Null comparison | not enough detail to tell | E-05, A-08 |
| P-7 | Alternatives tested | departs | C-02, E-03 |
| P-8 | Processing described | departs | B-02; Topic 3 |
| P-9 | Raw data shown | complies | Fig. 2a, 2c; B-01 |
| P-10 | Robust to processing | not enough detail to tell | B-02 |
| P-11 | Replicates stated | departs | C-05; Topic 5 |
| P-12 | Selections disclosed | departs | Topic 5 |
| P-13 | Effect sizes with intervals | departs | E-05 |
| P-14 | Scatter fits measurement | not enough detail to tell | C-04 |
| P-15 | Values and wording consistent | departs | D-01, E-02, E-07 |
| P-16 | Numbers recomputable | complies | A-03, C-07; D-06 departs |
| P-17 | Figures show what text says | departs | D-03, E-01 |
| P-18 | Evidence in proportion | departs | D-02, C-08 |
| P-19 | Conclusions match results | departs | C-09, F-01 |
| P-20 | Values beyond limits | departs | D-04 |
| P-21 | Statistical definition of Ic | departs | Topic 1 |
| P-22 | Per-device calibration | departs | Topic 2 |
| P-23 | Self-heating tested | departs | C-02, E-05 |
| P-24 | Law matched to geometry | departs | A-01 |
| P-25 | Population protocol and floor | departs | Topic 3 |
| P-26 | Qubit frequencies | departs | Topic 3 |
| P-27 | Coherence repeats | not enough detail to tell | E-01, E-03 |

## Effect on verdicts

No verdict changed.
