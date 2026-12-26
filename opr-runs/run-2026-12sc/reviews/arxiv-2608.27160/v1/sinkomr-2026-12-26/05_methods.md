# Phase 5: Methods deep-dive

## Topic 1: BDD thermometer calibration and accuracy

**What the paper does.** Four-terminal resistance, fourth-order polynomial over 10–120 K (p. 2, Fig. 1f).

**What standard practice requires.** A named reference sensor, the sweep conditions, excitation current, residuals and a combined uncertainty (unverified judgement).

**Assessment.** Gap. R(T) is monotonic in the range used and its trend is clear, but no accuracy is given. From Fig. 1f the slope near 90–100 K is roughly 0.2 Ω/K (read by eye, ±50%), so 1 K is about 0.2% of the resistance, and small drifts matter.

**Claims affected.** B-04, C-05.

**What would close it.** Residual plot, current dependence, thermal cycling repeat, calibration against the Cernox with the laser and microwaves off.

## Topic 2: electrical immunity of the thermometer

**What the paper does.** Reads the film during microwave sweeps and names possible pickup (p. 3).

**What standard practice requires.** A time-stamped log of drive state and frequency, and a test that separates pickup from heat (unverified judgement).

**Assessment.** Gap. Excursions recur every 26.3 s (half of a 52.6 s cycle) in five runs and go both ways (D-03). The paper's caveat is sound; its frequency-dependent heating reading is not supported.

**Claims affected.** D-03, D-04, D-06.

**What would close it.** Microwave-off runs, off-resonant fixed frequencies across the sweep, and gating the thermometer readout.

## Topic 3: thermometer position and sample temperature

**What the paper does.** Places the film on a side face (Fig. 1b); crystals rest on the top face.

**What standard practice requires.** A bound on the gradient between sensor and sample (unverified judgement).

**Assessment.** Gap for any use as a sample temperature. The BDD to stage difference (2.8–4.1 K under 300 mW) shows that gradients of kelvins exist in this set-up, and the crystals absorb light. Fig. 4a on a crystal with Tc about 98–100 K limits the excess to a few kelvin.

**Claims affected.** B-05 (wording holds), C-05, C-08.

**What would close it.** Onset of screening against BDD temperature at several laser powers.

## Topic 4: wide-field ODMR imaging

**What the paper does.** CW ODMR with sequential off and on images, 2.0 mT along ⟨100⟩, cold head off, 3 K ramp (pp. 2–3).

**What standard practice requires.** Cooling and field history, fit model, B0 definition, temperature per map; [31] states its cooling history [C-002].

**Assessment.** Sound in outcome: the splitting matches the field, screening vanishes above all Tc (a null), and the ramp is shown. Gaps: cooling history, fitting and crystal labels.

**Claims affected.** C-03, C-04.

**What would close it.** State the protocol; label crystals on the maps.

## Topic 5: replication and data

**What the paper does.** One power sweep each (Fig. 2), one run per temperature (Figs. 3, 4), data on request.

**What standard practice requires.** Repeats for quantitative sensor performance; deposited data (unverified judgement).

**Assessment.** Gap, minor for a demonstration.

**Claims affected.** B-03, D-01.

**What would close it.** Repeated sweeps; deposit traces and image stacks.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability and analysis | departs | Topic 5 |
| P-2 | Uncertainties on temperatures | departs | C-05; Topic 1 |
| P-3 | Calibration described | departs | B-01, B-04; Topic 1 |
| P-4 | Null comparisons | complies for Tc and laser; departs for microwaves | C-03, C-08 |
| P-5 | Alternatives to thermal reading | departs | D-03, D-04 |
| P-6 | Processing steps described | not enough detail to tell | Topic 4 |
| P-7 | Conclusions match results | departs for the spike reading and the comparison | D-03, D-04, C-08 |
| P-8 | Internal and source consistency | departs (Bi-2223 doping) | A-04, C-07 |
| P-9 | Numbers of runs | departs | Topic 5 |
| P-10 | Scatter fits measurement | departs (periodic excursions) | D-02, D-03 |
| P-11 | Self-heating of thermometer | not enough detail to tell | Topic 1 |
| P-12 | Microwave pickup tested | departs | Topic 2 |
| P-13 | Gradient to sample bounded | departs | Topic 3 |
| P-14 | Cooling and field history | departs | Topic 4 |
| P-15 | Features assigned to crystals | departs | C-04 |

## Effect on verdicts

No verdict changed.
