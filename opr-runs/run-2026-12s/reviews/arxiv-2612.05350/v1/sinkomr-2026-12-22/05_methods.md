# Phase 5: Methods deep-dive

## Topic 1: film preparation and characterization

**What the paper does.** PLD, SrTiO3 cap, CaH2 reduction (§4.1); XRD (Fig. 1c); R(T) (Fig. 1d). Rocking curves are in the missing Fig. S1.

**What standard practice requires.** Thickness, device geometry and the number of devices, since γ, ξ and d depend on them.

**Assessment.** Sound for phase identification; gap on geometry, thickness ("about 10 nm") and device count.

**Claims affected.** A-04, B-04, G-03.

**What would close it.** Channel dimensions, measured thickness, and which device gave each figure.

## Topic 2: harmonic transport

**What the paper does.** Keithley 6221 and SR860 lock-in, 1ω and 2ω, with bonded Al wires on an unpatterned film (§4.2).

**What standard practice requires.** Current amplitude and frequency, V2ω linear in I (V ∝ I²), lock-in phase, defined current path [C-001] [C-002].

**Assessment.** The field-odd signal and its disappearance above T_C are well shown. Gap: none of the four items is given.

**Claims affected.** B-02, B-04, D-05.

**What would close it.** Current and frequency sweeps on a patterned Hall bar.

## Topic 3: critical fields and agreement between panels

**What the paper does.** 50 % criterion, two angular models, a G-L temperature law (Fig. 1e, f).

**What standard practice requires.** Consistent temperature and device, fitted ξ and d, a check of paramagnetic limiting [C-004].

**Assessment.** Gap: Fig. 1e disagrees with Figs. 1f and 2d.

**Claims affected.** A-03, A-04, A-05.

**What would close it.** Raw sweeps and fit parameters.

## Topic 4: scaling analysis and phase diagram

**What the paper does.** Two power-law forms at 1 T; a B-T map (Fig. 2f, g).

**What standard practice requires.** Independent T_BKT, R_N definition, fit ranges, marker criteria [C-001].

**Assessment.** Gap.

**Claims affected.** C-01, C-02, C-03, C-04.

**What would close it.** V(I) exponents and R(T) analysis at each field.

## Topic 5: RF excitation and power calibration

**What the paper does.** A resistor emitter near the film; source power quoted; attenuation from a VNA measurement between two emitters (§2.4, §4.3, Fig. S8 missing).

**What standard practice requires.** Power referred to the device, a stated antenna or coupling path, detection limit from noise (unverified judgement).

**Assessment.** Gap. The use of a VNA to estimate loss is a sound step, but it is not shown and does not give the power in the film.

**Claims affected.** F-02, F-05, F-06, F-07.

**What would close it.** Figure S8, in-situ power calibration, noise spectrum.

## Topic 6: processing, offsets and controls under RF

**What the paper does.** Data are antisymmetrized in B (p. 6); the reason given is a symmetric signal from switching T or B. Fig. 5a, above 14 GHz, is shown times 20 with a noise band.

**What standard practice requires.** Unprocessed data beside processed, RF-off level, controls at each operating point.

**Assessment.** The antisymmetrization is disclosed and the ×20 scaling is labelled, which is sound. Gap: no raw data; RF-off level of 1.1-1.5 µV not discussed; T and B missing for Figs. 4e and 5; no control under RF at high frequency.

**Claims affected.** E-02, F-01, F-04, F-05.

**What would close it.** RF-on minus RF-off differences for ±B, above and below T_C.

## Topic 7: data and code availability, uncertainties

**What the paper does.** No statement; no error bars.

**What standard practice requires.** Deposited data and stated uncertainties.

**Assessment.** Gap.

**Claims affected.** none directly.

**What would close it.** A repository with the raw traces.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | departs | Topic 7 |
| P-2 | Uncertainties and calibration | departs | F-06; D-05; Topic 7 |
| P-3 | Controls and nulls | not enough detail to tell | C-06, E-04, F-01 |
| P-4 | Thermal and contact alternatives | departs | B-02, E-02, F-01 |
| P-5 | Processing and raw data | departs | E-02, F-04; Topic 6 |
| P-6 | Evidence in proportion | departs | G-02, G-03, G-04 |
| P-7 | Agreement between panels | departs | A-03, E-02, E-05, D-05 |
| P-8 | Number of devices | not enough detail to tell | Topic 1 |
| P-9 | Current scaling of R2ω | departs | B-02, B-04 |
| P-10 | Scaling fits and T_BKT | departs | C-01, C-03 |
| P-11 | Angular law and current direction | departs | D-05, D-03 |
| P-12 | Detection limit definition | departs | F-05, F-06 |
| P-13 | Parallel-field vortices | departs | C-04 |
| P-14 | 2D orbital analysis | departs | A-04, A-05 |

## Effect on verdicts

No verdict changed.
