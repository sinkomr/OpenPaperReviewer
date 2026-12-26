# Methods deep-dive

## Topic 1: Current-voltage measurement and the diode test

**What the paper does.** Sweeps current through zero in both directions and plots both branches (Fig. 1b, 1c, 4a-c). It defines eta from the switching and return currents of one sweep (Eq. 1, p. 8).

**What standard practice requires.** Comparison of the superconducting-to-normal currents of the two polarities [C-001].

**Assessment.** Gap. Showing both sweep directions is sound, and it is what lets a reader see that the switching currents are equal. The analysis then compares unlike transitions. Current steps (1-2 mA for Mo, about 0.5 mA for NbN) limit eta, and no markers, dwell times or repeats are given.

**Claims affected.** B-02, B-03, C-03, C-05, D-03, F-01.

**What would close it.** Switching currents for each polarity from repeated ramps that start at zero, with their spread.

## Topic 2: Comparison between cryostats

**What the paper does.** Measures a 128 nm Mo film at a nominal 4.5 K in a conduction-cooled and in a vapour-cooled system (Fig. 4a, b).

**What standard practice requires.** Only the cooling should change. This is a matter of logic.

**Assessment.** Gap. The idea is good. The normal-state resistance (7.4 against 2.7 ohm) and the switching current (12 against 4 mA) both changed, and neither change is mentioned. The second cannot come from better cooling.

**Claims affected.** C-01, C-04, D-01, F-03.

**What would close it.** One cryostat and one mounting, with exchange gas as the only variable; R(T) before each I-V set.

## Topic 3: The NbN control

**What the paper does.** Measures a 100 nm NbN film at 10 K to 20 mA in the CCR and at 12 K to 4 mA in the 14 T system (Fig. 4c, d).

**What standard practice requires.** One variable at a time, and both sweep directions wherever hysteresis is judged.

**Assessment.** Gap. A second material is a useful control, and the CCR data show that the hysteresis is not specific to Mo. The 14 T curve cannot show absence of hysteresis.

**Claims affected.** C-06, C-07, C-08, C-09, D-05.

**What would close it.** Both sweeps at 10 K over 20 mA in the 14 T system, and R(T) of the NbN film.

## Topic 4: Phase identification of the film

**What the paper does.** Assigns GI-XRD peaks to Mo, MoO2 and MoO3 and a Raman hump to MoO3 (Fig. 3).

**What standard practice requires.** The wavelength, the reference patterns and a composition measurement; sputtered Mo readily forms cubic nitrides with a similar Tc when nitrogen is present [C-006].

**Assessment.** Gap. The five sharp peaks fit one face-centred cubic sequence within 1%. The text and the figure disagree on which phase gives the main peaks.

**Claims affected.** A-02, A-03, A-04, A-05, A-08.

**What would close it.** Wavelength, refinement and N, C, O depth profiles.

## Topic 5: Thermal evidence and simulation

**What the paper does.** Argues for heating from the I-V curves and runs Energy2D with room-temperature properties and no Joule heating (Sec. 3.2.5).

**What standard practice requires.** Direct tests of heating, such as the electron thermometry of [C-003], and a model with the heat load and temperature of the experiment.

**Assessment.** Gap. The paper lists the model's limits openly (p. 10). No thermal quantity was measured in either system.

**Claims affected.** D-01, D-02, E-02, E-03.

**What would close it.** Sweep-rate and pulsed data, a thermometer on the film, and a model at 4.5 K with about 1 mW in the film.

## Topic 6: Replication, uncertainty and availability

**What the paper does.** Shows one Mo and one NbN film, with no uncertainties, repeats or data statement.

**What standard practice requires.** Number of samples and repeats, uncertainties, and access to the data.

**Assessment.** Gap, of minor weight: the effects are much larger than the reading error. Fig. 1b, 2b and 4a show the same sweep without saying so; the captions are otherwise consistent with a repeated panel.

**Claims affected.** none beyond those above.

**What would close it.** A statement of samples and repeats, and the raw I-V files.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Uncertainties and origin of values | departs | claims A-01, C-02, C-08, D-06; Topic 6 |
| P-2 | Numbers recomputable, acquisition described | not enough detail to tell | claims B-05, C-02; Topic 1 |
| P-3 | Citations match statements | departs | claims F-04, F-05; ref_31 |
| P-4 | Figures show what text says | departs | claims A-03, B-02, B-03, C-06; Topic 6 |
| P-5 | Same sample, contacts, conditions | departs | claims C-01, C-04; Topic 2 |
| P-6 | Alternatives tested by measurement | departs | claims A-08, D-01, D-04 |
| P-7 | Control differs in one variable | departs | claims C-07, D-05; Topic 3 |
| P-8 | Like switching currents compared | departs | claims B-02, C-03; Topic 1 |
| P-9 | Self-heating tested directly | departs | claims D-01, D-02, E-03; Topic 5 |
| P-10 | Phase identification backed | departs | claim A-04; Topic 4 |
| P-11 | Model matches the experiment | departs | claim E-02; Topic 5 |
| P-12 | Samples, repeats, choice of curves | not enough detail to tell | Topic 6 |
| P-13 | Data and files available | departs | Topic 6 |
| P-14 | Conclusions match results | departs | claims E-02, F-01, F-03 |

## Effect on verdicts

No verdict changed.
