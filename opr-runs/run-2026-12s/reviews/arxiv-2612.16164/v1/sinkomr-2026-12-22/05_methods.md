# Phase 5: Methods deep-dive

## Topic 1: Transient diffusivity

**What the paper does.** Fits the rear Cu-plate temperature under constant heating to a sigmoid and takes D ∝ 1/τ (pp. 8-9, Fig. 4).
**What standard practice requires.** A heat-conduction model with known boundary conditions, on a time scale that resolves diffusion in the specimen, such as the flash method [C-001].
**Assessment.** Gap. The die's diffusion time is milliseconds; τ is tens of seconds. The sigmoid has no physical model, its midpoint depends on fitted asymptotes and the record length (Al-heated τ is 92 s on all points, 96 s on the first 210 s by a reviewer refit).
**Claims affected.** C-03, D-01, D-02.
**What would close it.** Flash or thermoreflectance, or a lumped model of plates and contacts with a reference die.

## Topic 2: Steady-state rectification by flipping

**What the paper does.** Flips and remounts a dry, tweezer-clamped die between Cu plates; compares plate ΔT (pp. 7, 9).
**What standard practice requires.** Measured heat flux, controlled contacts, and a scheme that detects a small directional term on a large background [C-003]; a symmetric control. The bonded oxide rectifier cited as [7] used silver paste and estimated its contact resistance [C-009].
**Assessment.** Gap. Q is never measured, contacts dominate the ΔT, and plate ΔT changes by more than a factor of two between Fig. 5 and Fig. S2. Sound: repeated remounting and error bars show within-series repeatability.
**Claims affected.** C-05, C-12, E-04, E-05.
**What would close it.** Flux meters, a symmetric die, reversal of heat flow without remounting.

## Topic 3: Bias experiment

**What the paper does.** One forward constant-current series heated from Si (p. 10, Fig. 6).
**What standard practice requires.** Current and power reported; both current polarities and heat directions; switching in one mounting (judgement).
**Assessment.** Gap. Current not reported; biased rear temperature lies below the unbiased one throughout.
**Claims affected.** D-01, D-02, D-03.
**What would close it.** On/off switching at steady state without remounting, with heater and Joule power logged.

## Topic 4: Thermoelectric measurement

**What the paper does.** Voltmeter on the Cu plates; slope of ΔV against plate ΔT (Fig. 7).
**What standard practice requires.** Voltage and temperature at the same points, offsets removed [C-014]; a value compared with bulk Si [C-002].
**Assessment.** Gap: curved data, large offset, no uncertainty, contacts inside ΔT, doping unknown.
**Claims affected.** D-05 to D-08.
**What would close it.** Quasi-static reversed ΔT steps with on-die thermometry.

## Topic 5: Electrical measurement

**What the paper does.** Two-probe multimeter resistance, converted to resistivity (p. 6, Table 1).
**What standard practice requires.** I-V curves for a junction (judgement).
**Assessment.** Gap for the number; the polarity asymmetry itself is sound.
**Claims affected.** B-01, B-02.
**What would close it.** Four-wire I-V.

## Topic 6: Structural characterisation

**What the paper does.** XRD, SEM/EDS, XRF (Figs. 2, 3, S1).
**Assessment.** Sound for layer identity; gap for the Mo thickness and the XRF Mo fraction.
**Claims affected.** A-01, A-05.
**What would close it.** FIB cross-section; thin-film XRF model.

## Topic 7: Replication, selection and availability

**What the paper does.** At least three trials per direction; unstable trials excluded and repeated (p. 7); data on request (p. 27).
**Assessment.** Gap: specimen number for thermal data and the number of excluded trials are not stated; specimen counts elsewhere are given as "3-5".
**Claims affected.** C-08.
**What would close it.** A trial-by-trial table and deposited temperature logs.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 7 |
| P-2 | Uncertainties propagated to ratios | departs | C-03, C-05, D-05 |
| P-3 | Calibration | departs | Topic 2; pp. 7: only a no-specimen zero check |
| P-4 | Symmetric control | departs | C-12 |
| P-5 | Contacts, heating, Joule tested | departs | C-05, C-06, D-01 |
| P-6 | Exclusions disclosed | not enough detail to tell | Topic 7 |
| P-7 | Replication unit and number | departs | Topic 7 |
| P-8 | Fitting robust | departs | Topic 1 |
| P-9 | Internal consistency | departs | C-01, C-08 |
| P-10 | Conclusions match results | departs | C-12, E-04 |
| P-11 | Independent methods | departs | C-11 |
| P-12 | Within established limits | departs | C-03 (diffusion time) |
| P-13 | Diffusion time resolved | departs | Topic 1 |
| P-14 | Rectification against background | departs | Topic 2 |
| P-15 | Heat flow known | departs | C-05 |
| P-16 | ΔT and V at same points | departs | D-05 |
| P-17 | S magnitude plausible | not enough detail to tell | D-06 |

## Effect on verdicts

No verdict changed.
