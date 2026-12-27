# 05 Methods

## Topic 1: Film growth and structure
**What the paper does.** PLD on Pt/Si, six thicknesses; SEM, XRR, GIXRD, EDX (pp.5-8, S1, S2).
**What standard practice requires.** Thickness, phase and composition of the films.
**Assessment.** Sound for thickness and phase. Gap: film Mn content and valence are not measured; EDX does not isolate Mn; PLD gas is not stated.
**Claims affected.** A-06, A-07, A-08.
**What would close it.** Quantified composition and a valence-sensitive measurement.

## Topic 2: DC switching and retention
**What the paper does.** 2 ms-pulse DC sweeps, tungsten tips, cycles 1 and 1000, 1e3 s retention (pp.8, 9, 24, S3-S5).
**What standard practice requires.** Stated compliance, step and dwell, several devices, cycle-resolved endurance (reviewer judgement).
**Assessment.** Loops and retention are shown for six thicknesses, which is a useful spread. Gap: one example per thickness, no device count, no endurance series, compliance not stated in the methods. LRS values of 14-60 ohm may include probe and 20 nm Pt electrode resistance (reviewer judgement); no short or bare-Pt reference is given.
**Claims affected.** B-03, B-04, B-07, D-01.
**What would close it.** Device statistics, endurance plot, four-point or reference-short check.

## Topic 3: XPS
**What the paper does.** Core levels of as-grown and switched films near electrodes (pp.12-15, Table S1).
**What standard practice requires.** Constrained doublets (2j+1 area ratios), controls with equal air exposure, spatial selectivity suited to the claim (reviewer judgement).
**Assessment.** Gap: Mn and surface-Sr fits break doublet ratios; Fig. 3d does not follow from Fig. 3k; no unswitched-electrode control; no charge reference or fit constraints stated. Table S1 averages do not match their entries (for example Vo· average 531.32 from 531.31 and 531.09; Vo·· average 532.19 from 532.24 and 531.63), and its Ti 2p columns put the main-peak energy under Ti3+, while Fig. 3 labels that peak Ti4+.
**Claims affected.** C-02 to C-09, A-07.
**What would close it.** Refit with constraints and tabulated areas; control electrodes.

## Topic 4: Compact model
**What the paper does.** Two-junction gap model with Poole-Frenkel leakage, fitted to one 25 nm loop (pp.17-22, Table S2).
**What standard practice requires.** Documented equations that reproduce the curves; fit quality; predictions independent of the fit.
**Assessment.** The closed-form Eqs. 9 and 11 reproduce the tabulated values. Gap: Eq. 7, kappa and g_tun are inconsistent; agreement is overstated; spike position and carrier densities are fitted to the data; no prediction is tested. The paper itself calls the simulation "a numerical proof of concept" (p.18).
**Claims affected.** D-02, D-03, E-01 to E-07.
**What would close it.** Code, residuals, and an out-of-sample prediction.

## Topic 5: Consistency and availability
**What the paper does.** Sample labels and values across text and figures.
**Assessment.** Gap: the 25 nm film is labelled SMTO27 in Figs. 2 and 8; the Fig. S3 caption lists 54, 110, 870 nm while the panels are labelled 54, 220, 450; donor/acceptor labels conflict; no data or code statement.
**Claims affected.** D-04, D-05.
**What would close it.** Corrected labels; data and code deposit.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 5 |
| P-2 | Analysis can be rewritten | departs | E-05; Topic 4 |
| P-3 | Uncertainties and calibration | departs | Topics 2, 3 |
| P-4 | Controls | departs | B-10, C-05 |
| P-5 | Alternatives tested | departs | D-02, C-05 |
| P-6 | XPS and fit steps | departs | Topic 3 |
| P-7 | Evidence for tier-3 claims | departs | C-09, D-02 |
| P-8 | Conclusions match results | departs | B-09, D-03 |
| P-9 | Internal consistency | departs | B-03, E-01, Topic 5 |
| P-10 | Devices, cycles, scatter | departs | B-04, D-01 |
| P-11 | RRAM protocol reporting | departs | Topic 2 |
| P-12 | Test of filamentary conduction | departs | C-09 |
| P-13 | Doublet area ratios | departs | C-03, C-06 |
| P-14 | XPS sees the region | departs | C-05 |
| P-15 | Fit independent of claim | departs | D-02, E-02, E-04 |

## Effect on verdicts
No verdict changed in Phase 5. Phase 7 changed E-06, D-04 and E-07 (see 07_verification.md).
