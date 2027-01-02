# Phase 5: Methods deep-dive

## Topic 1: Devices and gating

**What the paper does.** hBN-encapsulated graphene on 35-64 nm Bi2Se3, planar Au/Cr contacts etched through the top hBN, Pd top gates (pp. 2, 7-8; Table I).

**What standard practice requires.** Thicknesses, imaging, and a gate characterization.

**Assessment.** Sound for structure (TEM, EELS, AFM). Gap: no capacitance, filling-factor calibration, hysteresis or drift data; contact widths for BK41 and BK47 and channel dimensions are not stated.

**Claims affected.** A-02, D-04.

**What would close it.** Landau fans, gate sweeps in both directions and a dimension table.

## Topic 2: Two-terminal resistance measurements

**What the paper does.** Two-terminal resistance in many configurations, at 0.075 and 4.2 K (Figs. 2, 4, S2, S3).

**What standard practice requires.** Non-local or Corbino measurements to separate edge from bulk; stated excitation and line resistance [C-001, C-004].

**Assessment.** Sound: configuration and temperature dependence. Gap: the circuit, excitation and series resistance are not described; apart from one four-terminal curve (Fig. S2c) there is no non-local test; values are shown mostly on log axes without uncertainty. The 12.9 kΩ plateaus of Fig. 4d show that series resistance is small in BK41.

**Claims affected.** B-02, B-06, C-07.

**What would close it.** Measurement description, non-local data and a table of plateau values.

## Topic 3: Edge-network models

**What the paper does.** Landauer-Büttiker networks for junctions (Eqs. 3-8) and contacts (Eqs. 9-14).

**What standard practice requires.** Predictions compared with data, including limits of the assumptions.

**Assessment.** The arithmetic is sound: the review reproduces 13/8, 1.958 and Eq. (14). Gaps: the six-terminal prediction at ν = ±2 moves only from 5/3 to 13/8 between no and full equilibration; the two-terminal junction data lie outside the model; the contact model cannot exceed h/e² on an adjacent segment.

**Claims affected.** C-02, C-04, D-03, B-07.

**What would close it.** Fits with stated parameters, including electron transmission below one or inter-edge backscattering for the contact model, and any bulk channel for the junction model.

## Topic 4: Tight-binding simulations

**What the paper does.** Kwant, 100 T, disordered and doped contact regions, 25-35 disorder realizations (pp. 10-11; SI E-G).

**What standard practice requires.** Parameter sensitivity, controls that isolate each ingredient, and code.

**Assessment.** Sound as an illustration that wider disordered contacts equilibrate better; Fig. S6d is a useful control on contact disorder. Gaps: no zero-doping width sweep, no sensitivity to W_c or V_g, no code; the site count (644 622) does not match the stated rectangle (about 416 000 sites), perhaps because of the irregular shape.

**Claims affected.** D-05, E-02, E-03.

**What would close it.** Released code and the control sweeps.

## Topic 5: Sampling and reporting

**What the paper does.** Four samples; one each carries the junction and contact-breakdown results; the SI notes many moiré-gapped samples.

**What standard practice requires.** Device counts, selection rule, data availability.

**Assessment.** Gap: no yield, no selection rule, no data or code availability statement; SI refers to an analysis to be published elsewhere.

**Claims affected.** B-06, D-04, D-05.

**What would close it.** A device table including failures, and deposited data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Edge versus bulk conduction | departs | C-07; Topic 2 |
| P-2 | Linear, non-hysteretic gating | not enough detail to tell | A-02 |
| P-3 | Uncertainties and read window | departs | B-02; Topic 2 |
| P-4 | Temperature and configuration tests | complies | B-01, B-03 |
| P-5 | Junction values discriminate | departs | C-02, C-04 |
| P-6 | Junction field/temperature dependence | departs | C-02, C-05 |
| P-7 | Models reproduce data | departs | D-03, B-07; Topic 3 |
| P-8 | Contact doping measured | departs | D-01 |
| P-9 | One-factor controls | departs | D-04; Topic 4 |
| P-10 | Internal numbers agree | departs | A-06, A-08 |
| P-11 | Device counts | departs | B-06; Topic 5 |
| P-12 | Prior junction work | departs | C-10 |
| P-13 | Prospective capability measured | departs | F-02 |
| P-14 | Data and code availability | departs | Topic 5 |

## Effect on verdicts

No verdict changed.
