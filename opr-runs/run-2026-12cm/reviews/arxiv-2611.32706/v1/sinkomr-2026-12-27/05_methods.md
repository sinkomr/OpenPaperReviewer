# Phase 5: Methods deep-dive

## Topic 1: structure determination

**What the paper does.** LEED periodicities, one DFT-relaxed model, XPS intensity ratio, STM, and P/Ir(100) LEED (pp. 3–6).
**What standard practice requires.** Testing competing models against data sensitive to atomic positions.
**Assessment.** Gap. Ir positions and layer order are not measured; no alternative model is computed. The LEED, STM and XPS observations themselves are sound and mutually compatible.
**Claims affected.** B-03, B-05, B-04, C-05.
**What would close it.** LEED I(V) or surface X-ray diffraction; Ir 4f spectra; DFT formation energies, STM images and core-level shifts for alternatives.

## Topic 2: lattice constant and moiré consistency

**What the paper does.** "approximately 4 Å" from LEED; a 1.9 nm period from a strained supercell, from the LEED inset and 1.7 nm from STM.
**What standard practice requires.** Calibrated values with uncertainties; moiré geometry of the unstrained lattices [C-007, abstract].
**Assessment.** Gap, but one that can favour the model: the unstrained lattices give 1.75 nm, matching STM, and the satellite ratio constrains a to about 3.83 ± 0.04 Å.
**Claims affected.** B-05, B-08, B-10.
**What would close it.** LEED scale calibration and a moiré analysis with error propagation.

## Topic 3: core-level spectroscopy and thermal ramp

**What the paper does.** Doniach–Šunjić fits with Shirley background; a 5 K/min ramp (pp. 5–6, 11).
**What standard practice requires.** Listed fit parameters and constraints [C-008, unverified].
**Assessment.** The spectra and the ramp are clear and well displayed, with data and fits shown at both ends. Gaps: widths, asymmetry, splitting and branching ratio unlisted; fitted branching ratios differ by eye between the doublets; coverage labels (0.5, 1 ML) undefined and at odds with the models (0.25 and 0.87 ML of P per Ir(111) surface atom); no diffraction after the ramp.
**Claims affected.** A-02, C-03, C-05, C-07, C-08, C-09.
**What would close it.** A fit-parameter table, a definition of ML, LEED after annealing and a repeat cycle.

## Topic 4: STM

**What the paper does.** Room-temperature images of 7 × 7 and 20 × 20 nm².
**What standard practice requires.** Line profiles and drift assessment.
**Assessment.** Atomic-scale periodicity and stripes are visible. The height profile the text mentions is absent; drift is invoked without measurement.
**Claims affected.** B-09, B-10, B-11.
**What would close it.** Profiles with axes; drift-corrected scans; simulated STM.

## Topic 5: ARPES and calculation

**What the paper does.** Two polarizations at 72 eV and 120 K; three photon energies; constant-energy maps; Ir 5d-projected supercell bands.
**What standard practice requires.** EDC/MDC analysis for statements about E_F; selection rules in a mirror plane [C-001]; unfolded or projected supercell bands [C-009, abstract].
**Assessment.** The measurements are a strength: sharp bands, both polarizations, a photon-energy series, and an explicit caveat about rotational domains. Gaps: energy resolution unstated, no EDCs, a 0.7 eV theory offset not quoted, no P or layer projection, slab thickness unstated.
**Claims affected.** D-03, D-04, D-05, D-07, D-08, D-09.
**What would close it.** Fitted dispersions, stated resolution, unfolded layer- and species-resolved bands.

## Topic 6: availability and replication

**What the paper does.** No data or code statement; preparation number not stated.
**What standard practice requires.** Deposited raw data and DFT inputs; number of preparations.
**Assessment.** Gap. Preparation conditions are reported in useful detail.
**Claims affected.** C-08, B-07.
**What would close it.** A data deposit with raw LEED, XPS, ARPES and structure files.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data deposited | departs | Topic 6 |
| P-2 | analysis reproducible | departs | A-03; Topic 6 |
| P-3 | uncertainties given | departs | B-05, B-11 |
| P-4 | calibrations described | not enough detail to tell (E_F referencing stated) | B-05; Topic 2 |
| P-5 | absent-effect comparison | departs | B-04 |
| P-6 | alternative structures tested | departs | B-03; Topic 1 |
| P-7 | processing described | not enough detail to tell | Topic 3 |
| P-8 | evidence matches claim size | departs | B-03, E-02 |
| P-9 | independent methods | departs for Ir positions and annealed phase | B-03, C-07 |
| P-10 | conclusions within results | departs | D-03, D-05, E-02 |
| P-11 | internal consistency | departs | A-02, A-04, D-01 |
| P-12 | numbers recompute | departs (matrix, strain); complies (density ratio) | B-06, B-07, C-04 |
| P-13 | number of preparations | departs | Topic 6 |
| P-14 | LEED scale and moiré | departs | B-05, B-08 |
| P-15 | XPS parameters and coverage | departs | Topic 3 |
| P-16 | STM drift and profiles | departs | B-10, B-11 |
| P-17 | ARPES geometry and crossings | complies (geometry); departs (crossings) | D-06, D-03 |
| P-18 | supercell bands unfolded | departs | D-07, D-08 |

## Effect on verdicts

No verdict changed.
