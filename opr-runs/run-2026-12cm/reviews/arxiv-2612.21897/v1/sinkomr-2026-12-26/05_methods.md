# Phase 5: Methods deep-dive

## Topic 1: PL intensity as a quality metric

**What the paper does.** Compares raw neutral-exciton peak heights over several spots per piece (Figs. 3c, 4b, 5) and reads them as quality and vacancy indicators (Sec. 3, 4.1). Several spots per piece and all points plotted: sound.

**What standard practice requires.** Correction for hBN-thickness interference and monolayer coverage [C-001]; an independent defect measure before assigning changes to vacancies [C-004].

**Assessment.** Gap. No correction, although Sec. 4.1 states interference changes intensity strongly. Fit or raw maximum and background handling are not stated; in Fig. 4a3 the 2.3×10⁴ peak sits on a 4–8.5×10³ background and equals the largest plotted point. In Fig. 4a the example spectra at 700, 750, 850 and 900 °C have neutral peaks (≈1870, 2900, 3600, 3120) above the largest plotted spot at that temperature (≈1550, 2450, 3100, 2700), by 300–500 counts; the processing that relates them is not described.

**Claims affected.** C-03, C-06, C-08, D-01, F-05.

**What would close it.** State the extraction, subtract background, correct for interference and coverage.

## Topic 2: Replication and reproducibility

**What the paper does.** One piece per condition; spots as repeats (five in Fig. 3, up to nine in Fig. 4).

**What standard practice requires.** Independent pieces as the unit of replication.

**Assessment.** Gap. Two CSA pieces with the same stated recipe (800 °C, 50 °C/min, 5 min) average 4168 (Fig. 3c) and 12605 (Figs. 4b, 5): a factor of 3.0 (FWHM 15.7 and 15.1 meV). Whether both series were measured with the same settings is not stated. This is larger than the CSA–WAF (1.5) and LV–OA (2.3) differences and comparable to the ramp effect (4.2).

**Claims affected.** C-06, D-01, D-06, F-05.

**What would close it.** Repeat pieces per condition, measured in one run with a reference sample.

## Topic 3: AFM morphology

**What the paper does.** One 800 nm image for each of AG, WAF, LV and CSA; no open-annealed image; area fractions quoted without method.

**What standard practice requires.** Several images per sample, segmentation statistics, unclipped heights (unverified judgement, P-20).

**Assessment.** Gap. The CSA island shapes differ visibly, which is informative; magnitude and reproducibility are not established. Height scale clips the tallest features.

**Claims affected.** B-01, B-03, B-04, B-05.

**What would close it.** Island-size and boundary-density statistics; line profiles.

## Topic 4: Annealing controls

**What the paper does.** As-grown, open, crucible, face-to-face and in-flux treatments of pieces from one growth: a well-chosen ladder of confinement, and a temperature series.

**What standard practice requires.** Separation of the factors that change together.

**Assessment.** Partly sound. Cap inventory (one cap against two facing), mechanical contact and weight are not separated; no dwell-time series; WAF temperature and time not varied; CSA pressure unit missing; thermocouple calibration and cooling rate not stated.

**Claims affected.** A-02, D-05, E-01, E-03, F-04.

**What would close it.** CSA with an uncapped partner, without weight, and at several dwell times.

## Topic 5: Trion weight and doping

**What the paper does.** Reads strong CSA trion emission as low defect density (Sec. 5).

**What standard practice requires.** Carrier density controlled or measured [C-002].

**Assessment.** Gap. Doping and air exposure move the ratio [C-002, C-001].

**Claims affected.** C-07.

**What would close it.** Gated devices, or lifetime and quantum yield.

## Topic 6: Resource and time accounting

**What the paper does.** Compares 1.5 h (or "two hours") of WAF with 5 min CSA dwell.

**What standard practice requires.** Like-for-like process time and measured consumption.

**Assessment.** Gap. No ramp, cooling, handling, Se mass or nitrogen volume.

**Claims affected.** E-01, E-02.

**What would close it.** A table of start-to-finish time and consumables for both routes.

## Topic 7: Availability

**What the paper does.** No data or code statement; spectra shown only as examples.

**What standard practice requires.** Data for the main figures in a repository (C-AVAILABILITY).

**Assessment.** Gap.

**Claims affected.** none.

**What would close it.** Deposit spectra, spot lists and AFM files.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code availability | departs | Topic 7 |
| P-2 | values agree across sections | departs | E-01 (1.5 h vs two hours) |
| P-3 | ratios recompute from figures | departs | D-02, D-06 |
| P-4 | figures match text | departs | B-03, F-03, Topic 1 |
| P-5 | controls for each effect | departs | Topic 4 |
| P-6 | rule for spot and image choice | not enough detail to tell | Topics 1, 3 |
| P-7 | alternatives tested | departs | C-07, F-05 |
| P-8 | evidence proportional to claim | departs | F-05, F-06 |
| P-9 | conclusions match results | departs | C-06 |
| P-10 | values beyond limits | complies | linewidths (≥7 meV) above those of encapsulated MoSe2 [C-013] |
| P-11 | processing described | departs | Topic 1 |
| P-12 | robust to background | not enough detail to tell | Topic 1 |
| P-13 | uncertainties | departs | Topic 2 |
| P-14 | calibration | departs | Topic 4 |
| P-15 | independent samples | departs | Topic 2 |
| P-16 | scatter versus differences | departs | Topic 2 |
| P-17 | interference correction | departs | Topic 1 |
| P-18 | doping control for trions | departs | Topic 5 |
| P-19 | vacancy measurement | departs | Topic 1, F-05 |
| P-20 | AFM statistics | departs | Topic 3 |

## Effect on verdicts

No verdict changed.
