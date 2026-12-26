# Phase 5: Methods deep-dive

## Topic 1: Formulation design

**What the paper does.** Blends two PEO stocks prepared at equal nominal overlap ratio and mixes them by mass fraction (pp. 3-4).

**What standard practice requires.** Stocks characterised and verified; matched variable stated.

**Assessment.** Sound and clear design: within each series η0 changes by 1.3 at most while λE changes 9-30 times. Gap: the matched variable is nominal; c[η] is 0.37 and 0.74, not 0.5 and 1, and ηsp of the 0.5c* stocks differs by 2.

**Claims affected.** A-01, A-02, A-06, C-04

**What would close it.** Measured ηsp of each stock, with uncertainty.

## Topic 2: Stock integrity and reproducibility

**What the paper does.** One dataset per composition; no repeats, lots or solution age given.

**What standard practice requires.** Replicate preparations where a conclusion depends on one stock [C-002 reports aged solutions giving shorter times].

**Assessment.** Gap. The 175 ppm solution of the 0.5c* series disagrees with the neat 5000 kDa series by about 4 times in λE (Fig. 6b, SF4, Table 2). The paper does not mention it.

**Claims affected.** B-03, E-03, E-06

**What would close it.** Remake and remeasure the 0.5c* series alongside neat 5000 kDa at 175 ppm.

## Topic 3: DoS imaging and fitting

**What the paper does.** 2.65 µm/pixel, 19,000 fps, custom MATLAB, exponential fits (p. 4, Fig. 3).

**What standard practice requires.** Resolution limits, fit window and surface tension stated [C-003].

**Assessment.** Partly sound: the raw semi-log traces show long exponential branches well above pixel size for most blends. Gaps: no fit window, no Γ, no uncertainty; last radii are about 6-10 pixels; EC rate not constant for the weakest blends.

**Claims affected.** A-05, C-01, C-02, C-07

**What would close it.** Report windows, Γ and λE uncertainty.

## Topic 4: Extensional viscosity definitions

**What the paper does.** ηE from Γ/(Rε̇); ηEmax, ηE at εH 7.5 or 8, and ηE∞ (Fig. 4, SF6, SF7).

**What standard practice requires.** Terminal values only from a resolved terminal regime (reviewer judgement).

**Assessment.** Gap: ηEmax depends on the last resolved radius; ηE∞ fit not shown and exceeds ηEmax at cu = 0; Fig. 4a reaches about 32 Pa·s at 175 ppm while Table 2 gives 23; SF6 uses εH = 7.5, text says 8.

**Claims affected.** C-02, C-05, C-07, C-08

**What would close it.** Define each quantity and show the fit.

## Topic 5: Shear rheology

**What the paper does.** Double-gap Couette, steady flow (p. 4, Fig. 1c, SF1).

**What standard practice requires.** Elasticity measured if its absence is claimed.

**Assessment.** Sound for steady viscosity; no N1 or oscillatory data.

**Claims affected.** A-03, A-08

**What would close it.** SAOS and N1 with instrument floor.

## Topic 6: Internal consistency of tables and figures

**What the paper does.** Tables 2-3, Figs. 1-6, SI.

**What standard practice requires.** One value per quantity.

**Assessment.** Gaps: ru = 7% (Table 3) vs 3 (Figs. 1, 3) for 23 ppm, where 23/350 implies about 6.6%; tf 9 ms (Fig. 2) vs 7.4 ms (Table 3) at ru = 0.5%; 172 vs 175 ppm; Fig. 3 legend cu = 3 vs 4 ppm in Table 3.

**Claims affected.** A-04, B-02

**What would close it.** Correct the entries.

## Topic 7: Availability

**What the paper does.** No data or code statement; SI provided.

**What standard practice requires.** Data and analysis code available or described.

**Assessment.** Gap: radius traces and MATLAB code not available.

**Claims affected.** all

**What would close it.** Deposit R(t) files and code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 7 |
| P-2 | Code or repeatable analysis | departs | Topic 7 |
| P-3 | Uncertainties | departs | Topic 3 |
| P-4 | Constants and calibration | departs | A-05; Topic 3 |
| P-5 | Controls and alternatives | complies | neat stocks shown; E-06 |
| P-6 | Processing described | departs | Topic 3 |
| P-7 | Conclusions proportionate | departs | B-03, E-05 |
| P-8 | Values consistent | departs | Topic 6; C-03 |
| P-9 | Figures match text | departs | C-02 |
| P-10 | Replication | departs | Topic 2 |
| P-11 | EC resolution and window | not enough detail to tell | Topic 3 |
| P-12 | Surface tension stated | departs | A-05 |
| P-13 | Size dependence tested | departs | F-01, F-02 |
| P-14 | Terminal viscosity resolved | departs | C-02 |
| P-15 | Distribution vs concentration | departs | E-05, D-03 |
| P-16 | Shear elasticity measured | departs | A-08 |
| P-17 | Stock integrity checked | departs | Topic 2; E-06 |

## Effect on verdicts

No verdict changed.
