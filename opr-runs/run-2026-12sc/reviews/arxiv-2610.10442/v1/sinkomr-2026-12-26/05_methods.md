# Methods deep-dive

## Topic 1: Scanning SQUID imaging and position assignment

**What the paper does.** Simultaneous magnetometry and susceptometry; overlay on layouts (Sec. II, III; Figs. 2, 4-6).

**What standard practice requires.** Account of the sensor point spread function [C-006] and a stated registration accuracy.

**Assessment.** Sound for resolving vortices in separate moats. Gap: no registration uncertainty, no position axis on the line cuts, decomposition by subtraction.

**Claims affected.** A-04, D-02, D-04.

**What would close it.** Point-spread fits with fiducial registration.

## Topic 2: Critical-current readout

**What the paper does.** Ic from the slope change of the IV curve, mean of both polarities, bootstrap uncertainty (Sec. II).

**What standard practice requires.** A stated criterion and an uncertainty that includes cooldown-to-cooldown scatter.

**Assessment.** Sound and reproducible to a few µA (Fig. 2a). The quoted 1-2 µA is below the within-cluster spread, so it describes a single curve; the bootstrap model is not described.

**Claims affected.** B-03, C-02, D-03.

**What would close it.** The criterion threshold, the bootstrap model and cluster standard deviations.

## Topic 3: Coupling simulation

**What the paper does.** InductEx couplings for Device 1, superposed and placed on a modulation curve (Sec. III, Fig. 3).

**What standard practice requires.** Stated geometry, penetration depth, and sensitivity of the couplings [C-002].

**Assessment.** Sound result (six states within 7.4 µA, reproduced in this review). Gap: inputs unstated; no Device 2 simulation, which would strengthen the split-moat interpretation.

**Claims affected.** C-01, C-02, C-03, D-05, D-06.

**What would close it.** An input table and a Device 2 run.

## Topic 4: Sampling of trapping sites

**What the paper does.** Five repeats per field-coil current are stated for the Ic study; Figs. 5 and 6 show one image per device and condition.

**What standard practice requires.** Site statistics over many cooldowns, since trapping is stochastic (the paper says so in Sec. II).

**Assessment.** Gap: the count behind each preferred site is not given.

**Claims affected.** B-05, B-09, E-04, E-07; a note for E-01, E-02, E-05, where separate devices act as repeats.

**What would close it.** Site histograms per device and field source.

## Topic 5: Controls for the proposed causes

**What the paper does.** Zero-field reference; local versus global field; several moat geometries.

**What standard practice requires.** A structure without the proposed cause, and field reversal.

**Assessment.** The local/global comparison is a useful control that changes the outcome. Gap: all devices share the via-array layout; no moat without a crossing line under matched conditions.

**Claims affected.** E-04, E-07; a note for D-05.

**What would close it.** Layout variants without via arrays and without the crossing line.

## Topic 6: Availability

**What the paper does.** No data or code statement; moat dimensions and ground-plane layer are not given.

**What standard practice requires.** Enough layout detail to repeat the simulation.

**Assessment.** Gap.

**Claims affected.** C-01, C-03.

**What would close it.** Layout files or dimensions, and the Ic and image data.

## Terminology note

The off-moat vortex is called a Pearl vortex. Pearl's thin-film regime applies when the film is much thinner than the penetration depth; SFQ5ee Nb layers are typically 200 nm with a 90 nm depth [C-009], so "Abrikosov vortex" would be the usual term. This depends on which layer is the ground plane, which the paper does not state.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Availability and missing details | departs | Topic 6 |
| P-2 | Uncertainties cover scatter | departs | Topic 2 |
| P-3 | Controls for causes | departs | Topic 5 |
| P-4 | Line-cut processing | departs | claim D-04 |
| P-5 | Wording matches evidence | departs | claims E-04, E-07 |
| P-6 | Internal consistency | departs | claim B-03 |
| P-7 | Cooldown and device counts | not enough detail to tell | Topic 4 |
| P-8 | Moat occupancy from images | departs | claims B-05, B-09 |
| P-9 | Point spread and registration | not enough detail to tell | Topic 1 |
| P-10 | Two-junction model reproduces Ic | complies | claims B-07, C-02; Device 2 with two opposite couplings, D-05 |
| P-11 | Solver inputs and sensitivity | departs | Topic 3 |

## Effect on verdicts

No verdict changed at Phase 5. Phase 7 changes are logged in 07_verification.md.
