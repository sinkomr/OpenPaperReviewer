# Phase 5: Methods

## Topic 1: Composition calibration and structure

**What the paper does.** Converts Mn beam pressure to composition through RBS standards on Si (pp.4, 10); XRD, AFM, STEM/EDS.

**What standard practice requires.** A composition measured in the film at more than one point of the series, with an uncertainty (reviewer judgement; no external benchmark verified).

**Assessment.** XRD and EDS show incorporation and the 5 % EDS level agrees with the calibration: sound at that point. Gap: nothing above 6 % is measured, the shift per nominal per cent is strongly nonlinear, and Table 1 and Fig. 1b differ at the top flux (58.90 against 58.99 deg) and in one flux label (1.4e-8 against 1.5e-8 mbar).

**Claims affected.** A-01, A-02, A-14.

**What would close it.** RBS or calibrated EDS/SIMS on the 8 % and 15 % films.

## Topic 2: Magnetometry

**What the paper does.** PPMS M(H) at 2 K to 1 T, linear diamagnetic background removed, film volume from microscopy and ellipsometry (p.10).

**What standard practice requires.** A blank substrate/buffer, M(T), and field range matching the use made of the moment.

**Assessment.** The fall of moment per Mn with content is visible with error boxes shown (sound). Gap: no blank, no M(T), no definition of the errors, only 1 T although the moment is compared with oscillations up to 31 T.

**Claims affected.** B-01, B-04, B-05, D-06.

**What would close it.** Blank measurement, M(T), M(H) to high field.

## Topic 3: Quantum-oscillation processing

**What the paper does.** Second field derivative of rho_xx (H parallel I), polynomial background in 1/H, FFT over a restricted range (pp.6-7, Fig. 4e).

**What standard practice requires.** Stated window and parameters, raw oscillations, robustness of peaks, and resolution compared with splitting [C-003 fits two frequencies to raw data as a check].

**Assessment.** Gap: none of the window limits, window function, padding or polynomial order is given; no raw derivative is shown; no uncertainty on frequencies; the splitting is about one peak width; the 0.4 % film is omitted.

**Claims affected.** D-01, D-02, D-03, D-04, D-05, D-08.

**What would close it.** Raw d2rho/dH2 against 1/H, two-frequency Lifshitz-Kosevich fits, variation of window and background.

## Topic 4: Transport and replication

**What the paper does.** Etched Hall bars, n from low-field Hall slope, mobility from zero-field resistivity (p.10, Fig. 4c,d).

**What standard practice requires.** Replicates or uncertainties, and a multicarrier check when the Hall response is not linear.

**Assessment.** The measurement chain is standard. Gap: one film per composition; 0.4 and 0.5 % differ by 3.6 in mobility; densities do not track FFT frequencies (C-05).

**Claims affected.** C-03 to C-07.

**What would close it.** Repeat growths; multicarrier fits.

## Topic 5: Controls for the Mn origin

**What the paper does.** One undoped film in Fig. 4; comparison with theory (SI Note 3).

**What standard practice requires.** Undoped controls at matched density, angle dependence, and a quantitative test that scales with the proposed cause.

**Assessment.** Gap: the theory comparison does not scale the exchange splitting with Mn concentration; with that scaling the 0.5 % value, if all of it is Mn exchange, exceeds the available moment [C-001, C-002].

**Claims affected.** D-04, D-05, D-06, D-08.

**What would close it.** Splitting against M(H, angle) and Mn content on replicate films.

## Topic 6: Availability

**What the paper does.** No data or code statement.

**What standard practice requires.** Data for the main results, or a stated reason.

**Assessment.** Gap.

**Claims affected.** None directly; it blocks re-analysis of D-01.

**What would close it.** Deposit raw transport and magnetization data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and analysis availability | departs | Topic 6 |
| P-2 | Uncertainties and calibration | departs | Topics 1-4 |
| P-3 | Controls and alternatives | departs | A-11, D-08; Topic 5 |
| P-4 | FFT processing and robustness | departs | D-01; Topic 3 |
| P-5 | Conclusions matched to results | departs | A-14, C-02 |
| P-6 | Internal consistency and recomputation | departs | A-08, A-10, D-06, D-10 |
| P-7 | Replicates | departs | Topic 4 |
| P-8 | In-film Mn content | departs | A-01, A-02 |
| P-9 | Blank and secondary-phase test | departs | Topic 2 |
| P-10 | Splitting against resolution, undoped controls | departs | D-01; Topic 3 |
| P-11 | Splitting scales with concentration | departs | D-06; Topic 5 |

## Effect on verdicts

No verdict changed.
