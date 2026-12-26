# Phase 5: Methods deep-dive

## Topic 1: Transference number by potentiostatic polarisation
**What the paper does.** Vincent-Bruce analysis, Li|molten-in glass fibre|Li, one run at 25, 65 and 85 °C (SI 1.2, Fig. S3). No voltage, fit, replicate or error.
**What standard practice requires.** A small stated voltage and bulk resistance resolvable against interfacial resistance [C-004, not opened; C-005].
**Assessment.** Gap. Interfacial arcs of 10-95 kΩ dominate; Is·Rs reaches about 40 mV. The result is (with Is, Rs read from the figure) a ratio of two small differences. The traces do reach a plateau at 65 and 85 °C; at 25 °C the current is still falling at 4000 s.
**Claims affected.** B-10, B-11, B-12.
**What would close it.** Stated ΔV ≤ 10 mV, fitted spectra, several cells, and PFG on 7Li and 127I.

## Topic 2: Conductivity and the quench experiment
**What the paper does.** EIS on coin cells, 0-110 °C, three compositions, heating and cooling (Fig. 3a, 3b); one doped quench (Fig. 3c).
**What standard practice requires.** Cell geometry, fitted spectra, replicates, and phase identification for metastable states.
**Assessment.** Sound: heating and cooling sweeps on three compositions give consistent Arrhenius branches and a clear break at the transition. Gap: no spectra, geometry or repeats; no diffraction on the quenched pellet; no undoped quench control; text exponents differ from Fig. 3a.
**Claims affected.** B-01, B-02, B-08, B-09.
**What would close it.** Operando PXRD with EIS and an undoped control.

## Topic 3: Structure and thermal analysis
**What the paper does.** SCXRD, PXRD with simulations (Fig. 2a, 2d), DSC with rate dependence (Fig. S2a), Raman.
**What standard practice requires.** Refinement statistics and CIF; assigned reflections.
**Assessment.** Sound: independent PXRD, DSC and Raman all show a reversible transition near 75 °C, and the two models match the patterns at 100 K and 373 K. Gap: no refinement data; unexplained intensity differences at 298-313 K; DSC sign words reversed.
**Claims affected.** A-02, A-06, A-09, A-12.
**What would close it.** CIF with statistics; fitted variable-temperature patterns.

## Topic 4: 7Li NMR and PFG
**What the paper does.** Static, MAS, CPMG T2, T1; PFG (SI 1.3).
**What standard practice requires.** Attenuation curves, temperatures, errors, integrals [C-008, not opened].
**Assessment.** Line shapes and T2 show a change at the transition. Gap: no PFG data or temperatures, Fig. S5d missing, no T1 curves, temperatures in text and methods differ.
**Claims affected.** C-01, C-03, C-04, C-07.
**What would close it.** Raw D(T), integrals and recovery curves.

## Topic 5: Computation
**What the paper does.** Static NEB for hopping, classical MD, MLIP solid-state NEB with DFT checks, boundary MD.
**What standard practice requires.** One protocol for compared barriers, convergence tests, stated endpoint mapping [C-009, not opened].
**Assessment.** Sound: the MLIP is tested on held-out trajectories and checked by VASP single points on the concerted band, and the SI states the limits of the rod-path and boundary models. Gap: LT and HT hopping barriers come from different set-ups; rod path not DFT-checked or converged; HT grain not simulated.
**Claims affected.** D-02, D-03, D-06, D-07, D-08, D-09.
**What would close it.** Matched LT/HT NEB, alternative endpoint mappings, HT boundary model.

## Topic 6: Consistency and availability
**Assessment.** Gap. tLi+ (0.10/0.65, 0.12/0.66, 0.17), conductivity exponents, DSC sign, T1 temperatures, PFG temperature, and sample of Fig. S5a disagree between sections. No data or code statement; CIF promised.
**Claims affected.** A-09, B-01, B-10, C-01, C-03.
**What would close it.** A consistency pass and a data deposit.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 6 |
| P-2 | Uncertainties on headline values | departs | Topics 1, 4 |
| P-3 | Calibration described | not enough detail to tell | Topic 4 |
| P-4 | Undoped quench control | departs | B-02, B-08 |
| P-5 | Alternatives measured | departs | B-04, B-12 |
| P-6 | Fitting and processing described | departs | B-14, C-02 |
| P-7 | Evidence for tier-3 claims | departs | B-12 |
| P-8 | Internal consistency | departs | Topic 6 |
| P-9 | Replicates | not enough detail to tell | Topic 2 |
| P-10 | Small ΔV, resolvable bulk resistance | departs | Topic 1; B-10 |
| P-11 | PFG data and temperatures | departs | C-01 |
| P-12 | NEB protocol and convergence | departs | D-02, D-08 |
| P-13 | Refinement statistics and CIF | departs | A-02 |

## Effect on verdicts
No verdict changed in Phase 5.
