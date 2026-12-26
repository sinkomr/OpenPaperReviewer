# Methods deep-dive

## Topic 1: Reflection-contrast lineshape fitting

**What the paper does.** Three Fano resonances with a shared asymmetry, two soft penalties and hard bounds (S3, Table S1).

**What standard practice requires.** Report uncertainties and show that conclusions survive other fit choices (P-14, P-23).

**Assessment.** Gap: no uncertainties, residuals or variation of constraints; the X_CT bounds are set because it overlaps X0. Sound: bounds and penalties are fully listed, and raw maps (Fig. S2) show the redshift directly.

**Claims affected.** C-04, C-05, C-06, D-01

**What would close it.** Fits with and without X_CT, varied bounds, errors on E0.

## Topic 2: Absolute values and agreement between data sets

**What the paper does.** Gate sweeps (Figs. 1, 3, 4) and field sweeps (Fig. 2).

**What standard practice requires.** The same quantity agrees between data sets or the difference is explained.

**Assessment.** Gap: Fig. 2 energies are about 7 meV lower and ΔE at D = 0 is 2.5/3.2 meV against 2.1-2.2 meV; time-reversed states differ by 0.65 meV; the Fig. 5b dip is about 10 meV high.

**Claims affected.** A-01, D-01, E-04

**What would close it.** State V_G, spot, cooldown; give an energy calibration and repeatability.

## Topic 3: Electrostatics

**What the paper does.** Parallel-plate formulas, nominal D, ε_hBN = 3.4 (Methods).

**What standard practice requires.** Thicknesses, leakage, sign convention (P-5).

**Assessment.** Sound formulas; gap in thicknesses; the Fig. 1a arrow disagrees with the sign convention.

**Claims affected.** A-02

**What would close it.** Give d_TG, d_BG and correct the arrow.

## Topic 4: Magnetic-state control

**What the paper does.** MCD against B with a three-step sequence; D sweeps at zero field.

**What standard practice requires.** Magnetic state verified under the conditions of each sweep.

**Assessment.** Sound: MCD and two helicities identify the states. Gap: field history for 1.6/1.8 T data and MCD against D are not shown.

**Claims affected.** B-02, C-08, D-02

**What would close it.** State sweep history.

## Topic 5: Controls

**What the paper does.** Negative D serves as an internal baseline; a second device.

**What standard practice requires.** A region without the magnet under the same gating (P-6).

**Assessment.** Gap: no WSe2-only reference under the D sweep; WS2 role unstated. Sound: hysteretic switching is an internal control for magnetic origin.

**Claims affected.** C-03, A-04

**What would close it.** Same sweep on WSe2 away from CrI3.

## Topic 6: Hole-filling analysis

**What the paper does.** Fitted MCD amplitude, Gaussian smoothing, V_G derivative, drawn threshold lines, two-parameter rescaling (S7).

**What standard practice requires.** Stated extraction criterion and an independent energy conversion (P-12, P-14).

**Assessment.** Gap: criterion, filter width and uncertainty missing; rescaling is free. The paper states the conversion is uncalibrated.

**Claims affected.** E-01, E-02, E-03

**What would close it.** Unsmoothed cuts, threshold criterion, capacitance-based conversion.

## Topic 7: Replication, uncertainty and availability

**What the paper does.** Two devices; no error bars; Zenodo DOI given.

**What standard practice requires.** Uncertainties and reachable data (P-1, P-3).

**Assessment.** Replication in a second device is sound practice; no uncertainty on any headline number; DOI not registered.

**Claims affected.** D-01, F-01, F-05

**What would close it.** Publish data and uncertainties.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data reachable | departs | F-05; Topic 7 |
| P-2 | protocol repeatable | not enough detail to tell | Topics 4, 6 |
| P-3 | uncertainties given | departs | Topic 7 |
| P-4 | uncertainties propagated | departs | D-01, E-03 |
| P-5 | D, V_G, energy calibration | not enough detail to tell | Topics 2, 3 |
| P-6 | null comparison | departs | Topic 5; C-03 |
| P-7 | expectation bias protection | not enough detail to tell | E-01 |
| P-8 | alternatives tested | departs | C-03, C-04 |
| P-9 | independent observables | complies | B-02; Topic 4 |
| P-10 | conclusions match results | departs | D-01, C-10 |
| P-11 | values beyond limits | complies | none found |
| P-12 | processing described | departs | Topics 1, 6 |
| P-13 | unprocessed data shown | complies | Figs. 1, S2 |
| P-14 | robust to processing | not enough detail to tell | Topics 1, 6 |
| P-15 | values consistent everywhere | departs | Topic 2; A-04 |
| P-16 | numbers recomputable | departs | D-01 |
| P-17 | figures match text | departs | A-02; D-01 |
| P-18 | separate panels separate data | complies | reused curves are the same quantity, as captioned |
| P-19 | devices and repeats stated | complies | F-01 |
| P-20 | effect size reference stated | departs | D-01 |
| P-21 | analysis choices disclosed | departs | Topic 6 |
| P-22 | scatter plausible | complies | Figs. 3, 4 |
| P-23 | third resonance robust | not enough detail to tell | C-04 |
| P-24 | time-reversed states agree | departs | A-01; Topic 2 |
| P-25 | Stark slope of CT state | not enough detail to tell | C-04 |

## Effect on verdicts

No verdict changed.
