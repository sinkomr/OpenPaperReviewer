# Phase 5: Methods deep-dive

## Topic 1: TENG electrical metrology

**What the paper does.** Voc with a 100 MΩ probe, Isc with an electrometer, force from a load cell (p. 18); one trace per composition (Fig. 2).
**What standard practice requires.** An open-circuit reading needs an input impedance far above the source impedance; replicate devices and matched force (unverified judgement; the internal check is the paper's own load sweep).
**Assessment.** Gap. The 100 MΩ reading disagrees with the load sweep; no replicate devices; enhancement over PU depends on rig (about 5× and 1.3× at about 100 N). Sound: force monitored; load-resistance sweep, long-cycle run and a PU control at high load are reported.
**Claims affected.** B-01, B-02, B-03, B-07, D-02.
**What would close it.** Electrometer-grade Voc, stated probe connection, at least three devices per composition, raw traces.

## Topic 2: Dielectric measurement

**What the paper does.** LCR parallel-plate on films and one pellet (pp. 20–21, Table S2).
**What standard practice requires.** Intimate electrodes, known thickness and area, a reference film, agreement with mixing bounds [C-003].
**Assessment.** Gap. PU ε′ = 1.23; composite above the parallel bound; film electrodes not described; repeats described for a pellet only.
**Claims affected.** C-05, C-06, F-02, F-03.
**What would close it.** Sputtered electrodes, several films, reference material, pellet density.

## Topic 3: Surface measurements (KPFM, pull-off, roughness)

**What the paper does.** Uncalibrated KPFM on four films; 10 µm punch pull-off, n = 3; 3D roughness.
**What standard practice requires.** Sign convention and calibration for CPD; roughness small against contact size for adhesion (the cited nanoindentation study polished crystals to below 10 nm [C-001]).
**Assessment.** Gap for adhesion and work function; the CPD trend and the roughness trend are shown clearly and the calibration limit is stated.
**Claims affected.** C-01 to C-04, C-07, F-04.
**What would close it.** Calibrated, repeated KPFM; adhesion with a probe larger than the roughness or on matched-roughness films.

## Topic 4: Nanoscale IR and Raman

**What the paper does.** Nano-FTIR line scan, PsHet, Raman before and after cycling.
**What standard practice requires.** Sample identity stated consistently; reference spectra of unused surfaces; substrate signal excluded (logic).
**Assessment.** The composite line scan is a clear, sound measurement. Gaps: PsHet substrate conflict; band assignments that differ between Fig. 4 and Fig. S7; substrate bands in PDMS Raman [C-004] [C-005] [C-006].
**Claims affected.** C-09 to C-14.
**What would close it.** Unused-PDMS reference, confocal depth control, correct captions.

## Topic 5: DFT

**What the paper does.** CRYSTAL23, PBE0-D3, bulk periodic cell.
**What standard practice requires.** Numbers matching the figures; tensors and projections given (unverified judgement).
**Assessment.** Method choice is stated in useful detail, and the paper says bulk results do not describe the interface. Gaps: ε, gap type and PDOS character disagree with the plots, and the mode ranking holds only in the far infrared; input files not supplied.
**Claims affected.** E-01 to E-05, F-06.
**What would close it.** Deposit inputs and outputs; tabulate ε tensors, band edges, projected weights.

## Topic 6: Statistics, reporting and availability

**What the paper does.** "±" on several values; n = 3 for thickness, pull-off, pellet permittivity, humidity.
**Assessment.** Gap. Device-level n and the meaning of ± for electrical values are not stated. No data or code statement. Unit and label errors (charge, current, roughness). The printed humidity fit is unusable.
**Claims affected.** B-01, B-05, C-07, D-07.
**What would close it.** Data deposit; defined uncertainties; corrected units.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data availability statement | departs | Topic 6 |
| P-2 | code and analysis detail | departs | Topic 5 |
| P-3 | defined uncertainty on headlines | departs | B-01, B-07 |
| P-4 | uncertainty propagated | departs | Topic 6 |
| P-5 | calibration of instruments | departs | C-02; Topic 3 |
| P-6 | control without the effect | departs | B-03, F-02 |
| P-7 | randomisation or blinding | not enough detail to tell | Topic 6 |
| P-8 | alternatives tested | departs | F-02, F-04 |
| P-9 | processing steps described | not enough detail to tell | Topic 4 |
| P-10 | unprocessed data shown | not enough detail to tell | Topic 4 |
| P-11 | robust to processing | not enough detail to tell | C-10 |
| P-12 | evidence proportionate | departs | F-02, F-06 |
| P-13 | independent lines of evidence | departs | F-02 |
| P-14 | conclusions match results | departs | F-02 to F-06 |
| P-15 | values beyond limits | departs | C-05 |
| P-16 | same values and units | departs | B-05, C-07, A-04 |
| P-17 | recomputable numbers | departs | D-07; B-07 complies |
| P-18 | figures show what text says | departs | E-01, E-03, C-14 |
| P-19 | separate panels, separate data | departs | C-12 |
| P-20 | number of independent devices | departs | B-01, B-06 |
| P-21 | effect size with uncertainty | departs | B-03 |
| P-22 | representative data choice | not enough detail to tell | C-01 |
| P-23 | scatter fits measurement | not enough detail to tell | D-06 |
| P-24 | open-circuit input impedance | departs | B-02 |
| P-25 | mixing bounds | departs | C-05 |
| P-26 | roughness against punch size | departs | C-03 |
| P-27 | computed values match plots | departs | E-01 to E-05 |

## Effect on verdicts

No verdict changed.
