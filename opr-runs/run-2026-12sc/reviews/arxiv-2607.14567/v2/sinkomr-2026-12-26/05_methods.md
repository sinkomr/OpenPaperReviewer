# Phase 5: Methods deep-dive

## Topic 1: Four-probe transport and switching

**What the paper does.** Resistivity against temperature after single pulses and pulse trains, on several devices (Figs. 1, 2a; SI 5, 12-15). Before/after curves on the same device.

**What standard practice requires.** Onset, midpoint and zero-resistance temperatures distinguished, noise floor stated, sequence statistics. This is general transport practice (reviewer's judgement).

**Assessment.** Sound for the existence of the effect: the before/after contrast on one device is direct. Gap: one unnamed T_c criterion, onsets quoted as critical temperatures, no statistics of write and erase outcomes, and the Fig. 3d inset reads about ten times higher than Fig. 3d and 3e.

**Claims affected.** B-01, B-05, B-06, B-08, B-09

**What would close it.** A table per state of onset, midpoint and zero; repeated cycles; a corrected Fig. 3d inset.

## Topic 2: BKT and vortex analysis

**What the paper does.** V-I on log axes with slope-3 guides (Fig. 3b), S-shaped ρ(T), Arrhenius plot and a four-point U(B) fit (Fig. 3e), stiffness estimates (p. 7).

**What standard practice requires.** For BKT, α(T) rising through 3 and a consistent stiffness [C-005]; inhomogeneity and heating ruled out.

**Assessment.** Gap. The exponent is not fitted as a function of temperature, the data used are at the noise floor, and the expected BKT window for a 1.5 Ω sheet is far below a millikelvin if the whole film carries the current (reviewer's estimate, C-04). One stiffness expression is off by π (C-12).

**Claims affected.** C-03, C-04, C-07, C-11, C-12, C-14, C-15

**What would close it.** Low-noise I-V with fitted α(T), filtered lines, angle-dependent field data.

## Topic 3: Excluding Al-Si alloy formation

**What the paper does.** Single-pulse diffusion calculation, EDS and EELS after warm-up, normal-state resistance, reversibility, and an unshown sapphire control (p. 8; SI 3, 6).

**What standard practice requires.** A test in the state that superconducts, at a stated detection limit, and a dose matched to the training protocol.

**Assessment.** Gap. This is the decisive methods problem. Ion-implanted and quenched Al-Si reach 8.35 K and 6.2 K [C-001, C-002, C-003] and relax on heating. None of the paper's four arguments excludes a thin, reversible, metastable layer.

**Claims affected.** D-05, D-06, D-07, D-08, D-09, A-06, E-03

**What would close it.** Atom-probe tomography or cryogenic STEM-EELS on a never-warmed written region; sapphire and buffered-interface controls with data.

## Topic 4: Microscopy and structure-property link

**What the paper does.** Room-temperature HAADF-STEM, HRTEM and strain mapping of FIB lamellae, exposed and unexposed (Fig. 2b-f; SI 3).

**What standard practice requires.** Structure measured in the state whose transport is claimed, with counts and period distributions.

**Assessment.** Sound for the existence of periodic misfit dislocations (about 3.7 nm, matching the lattice mismatch). Gap for control: the SI reports no discernible period change and no switched state was imaged.

**Claims affected.** D-01, D-02, D-04, D-05, D-12

**What would close it.** Cryo-transfer microscopy of written and erased regions with grain statistics.

## Topic 5: Laser heating estimate

**What the paper does.** Transfer-matrix absorption and two-temperature model (Fig. 1d-f; SI 2; SI Fig. 16).

**What standard practice requires.** One set of inputs, stated absorbed fluence, comparison with melting and eutectic temperatures [C-006].

**Assessment.** Gap. Absorption is given as about 3% and 7%, peak temperature as 850, 900, 950 and about 1250 K (the last read from a log axis), against an eutectic of 850 K and Al melting at 933 K.

**Claims affected.** A-04, A-05, D-07

**What would close it.** A single documented simulation per fluence, with a damage-threshold calibration.

## Topic 6: Models (F-K, Bogoliubov-de Gennes, effective medium)

**What the paper does.** 2D Frenkel-Kontorova dynamics, a mean-field gap map and a puddle model (Fig. 2g-k; SI 4, 7, 8).

**What standard practice requires.** Stated parameters and a quantitative comparison with data.

**Assessment.** Gap: parameters are mostly not given and no model output is compared with a measured T_c, period or gap. The paper presents them as illustrations in places, which is the level they support.

**Claims affected.** D-11, D-12, D-13, D-14, D-15, D-16

**What would close it.** Parameters, code and a predicted T_c against spacing.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code availability | departs: no statement | Topic 6 |
| P-2 | uncertainties and criteria | departs: T_c criterion not stated | Topic 1; B-06 |
| P-3 | controls against ordinary causes | departs | Topic 3; A-06 |
| P-4 | selection, offsets and fits | not enough detail to tell | Topics 2, 6; C-11 |
| P-5 | evidence proportionate to claims | departs | D-04, D-05, C-07 |
| P-6 | text, figures, SI agree | departs | A-04, A-05, B-09, C-10, D-01 |
| P-7 | device and cycle counts | not enough detail to tell | Topic 1; B-13 |
| P-8 | zero, midpoint, onset | departs | Topic 1; B-06 |
| P-9 | BKT tests | departs | Topic 2; C-03, C-04 |
| P-10 | known Al-Si alloys | departs | Topic 3; D-06 |
| P-11 | structure in same state | departs | Topic 4; D-04, D-08 |
| P-12 | heating energy balance | departs | Topic 5; A-05 |
| P-13 | non-resistive probe | departs: none | C-16 |

## Effect on verdicts

No verdict changed.
