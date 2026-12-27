# Methods deep-dive

## Topic 1: Bias-map measurement and single-junction cuts
**What the paper does.** Two DC bias currents, lock-in dV/dI; single junctions probed along cuts perpendicular to the zero-current line (Fig. S3).
**What standard practice requires.** Demonstrate the cut isolates one junction and define the current axis.
**Assessment.** Sound for A: two cuts agree after rescaling. Gap: the zero-line slope formula is inconsistent with the labels (A-08); Ic extraction criterion not defined.
**Claims affected.** A-07, A-08, B-04, E-04.
**What would close it.** State RB, RC, the Ic criterion, lock-in settings and sweep direction.

## Topic 2: Magnetic field calibration
**What the paper does.** Alignment by angle sweeps (Fig. S2); field swept from zero for Fig. 2(a); a possible 800 µT remanent field for one device-2 sweep (Suppl. VI).
**What standard practice requires.** A zero-field reference and a flux period measured over more than one cycle.
**Assessment.** Alignment is sound. Gap: B⊥ zero is not checked for Fig. 4, where the effect spans 0.3–1.9 mT.
**Claims affected.** D-03, D-04, D-06, F-03.
**What would close it.** A fine, two-direction B⊥ sweep of the contour.

## Topic 3: Modelling and parameters
**What the paper does.** Two-surface semiclassical integral (Eq. 1) and a pairwise RCSJ network with loop phase (Suppl. VII); parameters in Suppl. IV and Table S1. [36] (C-006) similarly tabulates effective areas.
**What standard practice requires.** Parameter provenance, sensitivity, and comparison with at least one alternative.
**Assessment.** Parameters are listed, which is good practice. Gap: provenance of Ic, R, Aeff and C0 not given; the device-2 Ic,A listed in Table S1 (650 nA) is about half the measured 1.2 µA (possibly a label permutation); no alternative (bulk channel, non-pairwise term, extended junctions) is fitted.
**Claims affected.** B-08, B-09, D-07.
**What would close it.** Simulations with measured inputs, independently fixed areas, and a bulk-channel fit.

## Topic 4: Gate measurements
**What the paper does.** Back gate ±40 V; normal resistance and junction cuts.
**What standard practice requires.** Repeat sweeps, a control junction or device, and a defined Ic.
**Assessment.** The A rise is clear; B and C never reach zero resistance; one device.
**Claims affected.** E-03 to E-09.
**What would close it.** Repeat on device 2; vary the bias point to test heating.

## Topic 5: Replication and availability
**What the paper does.** Two devices; data and code deposited on Zenodo.
**What standard practice requires.** Devices counted, repeats stated, deposit reachable.
**Assessment.** Two devices is a real strength for the B⊥ result, but the second one is the only one showing non-convexity. The deposit was not reachable in this run.
**Claims affected.** D-01, D-08, F-01, F-04.
**What would close it.** State the number of fabricated and measured devices.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code identified | not enough detail to tell | F-04; Topic 5 |
| P-2 | Uncertainties on quantities | departs | B-03, B-04 |
| P-3 | Field calibration | departs | D-03; Topic 2 |
| P-4 | Control measurement | departs | E-09 |
| P-5 | Alternatives tested | departs | B-09, E-09 |
| P-6 | Processing and Ic definition | departs | A-08, B-07; Topic 1 |
| P-7 | Tier-3 evidence | departs | E-09 |
| P-8 | Conclusions match results | departs | B-09, D-07, E-09 |
| P-9 | Consistency of values | departs | D-07, B-04 |
| P-10 | Numbers recomputable | departs | A-08, B-03, B-04 |
| P-11 | Separate panels, separate data | complies | Fig. 6(d,f) differ in fine detail |
| P-12 | Devices and repeats stated | not enough detail to tell | Topic 5 |
| P-13 | Parameter provenance | departs | Topic 3 |
| P-14 | Flux period matches loop area | departs | D-03 |
| P-15 | Non-oscillating part assigned | departs | B-09 |
| P-16 | Gate check on second device | departs | E-09 |

On P-11: the Fig. 6(d) and 6(f) images share column-to-column structure (correlation about 0.6) but not pixel noise, and are not copies.

## Effect on verdicts

No verdict changed.
