# Phase 5: Methods

## Topic 1: Source and fluence
**What the paper does.** Nameplate 500 µCi, decay correction, geometric factor over a visually estimated 1 cm x 2 cm window at 8.5 mm (Sec. II-B, Eq. 1).
**What standard practice requires.** A measured flux or dosimetry at the sample position, or a certified emission rate (unverified judgement).
**Assessment.** Gap. The 1/(2π) normalization assumes all decays emit forward; t_elapsed (about 52 d implied) and the calibration date are not given; foils and self-absorption are not modelled; no uncertainty.
**Claims affected.** A-02, B-01, B-02, E-01.
**What would close it.** Alpha spectroscopy at 8.5 mm with a calibrated silicon detector.

## Topic 2: Transport simulation
**What the paper does.** Two codes, depth profiles, NIEL-to-NRT conversion (Sec. II-C).
**What standard practice requires.** Versions, physics list, cuts, primary count, SRIM damage mode, Ed per material (unverified judgement).
**Assessment.** Sound in outline: the two codes agree on dose, and the per-alpha NbN dose passes a Bethe check. Gap: none of the listed settings is given; SRIM is about 2.3 times below Geant4 in DPA near the surface with no explanation beyond "model dependent"; the Ed sweep is announced and not shown; oblique incidence from an extended source at 8.5 mm is not modelled.
**Claims affected.** B-01 to B-04.
**What would close it.** A settings table and the source geometry in Geant4.

## Topic 3: Controls, allocation and statistics
**What the paper does.** Two irradiated and two control devices, apparently one chip half each (Sec. II-B implies it).
**What standard practice requires.** A control is present; allocation and spread should be stated.
**Assessment.** Controls are a real strength: they show shifts (DCR) that would otherwise be read as damage. Gap: n = 2 per group, chip half apparently confounded with treatment, no stated resolution for any null.
**Claims affected.** A-01, C-01, C-02, D-05, D-06.
**What would close it.** Several devices per chip in each group and repeated cooldowns giving a repeatability number.

## Topic 4: Data processing
**What the paper does.** LCR-DCR normalized to its own maximum and to a per-sweep current; log-linear DCR fits; level crossings (Sec. II-A, Fig. 5).
**What standard practice requires.** Stated extraction rules, exclusions, and absolute data beside normalized data.
**Assessment.** Gap. Fig. 5d does not follow from Fig. 5a; one Fig. 5c bar does not follow from Fig. 5b under the stated fit window; the bottom y label of one Fig. 5b panel and one Fig. 5d tick label are wrong. Normalization currents (caption) rise in both irradiated devices (17.2 to 18.1, 17.8 to 18.4 µA) and fall in both controls (19.9 to 19.4, 18.5 to 18.4 µA), while Fig. 4d Isw rises in all four; the DCR sweeps reach higher currents than these normalization values (up to 22.3 µA). The relation between these currents is not explained.
**Claims affected.** D-01, D-03, D-05, D-07, D-08.
**What would close it.** Release of the sweeps and the analysis script.

## Topic 5: Detector metrics
**What the paper does.** Tc, ΔTc, Isw, Ir, DCR, normalized count response.
**Assessment.** Gap: no absolute detection efficiency, no optical power monitoring, no timing jitter; definitions of Tc, ΔTc, Isw, Ir not given.
**Claims affected.** D-07, E-01, E-02.
**What would close it.** Count rate at fixed, monitored power.

## Topic 6: Irradiation conditions
**What the paper does.** Room temperature; bias state and delay to remeasurement not stated.
**Assessment.** Gap for the application claim: annealing and transient effects are not probed. The paper names other species and energies as future work.
**Claims affected.** E-01, E-02.
**What would close it.** Cold, biased irradiation with in-situ readout.

## Topic 7: Availability
**Assessment.** Gap: no data or code statement. The vector figures allowed the points of Fig. 5 to be read back.
**Claims affected.** none directly.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data availability | departs | Topic 7 |
| P-2 | code and analysis detail | departs | Topics 2, 4 |
| P-3 | uncertainties on headline values | departs | Topic 1 |
| P-4 | propagation to derived values | departs | B-01, B-02 |
| P-5 | calibration described | departs | Topic 1 |
| P-6 | control present | complies | Topic 3 |
| P-7 | allocation and blinding | not enough detail to tell | Topic 3 |
| P-8 | alternatives tested | departs | B-06 |
| P-9 | processing described | departs | Topic 4 |
| P-10 | raw beside processed | departs | D-07 |
| P-11 | robustness to choices | departs | D-03, D-04 |
| P-12 | evidence matches claim | departs | E-01, E-02 |
| P-13 | independent evidence lines | complies | electrical and optical |
| P-14 | conclusions match results | departs | E-02 |
| P-15 | values beyond limits | complies | none found |
| P-16 | consistent samples and values | departs | Topic 4 |
| P-17 | numbers recomputable | departs | A-02, D-03, D-04 |
| P-18 | figures show what text says | departs | C-03, D-02, D-04 |
| P-19 | separate panels, separate data | complies | Fig. 5 panels differ |
| P-20 | sample size | complies | stated as two per group |
| P-21 | effect sizes and limits | departs | C-01, D-06 |
| P-22 | exclusions disclosed | departs | D-03 |
| P-23 | scatter fits measurement | complies | Figs. 5a,b |
| P-24 | source fraction justified | departs | Topic 1 |
| P-25 | simulation settings stated | departs | Topic 2 |
| P-26 | absolute efficiency compared | departs | D-07 |
| P-27 | representative irradiation condition | departs | Topic 6 |
| P-28 | Tc repeatability | departs | C-02 |

## Effect on verdicts

No verdict changed.
