# Methods deep-dive

## Topic 1: Device and DC transport

**What the paper does.** hBN-encapsulated etched graphene DQD with side gates, measured by DC transport at 280 mK (pp. 4-5, 14).

**What standard practice requires.** Stability diagrams over several cells and gate control of the couplings [C-003].

**Assessment.** Sound for establishing a DQD: repeated honeycomb, triangle pairs, diamonds and a Vt change. Gap: number of devices and the measurement circuit are not stated; SEM dimensions differ from the text.

**Claims affected.** A-01 to A-03, B-01, B-06, B-07.

**What would close it.** State devices measured, circuit and measured dimensions.

## Topic 2: Voltage-to-energy conversion

**What the paper does.** Capacitance model on triangle dimensions (pp. 7, 14); details in the Supplementary Material.

**What standard practice requires.** Lever arms with uncertainties from triangles or diamonds [C-003].

**Assessment.** Gap: lever arms are not given and the Supplement is unavailable. A ±10% scale change on detuning moves the fitted t only from 0.29 to 0.30 meV, but moves Γ substantially.

**Claims affected.** A-04, B-04, B-05, C-07, C-08.

**What would close it.** Publish the Supplement.

## Topic 3: Line-shape modelling

**What the paper does.** Fits one detuning cut with Eq. 1 and with a non-interacting Meir-Wingreen model (pp. 9-12).

**What standard practice requires.** Stated lead potentials, consistent units, uniqueness and error analysis [C-003].

**Assessment.** The model curve fits well. Gaps: prefactor conventions differ between Eq. 1 and Eqs. 2-4; Eqs. 3-4 carry a spin factor; bias-window placement is not stated in the text (the green curve implies a centred one), is not argued, and strongly affects t; Γ_L and Γ_R exchange without changing the fit; interdot charging equal to 2t is neglected.

Reviewer's test (digitized Fig. 3B, 237 points from a 600 dpi render; spinless Eq. 3; T = 280 mK; levels ε_avg ± (ε_δ - δ0)/2; μ_L,R = ±eV/2; least squares in t, Γ_L, Γ_R, δ0 from several starting points). Verification repeated it with its own digitization (204 column medians) and code; values below agree with that repeat.

| Assumption | t (meV) | Γ_L, Γ_R (meV) | rms (nA) |
|---|---|---|---|
| V = 0.66 mV, ε_avg = 0 | 0.29 | 0.036, 0.284 (or swapped) | 0.17 |
| ε_avg = ±0.05 meV | 0.086 | 0.08, 0.68 | 0.12 |
| ε_avg = ±0.05 meV, other solutions | 0.31 or 0.18 | 0.04, 0.23 or 0.03, 0.20 | 0.13 |
| ε_avg = ±0.1 meV | 0.20 | 0.035, 0.19 | 0.10 |
| ε_avg = ±0.1 meV, second solution | 0.086 | 0.10, 0.71 | 0.14 |
| ε_avg free | 0.205 (ε_avg = ±0.09) | 0.034, 0.19 | 0.095 |
| detuning scale ×0.9 / ×1.1 | 0.29 / 0.30 | 0.04, 0.16 / 0.04, 0.46 | 0.16 / 0.17 |
| sensitivity only: V = 0.55 mV | 0.09 or 0.26 | 0.14, 0.86 or 0.04, 0.56 | 0.17 |
| sensitivity only: V = 0.8 mV | 0.36 | 0.14, 0.04 | 0.16 |
| V = 20 mV (no window) | 0.085 or 0.17 | 0.39, 0.05 or 0.04, 0.07 | 0.46 |

The paper states V_DS = 0.66 mV, so the other widths only show sensitivity. The plotted green curve is reproduced with ε_avg = 0.000, t = 0.294, Γ = 0.036, 0.288 (rms 0.005 nA): the authors used a centred window. Rows with different digitizations give rms values that differ by a few 0.001-0.01 nA. The test does not show which solution is right; it shows that the data do not pick one without an argument for the window placement.

**Claims affected.** C-02 to C-09, D-01, D-04.

**What would close it.** State μ_L, μ_R and offsets; fit several V_DS and cuts together; include interdot Coulomb interaction.

## Topic 4: Uncertainty and replication

**What the paper does.** Gives t = 0.30 ± 0.025 meV and 0.15 ± 0.05 meV; other values have none.

**What standard practice requires.** A stated origin and propagation of each uncertainty [C-003].

**Assessment.** Gap: origin of the intervals is not stated; one fitted cut.

**Claims affected.** C-07, C-08.

**What would close it.** An error budget including model assumptions.

## Topic 5: Availability

**What the paper does.** States that data and code are in the paper and Supplement (p. 22).

**What standard practice requires.** Deposited data and code.

**Assessment.** Gap: neither is available in what was supplied.

**Claims affected.** D-07.

**What would close it.** A repository.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code | departs | D-07; Topic 5 |
| P-2 | uncertainties | departs | C-07; Topic 4 |
| P-3 | calibration | not enough detail to tell | A-04; Topic 2 |
| P-4 | control by Vt | complies | B-07 |
| P-5 | alternative line-shape causes | departs | C-06, C-09 |
| P-6 | fit procedure | departs | C-05; Topic 3 |
| P-7 | conclusions match results | departs | D-05, D-06 |
| P-8 | independent evidence | departs | C-07, D-01 |
| P-9 | prior records | departs | D-02, D-03 |
| P-10 | consistency | departs | A-01, C-04, C-10 |
| P-11 | number of devices | departs | Topic 1 |
| P-12 | Eq. 1 conditions and units | departs | C-02, C-03 |
| P-13 | bias window in model | not enough detail to tell | C-06; Topic 3 |
| P-14 | degeneracy | departs | C-07, C-08 |
| P-15 | separating couplings | departs | B-07; Topic 3 |

## Effect on verdicts

No verdict changed in Phase 6.
