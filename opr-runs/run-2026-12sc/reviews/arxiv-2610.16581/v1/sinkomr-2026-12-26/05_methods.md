# Phase 5: Methods deep-dive

## Topic 1: Definition of a transition temperature from powder-composite R(T)

**What the paper does.** Draws a "metal-like limit" line across Fig. 11 and quotes an "effective transition temperature" of 127 K (§3.2) without defining it.

**What standard practice requires.** A stated criterion applied to the specimen's own R(T), with sweep direction. (Reviewer judgement; no source verified for this item.)

**Assessment.** Gap. A fixed-resistance crossing depends on filler fraction, contacts and geometry as much as on any phase. The 127 K marker lies on no curve.

**Claims affected.** C-02, D-02, D-03, H-01.

**What would close it.** d ln R/dT for each batch with XRPD fractions, both sweep directions.

## Topic 2: Specimen preparation and reproducibility

**What the paper does.** Screens about 25 V2O3 composites (§2.5); shows seven in Fig. 11, one per condition.

**What standard practice requires.** Replicates of the reference recipe, and controls for shorts and contacts.

**Assessment.** Partly sound: electrode contact was checked for Stycast sample 53 and earlier suspect samples were excluded with the reason stated. Gap: no replicates; a specimen with no transition is unexplained; two-terminal and four-terminal arrangements are both shown in Fig. 9 without saying which gave each curve.

**Claims affected.** C-01, C-06, C-07, C-10.

**What would close it.** Three or more specimens per recipe and a stated wiring per curve.

## Topic 3: Cryogenic R(T) and hysteresis

**What the paper does.** Assigns sweep direction point by point from dT/dt (Fig. 12). Raises and rejects a thermometer-offset explanation.

**What standard practice requires.** Rate dependence or dwell points to separate lag from hysteresis; the instrument ceiling stated. (Reviewer judgement.)

**Assessment.** Sound: both directions are plotted, and the offset problem of the bench set-up is stated. Gap: no rate test; the common plateau near 2–3×10^7 Ω looks like a readout ceiling and is not mentioned; #41 differs from #40 by more than 10 times for the same material.

**Claims affected.** D-06, D-07, C-05.

**What would close it.** Loops at two rates; a known resistor near 10^7 Ω.

## Topic 4: Phase identification

**What the paper does.** Rietveld refinement in GSAS-II; Fig. 6 shows four representative patterns.

**What standard practice requires.** Fractions with fit indices and uncertainty, for the batches whose electrical data are shown. (Reviewer judgement.)

**Assessment.** Sound: synchrotron data and multi-phase outcomes shown openly. Gap: no fractions or indices in the figure; no pattern for the first batch, #29, #37, the V8O15-rich batches or the annealed V3O7.

**Claims affected.** B-04, B-06, D-01, D-05.

**What would close it.** A table of batch, phases, fractions, fit indices, and which specimen used which batch.

## Topic 5: Heat capacity across a first-order transition

**What the paper does.** PPMS relaxation calorimetry, points about 5 K apart.

**What standard practice requires.** Latent heat treated separately at an abrupt transition [C-002].

**Assessment.** Sound: coupling values are reported and the high-temperature cp is consistent with Dulong–Petit (0.75 J/g K × 149.9 g/mol = 112 J/mol K against 125). Gap: the latent heat, about 11 J/g [C-002], does not appear.

**Claims affected.** F-01, F-02, F-04, H-02.

**What would close it.** DSC, or analysis of the raw relaxation traces through the transition.

## Topic 6: Coil simulation

**What the paper does.** 3-turn COMSOL run with smoothed resistivity steps, 1 ms fixed step; limits stated in §4.2.

**What standard practice requires.** Energy balance, mesh and step check, and a no-bypass reference. (Reviewer judgement.)

**Assessment.** Sound: the inflated inductance, long pulse and non-convergence at higher energy are stated. Gap: no reference run, no SI current, boundary conditions unstated, temperature falls below its initial value before the trigger. The refined model is summarised without any data.

**Claims affected.** G-01, G-03, G-04, A-08.

**What would close it.** Energy ledger, layer current against time, and the same run with the layer kept insulating.

## Topic 7: Uncertainty and data availability

**What the paper does.** No uncertainty on any measured or derived value; no data or code statement.

**What standard practice requires.** Uncertainties on headline quantities and access to the data.

**Assessment.** Gap.

**Claims affected.** D-02, F-02, F-04.

**What would close it.** Uncertainties on T, R and fractions; a repository for R(T), cp(T) and the model files.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 7 |
| P-2 | Enough detail to repeat | departs | A-08, G-01, G-04 |
| P-3 | Same samples and values | departs | B-01, C-10, D-02 |
| P-4 | Derived numbers recompute | departs | C-09, F-03, G-03 |
| P-5 | Figures match text | departs | A-02, C-06, D-06, E-03 |
| P-6 | Separate data are separate | complies | no repeated traces seen in Figs. 11–14 |
| P-7 | Control where effect absent | departs | D-07, G-01 |
| P-8 | Alternatives tested by measurement | departs | D-02, D-07 |
| P-9 | Evidence matches claim size | departs | D-02, D-03, H-01 |
| P-10 | Values beyond limits | departs | F-03 (exponent below the Debye form) |
| P-11 | Processing steps described | departs | C-02, D-02; Topic 3 |
| P-12 | Sample numbers and selection | departs | C-01, C-07, D-04 |
| P-13 | Uncertainty and calibration | departs | Topic 7 |
| P-14 | Stated transition criterion | departs | Topic 1 |
| P-15 | Hysteresis versus lag | departs | Topic 3 |
| P-16 | Latent heat handled | departs | Topic 5 |
| P-17 | Rietveld fit quality | departs | Topic 4 |
| P-18 | Energy balance and reference run | departs | Topic 6 |

## Effect on verdicts

No verdict changed.
