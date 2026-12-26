# Methods deep-dive

## Topic 1: Transmission spectroscopy and its processing

**What the paper does.** VNA S21 amplitude in arbitrary units after two field histories, at −20 dBm (p. 2); bare-film reference device shown.

**What standard practice requires.** Background or reference subtraction and the amplitude definition stated, since ratios of small signals depend on them.

**Assessment.** Sound: bare-film comparison, 11 mT null, linear-regime power. Gap: no statement of subtraction, averaging or repeats. The earlier preprint subtracted a 200 mT reference [C-001]; this paper does not say. The noise floor (about 0.06) is comparable to the blocked signal (0.15-0.26).

**Claims affected.** C-07, C-08, C-14

**What would close it.** State the processing and publish the raw traces.

## Topic 2: SNS-MOKE imaging

**What the paper does.** Phase-resolved polar MOKE maps of both states at three frequencies (Fig. 3).

**What standard practice requires.** Field calibrated against the spectroscopy set-up, and amplitudes quantified.

**Assessment.** Sound: matched frequencies for both states, identical incident wavelengths, large field of view before and behind the array. Gap: no quantified attenuation; wavelengths imply a film resonance of 2.57 GHz against 2.53 GHz at the stated 36 mT.

**Claims affected.** C-14, D-04

**What would close it.** Amplitude profiles and a bare-film resonance in the imaging set-up.

## Topic 3: Disk magnetic states

**What the paper does.** Array-averaged longitudinal MOKE loop and single-cell MuMax3 sweep (Fig. 1).

**What standard practice requires.** Disk-resolved imaging or a switching-field distribution where state purity matters.

**Assessment.** Sound: the loop shows clear history dependence at 36 mT. Gap: at 36 mT the downward branch has M/Ms about 0.8, and the S-state purity of the array is not measured; a single simulated disk cannot show a distribution.

**Claims affected.** A-01, A-06, C-05

**What would close it.** MFM or X-ray images of the disks at 36 mT after each history.

## Topic 4: Micromagnetic and finite-element modelling

**What the paper does.** MuMax3 statics, AMUmax transmission, COMSOL Bloch bands (p. 2-3).

**What standard practice requires.** Cells small against the exchange length [C-007]; parameters measured or their fit shown; excitation matched to experiment or the difference stated; evaluation depth stated.

**Assessment.** Sound: two independent solvers, experiment overlaid with simulation, rounded-top disks from AFM. Gaps: exchange length sqrt(2A/µ0Ms^2) is 4.4 nm for CoFeB (A = 16 pJ/m, Ms = 1.15 MA/m), so the 5 nm transmission cells exceed it (static cells of 2.5 nm do not); Aex for YIG fitted to unnamed data; 6 µm excitation region against 500 nm antennas; field depth unstated.

**Claims affected.** B-01, B-08, B-09, C-11

**What would close it.** Convergence check, the Aex fit, and the evaluation depth.

## Topic 5: Mechanism identification

**What the paper does.** Intensity-weighted dispersions with labelled bands (Fig. 4).

**What standard practice requires.** Mode profiles or decoupled calculations to name hybridizing modes.

**Assessment.** Gap: no profiles; the Bloch calculation has no S-state band at 2.53-2.67 GHz, where transmission is measured and the finite-array simulation reproduces it.

**Claims affected.** E-01, E-04, E-05

**What would close it.** Profiles at each anticrossing.

## Topic 6: Consistency, replication and availability

**What the paper does.** One device; no uncertainties; no data or code statement.

**What standard practice requires.** Repeated switching cycles, uncertainties on headline numbers, data availability.

**Assessment.** Gap: disk thickness is 34 nm and 33 nm; no uncertainty on any headline number; no repeat cycles; no availability statement.

**Claims affected.** A-08, C-07, C-08, F-05

**What would close it.** Repeats with uncertainties and a data deposit.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data availability | departs | Topic 6 |
| P-2 | code and analysis detail | departs | Topic 6 |
| P-3 | uncertainties on headline numbers | departs | claims C-07, C-08, C-10 |
| P-4 | calibration and constants | departs | Topics 2, 4; B-08, B-09, D-04 |
| P-5 | processing steps | departs | Topic 1 |
| P-6 | consistent samples and values | departs | claim A-08 |
| P-7 | null condition | complies | claims C-03, C-12 |
| P-8 | recomputable derived numbers | departs | claim C-08 |
| P-9 | independent evidence for states | not enough detail to tell | Topic 3 |
| P-10 | replication | departs | Topic 6 |
| P-11 | alternatives tested | complies | claims C-04, D-03 |
| P-12 | conclusions matched to results | departs | claims C-14, F-05 |
| P-13 | same field measure compared | departs | claim B-03 |
| P-14 | simulation matches experiment | departs | Topic 4; C-11 |
| P-15 | mode identification | departs | Topic 5; E-01, E-05 |
| P-16 | imaged amplitudes quantified | departs | claim C-14 |
| P-17 | all passbands accounted for | complies, by the finite-array simulation | claim E-01 |
| P-18 | prior work described | departs | claim F-03 |
| P-19 | cell size versus exchange length | departs | Topic 4 |

## Effect on verdicts

No verdict changed.
