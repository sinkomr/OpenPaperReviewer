# Phase 5: Methods deep-dive

## Topic 1: Wafer-scale resistance targeting and its statistics

**What the paper does.** Screens chiplets, tunes to a threshold below target, reprobes, and tracks one wafer for 14 weeks (Sec. II); compares 10 serial and 14 parallel wafers (Table II, Fig. 2b).

**What standard practice requires.** Stated units, the meaning of ±, and yields with their spread.

**Assessment.** Sound for the spread: 24 wafers are shown junction by junction. Gap: the yield is from one wafer, the meaning of ± is not defined, and offsets are not combined with the spread.

**Claims affected.** A-01, A-02, B-03.

**What would close it.** Per-wafer yield table; definition of ±; total error against target.

## Topic 2: Resistance-to-frequency prediction

**What the paper does.** E_J = α_AB/R and f ∝ (E_J/E_J,sim)^½ with simulated E_C (App. A).

**What standard practice requires.** A calibration tested on cryogenic data, with the constant and its uncertainty stated [C-003] [C-001].

**Assessment.** Gap. α_AB is not given, its value for the processor wafers is not measured, and the stated tuned prediction (+9 MHz) does not follow in sign from the stated resistances (+0.39%), nor do the per-qubit values.

**Claims affected.** D-02, D-06.

**What would close it.** Release per-qubit R, R_T, α_AB, simulated E_C and f_sim; co-fabricated witness junctions cooled with the device.

## Topic 3: Cryogenic validation and controls

**What the paper does.** One 36-qubit device; frequencies printed per qubit (Fig. S1); untuned couplers reported (App. D).

**What standard practice requires.** An untreated comparison and more than one device for a general statement.

**Assessment.** Printing all 36 values is sound and let every statistic be reproduced. The untuned couplers are a useful internal reference for drift and fabrication spread. Gap: one device, no untuned qubit device, frequency-measurement method not described.

**Claims affected.** D-01, E-03.

**What would close it.** A second processor with α_AB and E_C calibration; a statement of how f01max was measured.

## Topic 4: Yield, speed and breakdown voltage

**What the paper does.** Wafer-level short rate and log-fit tuning time against median BDV at four voltages; adaptive voltage on 23 wafers.

**What standard practice requires.** Fit parameters and goodness of fit; the breakdown test protocol (breakdown voltage depends on ramp rate and area); a control for the intervention.

**Assessment.** The short-rate trend is strong. Gap: BDV protocol, fit statistics and wafer counts per voltage absent; adaptive voltage is compared only with a projected higher fixed voltage.

**Claims affected.** C-01, C-02, C-04, C-07.

**What would close it.** BDV ramp rate, device count and area; fit table; fixed 0.82 V comparison.

## Topic 5: Gate benchmarking and the detuning association

**What the paper does.** iRB per edge with per-edge pulse optimization; rank tests (Sec. V).

**What standard practice requires.** Uncertainties on iRB estimates and awareness of the method's bounds [C-007]; independent units in tests.

**Assessment.** Sound in reporting p-values and saying the correlation is weak. Gap: no per-edge uncertainty; best-of-many selection; pooled records in the percentile comparison.

**Claims affected.** E-01, E-02, D-08.

**What would close it.** Per-edge median and uncertainty; controlled detuning sweep.

## Topic 6: Data, code and description

**What the paper does.** No data or code statement. The ABAA recipe is deferred to refs. [27, 28].

**What standard practice requires.** Data for the main results, or a reason they cannot be shared.

**Assessment.** Gap for wafer-level data; Fig. S1 is a good exception.

**Claims affected.** C-05.

**What would close it.** Per-wafer and per-qubit tables.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 6 |
| P-2 | Analysis reproducible | departs | B-02, D-02; Topic 2 |
| P-3 | Uncertainties explained | departs | A-02; Topic 1 |
| P-4 | Calibration constants carried | departs | D-06; Topic 2 |
| P-5 | Measurements calibrated and described | not enough detail to tell | C-01, D-01; Topic 4 |
| P-6 | Effect-absent comparison | departs | D-09, E-03, C-07; Topic 3 |
| P-7 | Selection controlled | complies | A-02, E-01 (screening and best-per-edge stated) |
| P-8 | Alternatives tested | departs | D-06, E-02 |
| P-9 | Fits described and robust | departs | C-04, A-05 |
| P-10 | Conclusions match results | departs | A-09, E-03 |
| P-11 | Independent evidence | departs | E-03; Topic 3 |
| P-12 | Consistency of samples and values | departs | A-07, D-08 |
| P-13 | Recomputed numbers agree | departs | D-02 (others reproduce) |
| P-14 | Independent units stated | departs | A-02, D-08, E-02 |
| P-15 | Effect sizes and tests | departs | D-08, E-02 |
| P-16 | Prediction validated independently | departs | D-06; Topic 2 |
| P-17 | Aging characterized to cooldown | not enough detail to tell | A-07 |
| P-18 | iRB uncertainties | departs | E-01; Topic 5 |

## Effect on verdicts

No verdict changed.
