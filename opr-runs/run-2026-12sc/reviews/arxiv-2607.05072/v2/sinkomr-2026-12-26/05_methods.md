# Phase 5: Methods

## Topic 1: Benchmarking of the gate and of the ancilla

**What the paper does.** Character interleaved randomized benchmarking (Fig. 6), binomially weighted fits.

**What standard practice requires.** The estimator, every decay that enters it, and the systematic bound [C-002] [C-003].

**Assessment.** Gap. Gate set, character group, number of sequences and shots, drive amplitude and formula are not given; the plotted decays with the standard single-qubit formula give about half the quoted S value. Sound: reference and interleaved data are both shown, and the decays follow single exponentials.

**Claims affected.** C-01, D-01, D-02, D-06.

**What would close it.** Publish all decays, fit parameters and the formula.

## Topic 2: Attribution of errors to non-local DAC firing

**What the paper does.** Compares one ancilla's idle error with the shared line driven below and above threshold.

**What standard practice requires.** Isolating crosstalk by comparing driven and undriven cases [C-009], with the candidate sources varied one at a time.

**Assessment.** Gap, although the below-threshold condition is a well-chosen control. Amplitude is changed together with DAC firing, with two amplitudes only; the number of firing DACs is never varied.

**Claims affected.** D-01, D-03, D-05, D-08, C-07.

**What would close it.** Amplitude series through threshold; chips or lines with different DAC counts.

## Topic 3: Noise-injection Ramsey

**What the paper does.** 9 MHz noise at 1 V and 4 V through the DAC; a separate ancilla directly (Fig. 3).

**What standard practice requires.** A noise-off trace on the same qubit and several noise levels.

**Assessment.** Gap: no noise-off trace, two levels, different qubit for the direct path, below-threshold trace missing before about 1.1 µs, voltage-to-current conversion not given (4 V peak-to-peak noise would not by itself cross a 2.35 V threshold if the scales were the same).

**Claims affected.** B-04, B-06, B-07, F-06.

**What would close it.** Noise amplitude series with T1 and T2* on the same DAC-coupled qubits.

## Topic 4: Excitation and relaxation accumulation

**What the paper does.** P(1) against pulse number and amplitude from |0⟩ (Fig. 5a); the same from |1⟩ described only.

**What standard practice requires.** Data and a fitted rate or limit for each; leakage to higher levels.

**Assessment.** Sound for excitation: a sharp threshold, a flat null region and fringes are visible in raw form. Gap for relaxation and leakage.

**Claims affected.** C-03, C-05, C-06, D-06.

**What would close it.** Show the |1⟩ data; three-state readout.

## Topic 5: Simulation

**What the paper does.** WRSpice waveforms into a quantum simulator with one resistor's noise (Figs. 2, 4, 5b, 7, 8).

**What standard practice requires.** Stating what is left out and comparing magnitudes with data.

**Assessment.** The omissions are stated, which is sound. The single-DAC model predicts about ten times less excitation than measured, and no simulation of the non-local path is shown.

**Claims affected.** C-02, C-07, D-08, D-10, E-01, E-04.

**What would close it.** A single-DAC chip measurement; a multi-DAC electromagnetic model.

## Topic 6: Calibration, statistics and availability

**What the paper does.** Tune-up described in one sentence; uncertainties on T1 and the IRB values.

**What standard practice requires.** Calibration data, uncertainties on headline values, numbers of devices, and a data statement.

**Assessment.** Gap: no tune-up data, no uncertainty on the 0.05%, one qubit per result, no data or code statement.

**Claims affected.** C-01, C-03, F-03.

**What would close it.** A calibration figure and a data deposit.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 6 |
| P-2 | Uncertainties on headline values | departs | C-03, C-05; Topic 6 |
| P-3 | Calibration described | departs | Topic 6 |
| P-4 | Effect-absent control | departs | B-04; Topics 2, 3 |
| P-5 | Alternatives tested | departs | D-01; Topic 2 |
| P-6 | Processing and fitting described | departs | Topic 1 |
| P-7 | Evidence proportional to claims | departs | D-08, D-10, F-02 |
| P-8 | Values agree and recompute | departs | A-01, D-02, E-06 |
| P-9 | Figures show what text says | departs | Fig. 3 (B-04), E-02 |
| P-10 | Numbers of qubits and shots | departs | Topic 6 |
| P-11 | IRB estimator and bounds | departs | Topic 1 |
| P-12 | All character decays reported | departs | D-02 |
| P-13 | Crosstalk separated by variation | departs | D-01 |
| P-14 | Leakage measured | departs | D-06 |
| P-15 | Simulation magnitude checked | not enough detail to tell | C-07, E-01; Topic 5 |

## Effect on verdicts

No verdict changed.
