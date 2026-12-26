# Phase 5: Methods

## Topic 1: Definition of gain

**What the paper does.** Gain is the pump on/off transmission ratio (p. 4). Unpumped transmission against field is shown for the perpendicular chip only (Fig. 2).

**What standard practice requires.** True gain (on/off minus insertion loss) where the amplifier's usefulness or a comparison is at stake [C-002]; SNR improvement or noise [C-001].

**Assessment.** Gap. The on/off data are clear and densely sampled in frequency, but net gain under in-plane field is unknown.

**Claims affected.** D-07, E-02, E-06 (and it is the qualifier on D-01, D-02, D-04).

**What would close it.** Unpumped |S21| against field relative to the switch-selected bypass, for the parallel chip.

## Topic 2: Field history and references

**What the paper does.** Both chips ramped to 2.5 T on Jan. 6 before the gain data; no flux removal (pp. 4, 10).

**What standard practice requires.** Sweep direction and hysteresis reported; a flux-free reference [C-001].

**Assessment.** Gap for the threshold values and the zero-field baseline; sound as disclosure, since the history is tabulated (Table III).

**Claims affected.** B-04, D-03, A-04.

**What would close it.** Warm above Tc, repeat the zero-field reference, then sweep up and down.

## Topic 3: Alignment

**What the paper does.** Mechanical alignment, no sensors, only the z coil driven (pp. 2, 8).

**What standard practice requires.** A misalignment estimate or nulling with the other coils [C-001].

**Assessment.** Gap. A 0.5° tilt at 1.5 T is 13 mT normal to the film, comparable to the normal field that removes gain.

**Claims affected.** D-02 (its value is a lower bound for this mounting), E-04.

**What would close it.** Angle scan with the x and y coils.

## Topic 4: Averaging, exclusion and fitting

**What the paper does.** Fig. 4 bottom averages over all settings; Fig. 5 averages over pump power with an outcome-based exclusion; Fig. 2 fits two sigmoids and a 1/H curve.

**What standard practice requires.** Stated averaging domain, exclusion counts, fitted functions with parameters.

**Assessment.** Gap. The Fig. 5 cell at 14.2 GHz, 300 µA, 0 T reads 20.5 dB, while the dB mean over 4–10 GHz of the matching Fig. 4 trace (22 dBm) is about 16 dB (±1.5, from a 0.5 GHz trapezoid reading). A mean in linear power would give about 19.6 dB, so this may be how the average was taken; it is not stated, and the other two pump powers also enter. The colour map is non-linear and hard to read quantitatively. Settings averaged in Fig. 4 bottom include badly pumped ones, so its level measures the chosen grid as much as the device.

**Claims affected.** D-03, D-08, D-09, B-03.

**What would close it.** State the domain; show maximum-gain (optimised) curves against field; release the grid data.

## Topic 5: Delay to kinetic inductance, and GL model

**What the paper does.** Delay converted with TWPASolver; GL from pyTDGL (pp. 4–5).

**What standard practice requires.** Stated inputs and their sensitivity.

**Assessment.** The delay measurement itself is smooth and clear, with the low-field quadratic region well resolved. The conversion inputs and GL parameter choices are not justified.

**Claims affected.** C-01, C-02, C-04.

**What would close it.** Zero-field delay, inductance budget, GL parameter scan.

## Topic 6: Uncertainty and replication

**What the paper does.** One chip per orientation; ±5 µA on Ic; fit bands in Fig. 2; no uncertainty on gain.

**What standard practice requires.** Repeatability across sweeps.

**Assessment.** Gap: differences of 1–3 dB are interpreted with no repeatability figure, and Table I scatters far beyond its error.

**Claims affected.** A-04, D-03, D-08, D-11.

**What would close it.** Repeated ramps.

## Topic 7: Data and code availability

**What the paper does.** No statement.

**What standard practice requires.** Data and analysis code, or a reason why not.

**Assessment.** Gap.

**Claims affected.** None directly.

**What would close it.** A repository with the gain grids and fit scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code availability | departs | Topic 7 |
| P-2 | uncertainties stated | departs | Topic 6 |
| P-3 | delay-to-L_k conversion documented | departs | Topic 5; C-01 |
| P-4 | zero-field and bypass references | not enough detail to tell | Topic 2 |
| P-5 | alternatives tested | departs | C-03, C-04, D-12 |
| P-6 | processing described and robust | departs | Topic 4 |
| P-7 | conclusions match results | departs | D-03, D-06 |
| P-8 | values and units consistent | departs | D-05, B-05, A-04; Eq. 3 writes the error term as O(ΔI³) where the central difference has O(ΔI²) |
| P-9 | derived numbers recomputable | departs | A-02, B-03, D-11 |
| P-10 | devices and field cycles | departs | Topic 6 |
| P-11 | true gain or insertion loss | departs | Topic 1 |
| P-12 | noise measured | departs | E-06 |
| P-13 | field history | departs | Topic 2 |
| P-14 | alignment quantified | departs | Topic 3 |

## Effect on verdicts

No verdict changed.
