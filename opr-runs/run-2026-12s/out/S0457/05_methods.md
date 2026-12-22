# Phase 5: Methods deep-dive

## Topic 1: Emitter fabrication and geometry

**What the paper does.** Ga⁺ FIB milling re-optimised per material, He⁺ or Ne⁺ finishing, dimensions in Table I (p. 5).

**What standard practice requires.** Matched geometry reported per emitter, and characterisation of the damaged layer when the surface decides the result (unverified: C-008 confirmed as a record only).

**Assessment.** Sound in part: milling the same design in both materials is a real strength over comparing unlike cathodes, and three finishes give a check on machining. Gap: systematic SiC/Si differences in radius and cone angle; no characterisation of implanted Ga or of He/Ne effects.

**Claims affected.** C-01, C-02, C-04, C-05.

**What would close it.** Per-emitter geometry; TEM/EDS of finished apices.

## Topic 2: Test set-up

**What the paper does.** In-SEM I–V with a movable W ball anode, 5e-7 to 5e-6 Torr, fixed stepping protocol (p. 6).

**What standard practice requires.** A recorded emitter–anode gap, known anode condition, and a stated vacuum history; comparisons of voltages need them.

**Assessment.** Sound: in-situ imaging and a common voltage protocol. Gap: no gap distance; anode size stated as about 10 µm but about 20 µm on the scale bars; reuse of anodes after destructive events is not addressed, and the anode in Fig. 5c matches that of 5b and 5d, not 5a; the pressure range spans a factor of ten with no allocation by material.

**Claims affected.** C-06, D-03, D-04, D-05, E-02, E-04.

**What would close it.** Gap, anode identity, pressure and test order for all 18 emitters.

## Topic 3: Current data and ratio

**What the paper does.** Averages three emitters per group and plots FN curves "recorded immediately before failure" (Fig. 4).

**What standard practice requires.** Individual curves or maxima, a definition of the averaging and of the compared quantity, and uncertainty. FN data should pass an orthodoxy check before absolute values are compared with theory [C-007].

**Assessment.** Gap. No per-emitter data, no error bars, no definition of averaging across different failure voltages. The quoted 4–10 does not follow from Fig. 4 (D-02, D-03). No orthodoxy or series-resistance analysis.

**Claims affected.** D-01, D-02, D-03, D-05, D-09.

**What would close it.** Table of 18 maxima with voltages; raw I–V files.

## Topic 4: Simulation and its comparison with experiment

**What the paper does.** Coupled 3D model for both materials; two temperature criteria give 3.8 and 9.4 (pp. 3–4).

**What standard practice requires.** Validation for the quantity used, parameter sensitivity, and comparison of the same observable [C-001] [C-002].

**Assessment.** Sound: identical mesh and boundary conditions, convergence stated, and an open statement that temperatures are not validated. Gap: absolute currents, voltage ordering and failure current disagree with experiment; no breakdown physics; the lower criterion uses a literature value for a different emitter type.

**Claims affected.** B-04, B-06, B-08, B-10, E-03, F-01.

**What would close it.** Overlay at the measured gap with doping and contact-resistance sweeps.

## Topic 5: Failure analysis

**What the paper does.** Post-mortem SEM; 1 ms current logging.

**What standard practice requires.** Imaging of every site, composition analysis, and time-resolved current or voltage for mechanism claims.

**Assessment.** The morphological contrast shown is large, and the paper says the mechanism is unproven. Gap: one pair of examples, no composition, no counts.

**Claims affected.** E-01, E-02, E-03, E-04.

**What would close it.** All failure images, EDS, fast current probe, and estimate of stored charge.

## Topic 6: Data and code

**What the paper does.** Data on request; no code statement (p. 10).

**What standard practice requires.** A repository for the data behind headline results (card C-AVAILABILITY).

**Assessment.** Gap: the per-emitter data that would settle D-01 and D-02 are not available in the paper.

**Claims affected.** D-01, D-02.

**What would close it.** Deposit I–V logs and simulation inputs.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 6 |
| P-2 | Uncertainties and calibration | departs | Topic 3; D-02 |
| P-3 | Alternatives tested by measurement | departs | D-05, E-03, E-04 |
| P-4 | Averaging and selection defined | departs | Topic 3 |
| P-5 | Number of emitters shown | departs | D-01, E-02 |
| P-6 | Consistency across text and figures | departs | B-07, C-06, D-02 |
| P-7 | Conclusions match evidence | departs | E-03, F-01 |
| P-8 | FN orthodoxy before comparison | departs | Topic 3 |
| P-9 | Gap, anode, vacuum, order controlled | not enough detail to tell | Topic 2 |
| P-10 | Apex ion damage characterised | departs | Topic 1; C-05 |
| P-11 | Simulation quantitatively validated | departs | Topic 4 |

## Effect on verdicts

No verdict changed.
