# Phase 5: Methods deep-dive

## Topic 1: Solar-cell J-V and efficiency

**What the paper does.** AAA AM1.5G simulator, KG-5 Si reference, N2, 0.1 cm2 (SI-2, SI-3; Figs. 3b-d; Tables S5-S7).
**What standard practice requires.** Efficiency computed from the reported curve, with device statistics, scan protocol, aperture mask and spectral mismatch [C-014, unverified].
**Assessment.** Gap. Traced curves give FF 0.25-0.27 for every cell shown, against 0.35 and 0.44 printed for two of them. The 3 wt% Jsc also disagrees with Table S7. No statistics, scan direction, hysteresis, mask or mismatch factor.
**Claims affected.** D-02, D-04, D-05, D-06, D-08, E-07.
**What would close it.** Raw sweeps in both directions, several devices per condition, mask area and mismatch factor.

## Topic 2: EQE

**What the paper does.** Zero-bias EQE with a NIST-calibrated Si diode (SI-2).
**What standard practice requires.** Integral against AM1.5G compared with Jsc [C-013].
**Assessment.** Sound. The plotted EQE integrates to 8.04 and 4.99 mA cm-2, reproducing the dashed curves and lying 6% and 13% below the J-V values.
**Claims affected.** D-03, D-10, D-11.
**What would close it.** A mismatch factor would explain the offset.

## Topic 3: XPS

**What the paper does.** Angle-dependent Al K-alpha XPS, one film per condition, no charge neutralisation (SI-3; Tables S1-S3).
**What standard practice requires.** Stated quantification basis, constrained fits, uncertainties and awareness of depth [C-011].
**Assessment.** Gap. Surface only; percentages are of all atoms; 9 h Se 3d fits miss the data; all peaks of the 9 h film sit about 0.6 eV higher (O 1s 530.3 to 531.0, Te 3d 576.3 to 576.9), which is not discussed; O/Te4+ near 2 sits uneasily with a 1 eV gap.
**Claims affected.** B-02 to B-08, E-05.
**What would close it.** Depth-resolved or bulk-sensitive spectroscopy with uncertainties.

## Topic 4: Optical gap and level alignment

**What the paper does.** Direct-allowed Tauc on normalised absorbance; PESA on glass (SI-4; Figs. 2b, S4).
**What standard practice requires.** Justified transition type and a consistent fit window [C-015, unverified].
**Assessment.** Gap. The 1.5 h and 9 h films give equal gaps with a common window. PESA differences are near the data step. CBM is computed, not measured.
**Claims affected.** C-03, C-04, C-07, C-08.
**What would close it.** One stated window, absolute absorption, replicate PESA.

## Topic 5: Recombination and transport diagnostics

**What the paper does.** Light-intensity, TPV and EIS with PAIOS (SI-3; Figs. 3f, S9, S10).
**What standard practice requires.** Matched conditions, capacitive-artefact checks and circuit modelling [C-009, C-010, C-012].
**Assessment.** Gap. Printed Voc slopes are not those of the plotted points; Jsc at 100% does not differ between devices; TPV bias unstated; EIS bias given as dark open-circuit voltage; Fig. S10a appears mislabelled.
**Claims affected.** E-01 to E-04.
**What would close it.** Raw data with fit ranges, matched-bias TPV with charge extraction, fitted EIS.

## Topic 6: Controls, replication and availability

**What the paper does.** One-factor-at-a-time series for thickness (at 1.5 h), anneal time and Se content.
**What standard practice requires.** Matched controls, replicate films and devices, available data.
**Assessment.** Gap: no replicate numbers, no Se-free time series, no data statement. Sound: three processing variables were each varied and failed devices are reported.
**Claims affected.** B-06, E-05, E-06, D-01.
**What would close it.** A crossed Se by anneal-time series with statistics and deposited data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 6 |
| P-2 | Uncertainties and calibration | departs | Topics 1, 4 |
| P-3 | Se and anneal controls | departs | B-06; Topic 6 |
| P-4 | Processing described, robust | departs | C-04; Topic 4 |
| P-5 | Number of films, devices | departs | Topic 6 |
| P-6 | Consistency of values | departs | D-08, E-02 |
| P-7 | Recomputable from plots | departs | D-04, E-03 |
| P-8 | Figures match text | departs | A-03, C-01, E-04 |
| P-9 | Evidence proportionate | departs | E-05, E-06 |
| P-10 | PCE consistent with J-V | departs | D-04; Topic 1 |
| P-11 | EQE integral versus Jsc | complies | D-11; Topic 2 |
| P-12 | Spectral mismatch | not enough detail to tell | Topic 1 |
| P-13 | XPS depth, basis, fits | departs | Topic 3 |
| P-14 | Tauc type and window | departs | C-03, C-04 |
| P-15 | TPV and intensity conditions | departs | E-01, E-03 |
| P-16 | EIS bias and model | departs | E-04 |

## Effect on verdicts

No verdict changed.
