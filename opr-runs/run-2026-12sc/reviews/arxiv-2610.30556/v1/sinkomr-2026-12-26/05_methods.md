# Phase 5: Methods deep-dive

## Topic 1: Critical current and diode efficiency

**What the paper does.** Pulsed I–V (0.2 ms), Ic at 5 µV, "slightly above the noise level" (p. 8); Fig. 6 error bars from extrapolating a log V – log I fit to 5 µV.

**What standard practice requires.** A stated criterion, controls and field handling, as in edge-diode work [C-003]. Tabulated Ic± and a check with a second criterion are the review's own judgement.

**Assessment.** Sound for the existence and angle dependence of the asymmetry, which is visible by eye over decades of voltage (Figs. 6b, 7b). Gap: the criterion sits at the foot of broad transitions, so η depends on it; no second criterion is shown and Ic± are not tabulated.

**Claims affected.** C-01, C-08, C-12, D-06.

**What would close it.** A table of Ic± against θ and T at two criteria.

## Topic 2: Controls for the origin of the asymmetry

**What the paper does.** Varies the preparation angle, adds an AlN spacer, reverses M under applied field (Fig. 8), removes the field source for zero-field runs.

**What standard practice requires.** Separation of geometric asymmetry, stray or trapped field and magnetization [C-003].

**Assessment.** Sound: the angle dependence and branch exchange are strong internal controls. Gaps: no zero-field curve for configuration II, no bare or non-magnetic-capped bridge, no residual-field measurement.

**Claims affected.** C-04, E-01, F-01.

**What would close it.** A zero-field I–V pair for both configurations and a bare-NbN bridge.

## Topic 3: Sample count and repeatability

**What the paper does.** Shows one data set per stack; the number of bridges is not stated (Sec. II).

**What standard practice requires.** Stated number of devices and repeated preparations (review judgement, card C-STATISTICS).

**Assessment.** Gap. Comparisons between the stacks (spacer or not) rest on what appears to be one device each, and Figs. 8 and 9 disagree at nearby fields.

**Claims affected.** C-03, E-06, E-09, F-01.

**What would close it.** Two or three bridges per stack and repeat remanence preparations.

## Topic 4: Flux-flow velocity analysis

**What the paper does.** vLO = |VLO|/(µ0 H L), called apparent (p. 11).

**What standard practice requires.** A defined V*, the induction felt by vortices, and a heating assessment [C-017].

**Assessment.** The caution in naming it apparent is warranted. Gaps: the criterion for picking VLO is not stated, and L is defined as the voltage-contact separation (p. 11) without a separate value beside the 40 µm bridge length; at millitesla fields, with stray fields of hundreds of mT in the model, the applied H is not the vortex density, so Fig. 8c values up to 19 km/s are not velocities in the usual sense. Recomputation with L = 40 µm reproduces Fig. 8a against Fig. 8c (3.6 mV at 6 mT gives 15 km/s). Figs. 8 and 9 disagree at nearby fields (E-09).

**Claims affected.** E-05, E-09, E-15.

**What would close it.** VLO tables, the value of L, the V* criterion, and a pulse-width study.

## Topic 5: Micromagnetic model

**What the paper does.** MuMax3 with stated parameters, 4 nm cells, one relaxed state; field evaluated by an in-house code (p. 3).

**What standard practice requires.** Cells small against the exchange length [C-018]; a convergence check; comparison with measured magnetization.

**Assessment.** Parameters are fully stated and the text is clear that screening and nucleation are omitted. Cells (4 × 4 × 3.125 nm) are about equal to the 4.05 nm exchange length, not small compared with it; no convergence test or remanent-fraction comparison is shown.

**Claims affected.** B-01, B-02. Qualitative verdicts stand.

**What would close it.** A run with 2 nm cells and the simulated Mr/Ms.

## Topic 6: Data and code availability

**What the paper does.** No statement; the stray-field code is in-house.

**What standard practice requires.** Data and code available or described (card C-AVAILABILITY).

**Assessment.** Gap. The numbers in Figs. 6–9 can only be read from plots.

**Claims affected.** None changes verdict.

**What would close it.** Deposit I–V data and analysis scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 6 |
| P-2 | Stated checks shown | departs | C-15, C-16 |
| P-3 | Scatter against noise | complies | Figs. 6–9 show raw points with visible noise |
| P-4 | Uncertainties carried | departs | Topics 1, 4; no bars in Figs. 8, 9 |
| P-5 | Calibration and constants | not enough detail to tell | D-06 |
| P-6 | Processing defined | departs | Topic 4 |
| P-7 | Devices and repeats | departs | Topic 3 |
| P-8 | Internal agreement | departs | C-07, C-12, E-07, E-09 |
| P-9 | Ic criterion and table | departs | Topic 1 |
| P-10 | Diode controls | departs | Topic 2; partial controls present |
| P-11 | Self-heating test | not enough detail to tell | C-16 |
| P-12 | Matched comparisons | departs | E-15, D-08 |
| P-13 | Vortex distribution tested | departs | D-01, D-03, D-10; paper states the limit |
| P-14 | Loop interpretation tested | departs | A-11 |
| P-15 | Mesh and magnetization checks | departs | Topic 5 |

## Effect on verdicts

No verdict changed.
