# Methods deep-dive

## Topic 1: Lorenz-ratio measurement design

**What the paper does.** Two crystals (0.5×0.8×0.15 and 0.4×0.9×0.1 mm³), same cryostat (p. 7-8).

**What standard practice requires.** One sample and contact set for κ and σ, or a bounded geometry error [C-001].

**Assessment.** gap: a constant factor of unknown size multiplies every ratio; no reference sample or elastic-limit check.

**Claims affected.** C-03, C-05, C-08, C-09, D-03, F-01

**What would close it.** κ and σ on one crystal with shared contacts; a reference metal in the same setup.

## Topic 2: Thermometry, calibration and heat flow

**What the paper does.** Three RX102A sensors on Au wires, in-situ calibration in T and H, SR560 differential transverse readout, ΔT below 10% of bath, field-rotator alignment (p. 8).

**What standard practice requires.** Calibration curves, heater powers, ΔT values, heat-leak test.

**Assessment.** partly sound: in-situ field calibration and differential readout are good practice. Gap: none of it is shown, so low-T L below 1 cannot be told from a calibration or link-resistance error.

**Claims affected.** C-05, D-01, F-02

**What would close it.** Publish calibration, raw ΔT and a zero-power and reversed-field check.

## Topic 3: Temperature sampling and replication

**What the paper does.** Thermal points at 7.5, 8, 10 K around the transition; one crystal; cooldowns not stated.

**What standard practice requires.** Dense points and repetition for a sharp peak.

**Assessment.** gap: the peak in κ, κxy and both ratios rests on the 8 K setpoint, although within that setpoint the field dependence is smooth.

**Claims affected.** C-03, C-04, D-05, D-09

**What would close it.** Points every 0.25-0.5 K from 7 to 11 K, repeated on a second cooldown.

## Topic 4: Data processing

**What the paper does.** Two-carrier background subtraction and a three-term resistivity model; guide curves; (anti)symmetrization stated for voltages only.

**What standard practice requires.** Expressions, parameters and fit quality; stated sign convention.

**Assessment.** gap: background expression and parameters absent, Fig. 2b sign inconsistent with Fig. 2a, no power-law fits, thermal symmetrization not described.

**Claims affected.** B-02 to B-08, C-10

**What would close it.** Supply the SI, fits with uncertainties, and unsymmetrized data.

## Topic 5: Transverse ratio inputs

**What the paper does.** Lxy/L0 plotted; ρxy, σxy not shown.

**What standard practice requires.** Show both tensor components used.

**Assessment.** gap: the transverse ratio cannot be recomputed.

**Claims affected.** D-03 to D-06

**What would close it.** ρxy(H,T) and the tensor inversion.

## Topic 6: Samples and characterization

**What the paper does.** Flux growth and SCXRD with good R factors (p. 7).

**What standard practice requires.** Composition, occupancies, named flux, residual resistivity ratio.

**Assessment.** partly sound. The flux metal is not named and occupancies are not given. Whether flux inclusions affect transport below 4 K is an untested possibility.

**Claims affected.** A-01, C-05

**What would close it.** Name the flux; give EDS and occupancies.

## Topic 7: Availability

**What the paper does.** Data on request; SI referred to but absent.

**What standard practice requires.** Deposited data and supplied SI.

**Assessment.** gap.

**Claims affected.** all

**What would close it.** Deposit numerical data behind Figs. 2-4.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | uncertainty with geometry | departs | Topic 1 |
| P-2 | calibration shown | departs | Topic 2 |
| P-3 | WF control | departs | Topic 1; C-05 |
| P-4 | alternatives tested | departs | C-07, D-06, E-01 |
| P-5 | processing described | departs | Topic 4 |
| P-6 | raw data | departs | Topics 2, 7 |
| P-7 | tier-3 evidence strength | departs | C-05, E-01 |
| P-8 | conclusions match results | departs | C-09, E-04 |
| P-9 | internal consistency | departs | A-04, B-02, C-09, D-02 |
| P-10 | recomputation | departs | B-07, C-10 |
| P-11 | points and repeats | departs | Topic 3 |
| P-12 | fits reported | departs | Topic 4 |
| P-13 | data and SI | departs | Topic 7 |
| P-14 | same crystal for κ and σ | departs | F-01 |
| P-15 | elastic-limit L/L0 | departs | C-05 |
| P-16 | σxy shown | departs | Topic 5 |
| P-17 | antisymmetrization | not enough detail to tell | D-01 |

## Effect on verdicts

No verdict changed.
