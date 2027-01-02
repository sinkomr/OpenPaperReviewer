# Phase 5: Methods

## Topic 1: Intersecting-lines extraction

**What the paper does.** Two-load lines at nine pump settings per LO/IF bin; median of pairwise crossing temperatures (Eq. 4).

**What standard practice requires.** Constant mixer output noise over the pump range, or a correction [C-005]; recognition of quantum and match terms [C-003].

**Assessment.** Sound as an estimator: the median of pairwise crossings is a robust (Theil-Sen) line fit of intercept against slope, and Fig. 3 shows the raw lines and the full cloud. Gap: nothing separates gain-proportional mixer noise from input loss.

**Claims affected.** A-04, C-02, E-01, E-05.

**What would close it.** A cold attenuator step [C-005] or an independent mixer model.

## Topic 2: Checks and uncertainty

**What the paper does.** Fig. 4 linearity and per-pump TRF; crossing spread; closure.

**What standard practice requires.** Checks on information not used by the estimate; statistical and systematic budget.

**Assessment.** The closure is a real test (it uses different tunings) and is reported with its failure, which is a strength. Fig. 4 is not independent. No systematic budget. Calculation, with T* = Tc + f (Th - Tc) and f = -(77+30)/218 = -0.49: a 1 K error of the cold load shifts TRF by about 1.5 K, of the hot load by about 0.5 K. Hot-load compression c gives TRF ≈ 30 + 160 c K (c as a fraction): 1.6 K at 1 %.

**Claims affected.** C-01, C-03, E-03.

**What would close it.** Repeats, a compression test (for example with IF attenuation), load-temperature uncertainties.

## Topic 3: IF shot-noise calibration

**What the paper does.** Two normal-state bias points, no mismatch correction (Eqs. 2-3).

**What standard practice requires.** Mismatch correction or a bound (unverified judgement).

**Assessment.** Gap, openly stated by the paper in part. The stated sign of the bias is not supported. The calibration does not enter TRF, only the gain axes and T0.

**Claims affected.** B-03, B-04, F-03.

**What would close it.** Reflection measurement of the normal-state junction at IF.

## Topic 4: Sideband reconstruction

**What the paper does.** Equal sideband weights, iterative solution, at least three tunings per bin (Eqs. 10-11); closure.

**What standard practice requires.** Sideband ratio measured or bounded; regularisation and stopping rule stated (unverified judgement).

**Assessment.** The limitation is stated. Iteration count, α and start are missing. Fig. 7 extends to 366 GHz although with LOs up to 355 GHz (read from the Fig. 6b closure points 290-350 GHz) and IF up to 16 GHz, a bin at 366 GHz has only two tunings (350 and 355 GHz); the LO list or rule may differ for Fig. 7.

**Claims affected.** D-02, D-04, E-02.

**What would close it.** State the LO list per figure and the solver settings; release the code.

## Topic 5: Window test and repeatability

**What the paper does.** Reference and window configurations; Eq. 13; comparison with FEM and ΔTsys.

**What standard practice requires.** A null repeat; an independent measurement of the component [C-004].

**Assessment.** The formula is right and the band-average result matches expectation. No null repeat. The reference spectrum differs from Fig. 6a by about 6 K, which through dτ ≈ dT/(T + 295 K) ≈ 0.3 % per kelvin is comparable to 2 % transmission, most of the effect measured.

**Claims affected.** E-02, F-02, F-03, F-04.

**What would close it.** Reference repeated before and after the insertion, with the spread quoted as the precision.

## Topic 6: Availability

**What the paper does.** No data or code statement.

**What standard practice requires.** Data for headline figures and the analysis code.

**Assessment.** Gap; it matters because the contribution is a numerical implementation.

**Claims affected.** E-02.

**What would close it.** Deposit the hot/cold spectra and the pipeline.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | Topic 6 |
| P-2 | Analysis rewritable | departs | E-02; Topics 4, 6 |
| P-3 | Uncertainties stated | departs | C-01, E-03 |
| P-4 | Uncertainties carried through | departs | Topic 2 |
| P-5 | Calibration described | complies | Topic 3 |
| P-6 | Null control | departs | Topic 5 |
| P-7 | Protection against expectation | not enough detail to tell | F-03 |
| P-8 | Alternatives measured | departs | E-05 |
| P-9 | Processing described | departs | Topics 4, 2 |
| P-10 | Unprocessed data shown | complies | Figs. 3, 6 |
| P-11 | Robust to processing | not enough detail to tell | D-01 |
| P-12 | Independent evidence | departs | C-03, F-02 |
| P-13 | Conclusions matched | departs | E-01, E-05 |
| P-14 | Values consistent | departs | B-01, D-03, E-03 |
| P-15 | Figures labelled and as described | departs | C-07; Fig. 6a dotted lines unexplained |
| P-16 | Separate data distinguished | not enough detail to tell | E-02, Topic 5 |
| P-17 | Replication | departs | C-01, E-02 |
| P-18 | Scatter fits measurement | not enough detail to tell | D-03: quoted 0.26 K against kelvin-level scatter |
| P-19 | Gain-proportional noise testable | departs | C-02 |
| P-20 | TX separated from non-loss terms | departs | E-01, E-05 |
| P-21 | Compression checked | departs | Topic 2 |
| P-22 | Load-temperature sensitivity | departs | Topic 2 |
| P-23 | Mismatch correction | departs | B-03 |
| P-24 | Sideband ratio | departs | D-04 |
| P-25 | Independent component measurement | departs | F-03; [16] has one but no comparison is made |

## Effect on verdicts

No verdict changed.
