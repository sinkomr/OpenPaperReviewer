# Phase 5: Methods

## Topic 1: Micromagnetic model and parameters

**What the paper does.** One disc (100 nm × 1 nm), A = 20 pJ/m, D = 1 mJ/m2, Ku = 0.8e6 J/m3, Ms = 1.1e6 A/m, α = 0.1 (pp. 1-2). No software, cell size, time step, temperature or pulse edges are given.

**What standard practice requires.** Enough detail to repeat the runs, and a check that results survive finer meshes and other parameters (unverified judgement; no source opened).

**Assessment.** Gap. The thin-film effective anisotropy is Ku - µ0 Ms²/2 = 8.0e5 - 7.6e5 = 4e4 J/m3 (field about 73 mT). The critical DMI 4√(A·K)/π is then about 1.1 mJ/m2, so D is near it (ratio about 0.9; about 0.65 if the disc’s demagnetising factor raises K to roughly 7e4). The film is very soft and close to the chiral instability, where multi-domain dynamics are expected. One parameter set does not show how general the maps are.

**Claims affected.** B-06, B-08, C-03, C-05, C-07.

**What would close it.** Report numerics and temperature; repeat key maps for a stiffer film and a finer mesh.

## Topic 2: Current and field profiles

**What the paper does.** Jc linear in x over ±50 nm; Hy,0 and ∇H fixed (Fig. 1(d), Fig. 4).

**What standard practice requires.** A wedge carries current of one sign, and its own field follows the current.

**Assessment.** Gap. Above ∇J = Jc,0/50 nm the current reverses inside the disc (half of Fig. 4(g)-(i)). Relative gradients at Jc,0 = 4e11 are 50-100 per µm against at most 0.5 per µm in the device. Hy does not scale with Jc.

**Claims affected.** A-06, C-04.

**What would close it.** Keep ∇J ≤ Jc,0/50 nm and scale Hy with Jc.

## Topic 3: Determinism test and symmetry

**What the paper does.** Initial state mz = +1 and non-negative average current in Figs. 3-4; both polarities only in Fig. 2 (uniform current).

**What standard practice requires.** Both initial states and polarities, or a symmetry argument.

**Assessment.** The simulations alone are incomplete, but the xz mirror closes the gap (C-08). The paper does not give this argument for the gradient.

**Claims affected.** C-08, E-01.

**What would close it.** State the mirror argument, or run initial mz = -1.

## Topic 4: Switching experiment

**What the paper does.** One width-graded device, ±4.5 mA along two directions, Kerr images (Fig. 5).

**What standard practice requires.** Current density, pulse width, applied field, film properties, a field-assisted reference, repeats and equal local current density in a comparison (unverified judgement).

**Assessment.** Gap. None of these is given. The before/after images are the only data, at low resolution, with no description of image processing.

**Claims affected.** D-01, D-03, D-04.

**What would close it.** Amplitude series with Hx = 0 and Hx ≠ 0, pulse trains, a current-flow model.

## Topic 5: Spin-polarisation identification

**What the paper does.** Perpendicular spins inferred from switching (p. 5).

**What standard practice requires.** A spin-torque measurement such as ST-FMR or harmonic Hall, as in the cited preprint of [33] (C-005).

**Assessment.** Gap. No torque or spin measurement on this device.

**Claims affected.** D-03, D-05.

**What would close it.** Harmonic Hall or ST-FMR on the same structure.

## Topic 6: Consistency of text and figures

**What the paper does.** Body text, captions and panels (pp. 3-4).

**What standard practice requires.** Matching figure references, axes and units.

**Assessment.** Gap, mostly cosmetic. The body swaps the axes of Fig. 4(d)-(f) and (g)-(i) relative to the caption and plots; it calls the simulated snapshots Fig. 5(a),(b) although they are Fig. 4(j),(k); the Fig. 4 caption gives Jc,0 = 0.4×10^19 A/m3 for 0.4×10^12 A/m2; Fig. 3(b) and (d) disagree at one point (B-05). Sound: the overlapping slices of the two Fig. 4 map sets agree.

**Claims affected.** B-05.

**What would close it.** Correct the labels and unit.

## Topic 7: Availability

**What the paper does.** Data on request; no code statement (p. 5).

**What standard practice requires.** Deposited data and input scripts.

**Assessment.** Gap. Neither the input files nor the map data can be checked.

**Claims affected.** all simulation claims.

**What would close it.** Deposit input scripts, map arrays and unprocessed Kerr images.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code available | departs | Topic 7 |
| P-2 | uncertainties and calibration | departs | Topic 4 |
| P-3 | null and positive controls | departs | D-01, Topic 4 |
| P-4 | alternatives tested by measurement | departs | D-03, D-05 |
| P-5 | Kerr processing described | departs | Topic 4 |
| P-6 | conclusions match results | departs | B-08, D-03, C-07 |
| P-7 | independent lines of evidence | complies | E-01 (simulation, experiment) |
| P-8 | physical limits on values | departs | C-04, Topic 2 |
| P-9 | consistency of values and references | departs | A-02, Topic 6 |
| P-10 | derived numbers recomputable | departs | D-02, B-08; D-07 agrees |
| P-11 | figures show what text says | departs | B-05, C-05, C-06 |
| P-12 | devices and repeats stated | departs | D-01, D-04 |
| P-13 | model inputs complete | departs | Topic 1 |
| P-14 | parameter and mesh variation | departs | Topic 1 |
| P-15 | both states and polarities | departs | Topic 3 |
| P-16 | experimental conditions and reference | departs | Topic 4 |
| P-17 | spin polarisation measured | departs | Topic 5 |

## Effect on verdicts

No verdict changed.
