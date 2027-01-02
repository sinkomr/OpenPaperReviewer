# Phase 5: Methods deep-dive

## Topic 1: Electrochemistry and replication

**What the paper does.** Half cells against Li, 3–4 mg/cm², 70% active material, 20 mA/g, 30 °C; activation of 80 pulses at 50 °C (pp. 24–25; Fig. 2).

**What standard practice requires.** Replicate cells, spread, coulombic efficiency and the mass basis (judgement; no source cited).

**Assessment.** Sound: conditions are stated in detail and a same-route Ni reference is measured. Gap: no number of cells, no error bars, no coulombic efficiency although Fig. 2f shows charge above discharge for all 100 cycles.

**Claims affected.** B-04, B-07, D-04, E-01

**What would close it.** Replicates with spread and a coulombic-efficiency trace.

## Topic 2: Activation protocol and what "no voltage fade" is measured against

**What the paper does.** Energy and voltage are quoted after activation; pristine values are given beside them (p. 8).

**What standard practice requires.** The reference cycle for fade is stated, and the change during formation is reported.

**Assessment.** Gap: the ~0.3 V drop in average voltage between pristine and activated states (reviewer calculation from 682/190 and 843/256) is not stated as a loss, although both sets of numbers are given (pp. 4, 8).

**Claims affected.** B-07, F-01

**What would close it.** Average voltage for every cycle from the first, including activation.

## Topic 3: Electron ptychography and STEM

**What the paper does.** One ~7.5 × 7.5 nm 4D-STEM field, five probe modes, 8 slices of 35 Å, deep-image-prior regularization, dose ~1.4 × 10^5 e−/Å² (pp. 29–33).

**What standard practice requires.** Finite depth resolution that depends on convergence angle and energy [C-011]; simulation checks for weak features (judgement).

**Assessment.** Sound: acquisition and reconstruction are described in unusual detail, with code named, and pristine and activated HAADF images are both shown. Gap: one field and one line per slice; no simulation; which reconstruction (pixelated or regularized) is plotted is not stated; no raw data.

**Claims affected.** C-02, C-03, C-04, C-07

**What would close it.** Several fields, occupancy maps with errors, simulated validation, dose series.

## Topic 4: Diffraction refinement

**What the paper does.** Synchrotron data, LaB6 calibration, TOPAS two-phase model with selective broadening (pp. 25–26; Figs. 1a, 3a).

**What standard practice requires.** Standard uncertainties and interpretation of fit indices [C-012].

**Assessment.** Sound: synchrotron data and a physically motivated two-phase model, with the authors noting the occupancy limitation. Gap in the main text: no uncertainties, R factors or spinel fraction.

**Claims affected.** A-01, C-05, C-06, C-08

**What would close it.** Refinement table with fractions and uncertainties.

## Topic 5: X-ray spectroscopy

**What the paper does.** Hard XAS with foil calibration and soft mRIXS-iPFY; ex-situ samples held 6 h at voltage (pp. 25, 33–35).

**What standard practice requires.** Valence against references or fits with uncertainty (judgement).

**Assessment.** Sound: two element-specific probes, standards measured, bulk-sensitive iPFY. Gap: relaxed ex-situ states do not show kinetic hysteresis; fits are supplementary; no uncertainties.

**Claims affected.** D-01, D-04, D-05, D-10

**What would close it.** Operando or short-hold series; stated uncertainties.

## Topic 6: Controls on composition and protocol

**What the paper does.** N20 reference; Cr–Mn series; pulsed N20 and 4.5 V cut-off in the supplement.

**What standard practice requires.** A claimed mechanism is tested where it should be absent, with the same measurements.

**Assessment.** Gap: structure is measured for C20 only, so neither the composition trend nor the necessity of each ion is tested structurally; no gas analysis.

**Claims affected.** D-10, E-02, E-06, F-01

**What would close it.** Structure for C35 and a matched control; OEMS.

## Topic 7: Availability and completeness

**What the paper does.** No data or code statement; software named; Supplementary Notes, 20 figures, 6 tables and a video referred to but absent; reference list lacks entries 1–38.

**What standard practice requires.** Data and analysis available or described well enough to repeat [checklist card C-AVAILABILITY].

**Assessment.** Gap: the supplement and 38 references are missing from the posted version.

**Claims affected.** A-05, A-08, A-10, B-03, B-05, B-08, B-11, C-08, D-02, E-07

**What would close it.** A revised version with the full reference list, supplement and raw 4D-STEM data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | control comparison | departs | Topic 6; E-02, E-06 |
| P-2 | uncertainties | departs | Topics 1, 4, 5 |
| P-3 | replication | departs | Topic 1, 3 |
| P-4 | alternatives tested | departs | C-04, B-10, D-10 |
| P-5 | representative choice | not enough detail to tell | Topic 3; C-02 |
| P-6 | independent evidence | departs | D-10, D-04 |
| P-7 | recomputable numbers | complies | D-07, E-01; exception B-09 (wording) |
| P-8 | availability | departs | Topic 7 |
| P-9 | conclusions match results | departs | B-07, B-09, F-02 |
| P-10 | processing described | not enough detail to tell | Topic 3 |
| P-11 | ptychography validation | departs | Topic 3; C-03, C-04 |
| P-12 | Rietveld reporting | not enough detail to tell | Topic 4; supplement |
| P-13 | valence quantification | not enough detail to tell | Topic 5; D-01 |
| P-14 | DFT settings | complies | A-10 (ferromagnetic only) |
| P-15 | structure after cycling | departs | B-10 |

## Effect on verdicts

No verdict changed.
