# Methods deep-dive

## Topic 1: Sample and optical characterisation

**What the paper does.** AFM step at a flake edge, Raman and PL (Fig. 1).

**What standard practice requires.** Layer number from AFM and the Raman mode separation together [C-001]; a stated metric for any quality statement [C-002].

**Assessment.** Sound: both Raman modes and both excitons are shown with fits. Gap: separation of 21–22 cm⁻¹ points to 2–3 layers against a 3.9 nm step; text and figure differ for A1g; no quality metric.

**Claims affected.** A-01, A-02, A-03.

**What would close it.** Calibrated Raman maps over each device.

## Topic 2: Barrier extraction

**What the paper does.** J–V from 100 to 280 K, thermionic emission with image-force lowering, √E extrapolation (Figs. 2, 3).

**What standard practice requires.** Treat two contacts in series [C-003], use an injection area suited to lateral contacts [C-004], check the intercept against the Richardson prefactor, state fit windows.

**Assessment.** Sound: variable-temperature data on a fine voltage grid; an Arrhenius plot is shown; the Device B value can be approximately reproduced from it. Gap: sign errors in Eqs. 2 and 3; prefactor mismatch of 2e3–6e4; no series resistance; the 280 K data are missing from the fit; E and ε_r undefined.

**Claims affected.** B-03, B-04, B-05, B-06, B-07.

**What would close it.** Transfer-length structures, a two-junction fit, stated windows and intercepts.

## Topic 3: Switching measurements

**What the paper does.** 50 continuous ±15 V sweeps per device; symmetry ratio and switching window (Fig. 4).

**What standard practice requires.** Sweep rate and compliance stated; retention measured by reads over time, separate from endurance [C-008].

**Assessment.** Sound: all 50 cycles overlaid; derived ratios agree with the traces. Gap: no sweep rate, no time-domain read, drift in Device A not discussed, endurance data on another device and not supplied.

**Claims affected.** C-03, C-04, C-08, C-13, C-14, C-17.

**What would close it.** Pulse–read retention and relaxation on A, B, C; several sweep rates.

## Topic 4: Replication and design

**What the paper does.** Three devices of different W on one flake.

**What standard practice requires.** Several devices per condition, confounders varied independently.

**Assessment.** Gap: one device per width; width, position and local flake properties co-vary. Sharing one flake and one process is a sound way to reduce flake-to-flake differences.

**Claims affected.** B-07, D-03, D-04, D-05.

**What would close it.** A replicated, position-randomised width series on several flakes.

## Topic 5: Simulation

**What the paper does.** 1D equilibrium Poisson–Boltzmann with fitted barriers as inputs (Fig. 3c).

**What standard practice requires.** Stated parameters and a prediction that can be compared with data.

**Assessment.** Gap: parameters only in the missing Fig. S8; no independent prediction.

**Claims affected.** B-12.

**What would close it.** Publish parameters and code; compute current.

## Topic 6: Availability

**What the paper does.** Data on reasonable request; modified public code; supplement not on arXiv.

**What standard practice requires.** Archived data and code with the supplement.

**Assessment.** Gap: 12 supplementary figures and 2 tables unavailable.

**Claims affected.** B-09, B-10, C-15, C-16, C-18, C-19.

**What would close it.** Post the supplement, data and modified script.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | departs | Topic 6 |
| P-2 | Uncertainties on headline values | departs | B-05, B-09, C-13 |
| P-3 | Controls and alternatives measured | departs | B-03, D-02, D-04 |
| P-4 | Processing steps stated | departs | B-05, C-13 |
| P-5 | Evidence matches conclusions | departs | C-17, D-04, D-05 |
| P-6 | Consistency of values and text | departs | A-02, C-05, C-10 |
| P-7 | Independent devices per trend | departs | B-07, Topic 4 |
| P-8 | Two contacts and channel modelled | departs | B-04, B-06 |
| P-9 | Injection area considered | departs | B-02 |
| P-10 | Raman versus AFM layer number | departs | A-01 |
| P-11 | Quality metric for PL claim | departs | A-03 |
| P-12 | Retention separate from endurance | departs | C-03, C-17 |

## Effect on verdicts

No verdict changed.
