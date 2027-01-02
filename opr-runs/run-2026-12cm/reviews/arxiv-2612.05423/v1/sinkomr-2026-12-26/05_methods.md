# Phase 5: Methods

## Topic 1: KPFM measurement

**What the paper does.** Heterodyne KPFM on one contacted wire, laser from below (p. 4); line profiles in Fig. 2.

**What standard practice requires.** Comparison with a model should account for tip and cantilever capacitive averaging and topography cross-talk [C-013].

**Assessment.** Sound: the illuminated and dark maps show a large, localised effect. Gap: mode, tip, lift height, calibration and line-profile processing are not in the main text; no instrument response is applied to the simulation.

**Claims affected.** B-04, B-05, C-03.

**What would close it.** KPFM parameters, repeat profiles, and a simulation convolved with the probe response.

## Topic 2: Simulation model

**What the paper does.** COMSOL drift-diffusion on a cylinder with wrap-around end contacts, direct recombination only (pp. 7-9).

**What standard practice requires.** The electrostatic environment of the measurement and the relevant recombination channels, or a stated reason to omit them (unverified judgement).

**Assessment.** Gap. The ITO layer 300 nm below, drawn in Fig. 1a, is not mentioned. An estimate (cylinder over a plane, effective permittivity 2.45 assumed, C' about 38 pF/m) puts 0.8 V at about 190 holes/µm, a mean net density about 2×10^17 cm^-3; 2 V across the dielectric corresponds to about 5×10^17 cm^-3, far above Nd,eff = 10^13. An omitted back electrode could therefore change the simulated potential and density substantially. Whether SI Figure S2 includes it is unknown.

**Claims affected.** C-02, C-12, E-01, F-06.

**What would close it.** State the geometry and boundary conditions; rerun with substrate, ITO and tip.

## Topic 3: Fitting and identifiability

**What the paper does.** Two sequential two-parameter fits (pp. 8-9).

**What standard practice requires.** Multiple starts, sensitivity, correlation and uncertainties (unverified judgement).

**Assessment.** Gap: none shown in the main text; fit residuals are visible (Figs. 2a, 3).

**Claims affected.** C-01, C-02, C-09, F-01.

**What would close it.** Covariance or profile likelihood, including C against absorbed flux.

## Topic 4: Consistency between measurements

**What the paper does.** Uses dark current, I-V and profiles from the same device.

**Assessment.** Gap: the dark-current limit is not used to test the fitted set (1.1 pA predicted by the ohmic estimate against < 0.2 pA). Sound: contact potentials under 2 V bias agree with the applied voltage.

**Claims affected.** C-06, F-02.

**What would close it.** Simulated dark I-V.

## Topic 5: Replication, uncertainty and availability

**What the paper does.** One device; no uncertainties; no data or code statement; SI not included on arXiv.

**Assessment.** Gap.

**Claims affected.** F-07, F-08 and every fitted value.

**What would close it.** Several wires, uncertainties, deposited data and model file, SI on the preprint server.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and model availability | departs | Topic 5 |
| P-2 | simulation reproducible | not enough detail to tell | Topic 2 |
| P-3 | uncertainties on fits | departs | C-02; Topic 3 |
| P-4 | KPFM and flux calibration | not enough detail to tell | Topic 1 |
| P-5 | control measurements | departs | B-09, A-01 |
| P-6 | alternatives tested | departs | B-05, D-01, E-04 |
| P-7 | profile processing described | not enough detail to tell | Topic 1 |
| P-8 | conclusions match results | departs | F-01 to F-08 |
| P-9 | second independent line | departs | F-04, F-07 |
| P-10 | values against benchmarks | departs | E-01, F-04 |
| P-11 | numbers consistent and recomputable | departs | C-06, E-03 |
| P-12 | figures show stated result | departs | C-03, C-13 |
| P-13 | separate data | complies | Figs. 1, 2 show distinct traces |
| P-14 | number of devices | departs | F-08 |
| P-15 | probe averaging | departs | C-03 |
| P-16 | electrostatic environment | not enough detail to tell | Topic 2 |
| P-17 | identifiability | departs | Topic 3 |
| P-18 | tests on unfitted data | departs | C-06, F-05 |
| P-19 | recombination channels | departs | E-01, D-10 |

## Effect on verdicts

No verdict changed.
