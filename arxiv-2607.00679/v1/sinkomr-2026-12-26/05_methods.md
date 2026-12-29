# Methods deep-dive

## Topic 1: Stress application and calibration

**What the paper does.** Piezo cell with displacement sensor; displacement converted by matching dTc/dsigma to Ref. [16] (p. 8).

**What standard practice requires.** A force measurement, or the reference's uncertainty carried through [C-001].

**Assessment.** Gap: Ref. [16] quotes 6% on its initial slope; no stress uncertainty appears here. The double transition is shown openly, which is sound.

**Claims affected.** A-01, B-05, E-04.

**What would close it.** Quote the conversion uncertainty.

## Topic 2: dHvA spectra and frequency assignment

**What the paper does.** FFTs over 3-15 T or 8-15 T, raw traces shown (Fig. 2).

**What standard practice requires.** A peak criterion, noise floor and window robustness (judgement).

**Assessment.** Sound at low stress, with raw data shown and beta and alpha peaks sharp. Gap at high stress for beta1 and gamma.

**Claims affected.** B-01, B-04.

**What would close it.** Several windows, stated criterion, per-frequency errors.

## Topic 3: Effective masses and thermometry

**What the paper does.** LK fits, 13-15 T, 90-325 mK, no temperature correction; gamma points above 250 mK omitted at -1 GPa (p. 8).

**What standard practice requires.** Matched temperature windows and a check of sample temperature [C-009].

**Assessment.** Gap: zero-stress gamma mass runs from 12.6 to 15.3 with the window. The heating is disclosed and shown, which is sound.

**Claims affected.** D-01 to D-06.

**What would close it.** Sample thermometry, matched windows.

## Topic 4: Magnetostriction

**What the paper does.** Capacitive dilatometer on a section of the same crystal; ratios to alpha (Sec. II B).

**What standard practice requires.** Independent absolute calibration for an absolute cross-check (judgement).

**Assessment.** Sound as a ratio test, confirmed by the harmonics; no absolute check. Eq. 5 is misprinted.

**Claims affected.** C-01 to C-03.

**What would close it.** Absolute magnetization amplitude.

## Topic 5: DFT comparison

**What the paper does.** FPLO LDA, relativistic, relaxed apical oxygen; masses at ezz = 0 and -1% (p. 9-10).

**What standard practice requires.** Comparison at matched strain.

**Assessment.** The calculation is well specified apart from the functional reference; the mass comparison is not at matched strain and no ratios are given.

**Claims affected.** D-04, D-05, E-01, E-06.

**What would close it.** Masses at -0.46% and a ratio table.

## Topic 6: Data availability and replication

**What the paper does.** One crystal; no data statement.

**What standard practice requires.** Deposited data (C-AVAILABILITY card).

**Assessment.** Gap: the vector figures allow refits but raw sweeps are not available.

**Claims affected.** B-01, D-01.

**What would close it.** Deposit sweeps and analysis code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data availability | departs | Topic 6 |
| P-2 | analysis repeatable | not enough detail to tell | Topic 2 |
| P-3 | same samples and values | complies | B-05; extraction |
| P-4 | recomputable numbers | departs | B-06, C-01 |
| P-5 | figures match text | departs | B-04, D-02 |
| P-6 | zero-stress comparison | complies | B-02 |
| P-7 | alternatives measured | departs | A-03, D-05 |
| P-8 | independent methods | departs | C-02 |
| P-9 | conclusion strength | departs | E-01, D-04, F-03 |
| P-10 | processing robustness | departs | Topic 2 |
| P-11 | raw data shown | complies | Fig. 2a |
| P-12 | sample size stated | complies | Topic 6 |
| P-13 | effect sizes with errors | departs | D-04, E-04 |
| P-14 | uncertainty carried through | departs | A-01 |
| P-15 | mass window and thermometry | departs | D-01, D-02 |
| P-16 | peak criterion | departs | B-01 |
| P-17 | force-based stress | departs | Topic 1 |
| P-18 | Dingle analysis | departs | A-03 |

## Effect on verdicts

No verdict changed.
