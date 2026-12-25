# Methods deep-dive

## Topic 1: Nonlocal thermal magnon measurement
**What the paper does.** Lock-in 2ω detection, angle-resolved fit (pp.2–3).
**What standard practice requires.** Angle dependence to isolate magnetic signal, and a harmonic separation; done.
**Assessment.** Sound. A2ω and its plotted errors scatter as expected (reduced chi-square near 1 for quadratic fits).
**Claims affected.** B-01, B-02, C-01.
**What would close it.** State averaging, error definition and repeats.

## Topic 2: Controls and nulls
**What the paper does.** AlOx-spacer device; Oersted estimate; monitoring of the Nb voltage.
**What standard practice requires.** A control differing only in the factor tested.
**Assessment.** Gap: Tc (and so Ic) differs; one device of each type.
**Claims affected.** C-04, E-01.
**What would close it.** Matched Ic, comparison at equal Is/Ic, field and device-number dependence.

## Topic 3: Normalization and derived quantity M
**What the paper does.** B from a separate reference and a one-ratio correction (App. D).
**What standard practice requires.** Published reference data and propagated uncertainty.
**Assessment.** Gap: B values absent, definitions conflict, no uncertainty.
**Claims affected.** D-01, D-02, D-08.
**What would close it.** Tabulate B with its device, current and uncertainty.

## Topic 4: Superconducting characterization and gap model
**What the paper does.** R(T), Ic(T) with and without ac heating, Eq. (2), BCS-type Δ0(T).
**What standard practice requires.** Comparison with the depairing current and a pair-breaking calculation [C-001, C-002].
**Assessment.** Ic(T) and heating calibration are a sound and useful measurement; the gap law and formula are not.
**Claims affected.** A-05, D-03, D-04, D-10.
**What would close it.** Resistivity, λ or Hc2 to get Idp; Usadel density of states.

## Topic 5: Availability
**What the paper does.** No public data or code (p.6).
**What standard practice requires.** A repository for the main results.
**Assessment.** Gap: M cannot be reconstructed without B.
**Claims affected.** D-08.
**What would close it.** Deposit data and the Eq. (3) code.

## Checklist close-out
| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code availability | departs | Topic 5 |
| P-2 | uncertainty carried to M | departs | D-02; Topic 3 |
| P-3 | control and alternatives | departs | C-04, E-01; Topic 2 |
| P-4 | processing described | departs | D-01, D-02 |
| P-5 | evidence matches claims | departs | E-01, E-02 |
| P-6 | internal consistency | departs | D-01, D-10, A-06 |
| P-7 | device number and scatter | not enough detail to tell | C-01; Topic 1 |
| P-8 | Ic against depairing current | departs | D-03 |
| P-9 | pair-breaking gap theory | departs | D-03 |
| P-10 | excitation energy in model | departs | D-05 |
| P-11 | control matched in Tc, Ic | departs | C-04 |

## Effect on verdicts
No verdict changed.
