# Phase 5: Methods deep-dive

## Topic 1: KOH etch-rate measurement

**What the paper does.** Profilometer depth on windows of 500, 510 and 520 µm between 20 and 300+ min, chips removed and dried between readings; 15 wt% KOH at 80 ± 4 °C, unstirred; cubic fit (Sec. III, Fig. 2 inset).

**What standard practice requires.** Temperature held or logged well enough to exclude it as the cause of the variation discussed; replicates; a fit to the stated data (unverified judgement, P-15).

**Assessment.** Gap. ±4 K is about ±22 % in rate (assumed activation energy 0.6 eV, recalled). The three series disagree by about 28 % at one time, and the fit follows one of them.

**Claims affected.** B-04, B-05, B-10.

**What would close it.** Bath temperature log, several chips per time, evaporation control, fit to all series or a reason for excluding two.

## Topic 2: Final window geometry

**What the paper does.** 13 h over-etch; d against a0 with a linear fit and a geometric line d = a − 523.17 (Fig. 2). The mask windows, etch chemistry and SEM views are documented.

**What standard practice requires.** d = a − √2 h for (111)-bounded cavities, with each chip's thickness h and the measured backside opening a (P-16, geometry).

**Assessment.** Gap. Thickness is not measured per chip (±15 µm gives ±21 µm in d); the line assumes about 370 µm without saying so; the (111) rate has no supporting source [C-035].

**Claims affected.** B-03, B-06 to B-09, B-13, B-14.

**What would close it.** Per-chip thickness, measured a and d, yield table.

## Topic 3: FIB milling and drift

**What the paper does.** Exposure series at fixed beam conditions; drift described; exposures above 10 s excluded with the reason stated.

**What standard practice requires.** Replicate apertures per condition; documented drift measurement (P-13).

**Assessment.** The exposure series is a sound design and the exclusion is disclosed. Gap: one aperture per time is apparent; drift rates have no shown data; two of the drift arithmetic statements do not reproduce.

**Claims affected.** C-04, C-08, C-10, D-01 to D-05.

**What would close it.** Several apertures per time, randomized milling order, drift data.

## Topic 4: Aperture metrology

**What the paper does.** TE bright- and dark-field and SE imaging from both sides; two-level profiles (Figs 5, 6). Imaging both faces in transmission is a sound way to see taper.

**What standard practice requires.** Stated edge criterion, scale calibration, an independent check such as TEM [C-012] (P-17).

**Assessment.** Gap. Edge criterion and calibration are not stated; the two 3 s profiles give 36.2 and 43.2 nm; the error bar covers one hole.

**Claims affected.** C-01, C-02, C-05 to C-07, C-09.

**What would close it.** Edge definition, calibration standard, TEM of a few holes.

## Topic 5: Finished device

**What the paper does.** States a 70 × 70 array with about 35 nm holes (Sec. III, IV) and computes its open area.

**What standard practice requires.** Images and a diameter distribution of the array itself [C-012] (P-18, P-19).

**Assessment.** Gap. No data on the device; pitch given as 0.45 and 0.6 µm.

**Claims affected.** E-04 to E-06.

**What would close it.** Full-array image and sampled exit diameters.

## Topic 6: Data availability

**What the paper does.** Data on request; no code.

**What standard practice requires.** A repository for the data behind the figures (C-AVAILABILITY).

**Assessment.** Gap, minor.

**Claims affected.** none.

**What would close it.** Deposit images, depth readings and diameter tables.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 6 |
| P-2 | Analysis repeatable | departs | Topic 4 |
| P-3 | Uncertainties carried through | departs | B-07, E-06 |
| P-4 | Calibration stated | departs | Topics 1, 4 |
| P-5 | Alternative causes tested | departs | B-05, B-08 |
| P-6 | Raw data for headlines | departs | E-04; Figs 5, 6 comply |
| P-7 | Robust to data selection | departs | B-07, B-10 |
| P-8 | Conclusions match results | departs | B-13, E-10 |
| P-9 | Independent measurements | departs | C-07 |
| P-10 | Values consistent | departs | C-02, E-05 |
| P-11 | Derived numbers recompute | departs | D-03, D-04, B-09 |
| P-12 | Figures match text | departs | B-09 |
| P-13 | Numbers of samples | departs | B-12, E-01 |
| P-14 | Exclusions disclosed | departs | C-04 complies; C-09 does not |
| P-15 | KOH temperature control | departs | Topic 1 |
| P-16 | Window geometry inputs | departs | Topic 2 |
| P-17 | Independent pore check | departs | Topic 4 |
| P-18 | Array diameters measured | departs | Topic 5 |
| P-19 | Effective size stated | complies | p.6 names the exit diameter; C-07 |

## Effect on verdicts

No verdict changed in Phase 5. Phase 7 changes are logged in 07_verification.md.
