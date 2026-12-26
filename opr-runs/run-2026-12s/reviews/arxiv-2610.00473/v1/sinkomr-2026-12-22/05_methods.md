# 05 Methods

## Topic 1: Josephson spectroscopy and read-out

**What the paper does.** A voltage-biased Al junction emits at 2eV/h and Re Zin/R_bias is read from the DC I-V (p.2, Fig. 2d-e).

**What standard practice requires.** Weak-coupling inelastic tunnelling [C-007] and a stated emission linewidth [C-008].

**Assessment.** Sound in principle: the peak at V_JJ ≈103 µV corresponds to 49.8 GHz and matches Fig. 2e. Gap: no linewidth, no I0, no check that the weak-coupling condition holds, no calibration of the absolute Re Zin; extraction is in unsupplied material.

**Claims affected.** A-04, A-05, A-06, B-08.

**What would close it.** Linewidth bound, junction parameters, extraction formula in the main text.

## Topic 2: Circuit model and fits

**What the paper does.** Effective circuit with shunt loss on NbN, multi-parameter fit over 10-150 GHz (Fig. 2e); simulations for Figs. 3d and 4d with chosen τ, Lk and ε.

**What standard practice requires.** Fitted values with uncertainties, and residuals (P-9, P-11).

**Assessment.** The bare-cavity fit is good. For the trilayer the model is a qualitative match (3λ/2 offset about 12 GHz). Gap: parameters not in the main text; no uncertainties.

**Claims affected.** B-07, C-03, C-05, D-07, D-08.

**What would close it.** Parameter table and overlaid fitted peak positions.

## Topic 3: Extraction of linewidth, lifetime and coupling

**What the paper does.** τ is set by visual agreement of simulated and measured maps; coupling is shown by arrows on a colour map.

**What standard practice requires.** Fitted line shapes [C-005] and comparison of g with losses [C-009].

**Assessment.** Gap, and the largest one: no line cut, linewidth, Q, g or interval appears in the main text. Approximate cuts rebuilt from the Fig. 4b colour scale show the 62 GHz peak clearly and, at |V| about 2.5-3.5 V, two broad shallow minima near 170 and 180 GHz whose separation is of the order of their widths; this reconstruction is only indicative.

**Claims affected.** C-05, C-07, C-09, D-04, D-05, D-08, E-01.

**What would close it.** Line cuts with a two-mode fit and backgrounds shown.

## Topic 4: Controls, devices and comparisons

**What the paper does.** Three structures of increasing complexity; comparison with simulation.

**What standard practice requires.** A control where an effect should be absent, and the number of devices (P-5, P-10).

**Assessment.** The bare NbN cavity is a useful control for the graphene modes. No size series for the edge-scattering argument, no metal-plate control for the lifetime comparison, device count not stated.

**Claims affected.** C-07, C-08.

**What would close it.** A second cavity length or width; a like-for-like temperature comparison.

## Topic 5: Availability

**What the paper does.** No data or code statement; Supplementary Information referred to but not in the arXiv record.

**What standard practice requires.** Data for the main figures and the methods detail.

**Assessment.** Gap: several quantitative claims cannot be checked.

**Claims affected.** A-03, A-05, B-09, C-05, D-06, D-08.

**What would close it.** Post the Supplementary Information and the raw I-V maps.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code available | departs | Topic 5 |
| P-2 | samples and values agree | complies | 00 extraction; small differences in D-02, D-03 |
| P-3 | formulas and numbers recompute | departs | B-02, C-10 |
| P-4 | figures show what text says | departs | C-01, C-09, D-04 |
| P-5 | effect-absent comparison | departs | Topic 4 |
| P-6 | alternatives tested | departs | C-07, C-08, D-04 |
| P-7 | evidence proportionate | departs | D-05, E-01 |
| P-8 | benchmarks stated and fair | departs | C-06, C-08 |
| P-9 | processing described, raw shown | not enough detail to tell | Topic 2 |
| P-10 | number of devices | departs | Topic 4 |
| P-11 | uncertainties | departs | B-03, C-03 |
| P-12 | linewidth and extraction validity | not enough detail to tell | Topic 1 |
| P-13 | lifetime from fitted linewidth | departs | C-05, D-08 |
| P-14 | strong-coupling test | departs | D-05 |

## Effect on verdicts

No verdict changed in Phase 4. Phase 7 changed B-04 and C-04 (see 07_verification.md).
