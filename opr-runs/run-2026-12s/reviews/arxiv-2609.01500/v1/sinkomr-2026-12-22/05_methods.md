# 05 Methods deep-dive

## Topic 1: Resistance measurement range and noise floor

**What the paper does.** Reports R from about 100 Ohm to 1e11 Ohm (Figs. 5, S21, S14) with no range, accuracy or calibration statement.

**What standard practice requires.** State the instrument's range and accuracy and flag readings outside it. A search summary of the maker's page quotes a 1 nA minimum current [C-002] (not opened).

**Assessment.** Gap. Fig. S10(b) shows fit quality collapsing at about 4.7e7 Ohm.

**Claims affected.** C-01, E-05, E-06, F-05.

**What would close it.** Reference-resistor sweeps across the range and a per-point validity flag.

## Topic 2: Electroforming classification and yield

**What the paper does.** Codes branches by low-bias sinh R2, maps four codes to classes, and computes device success rates (S5.1).

**What standard practice requires.** An independent state criterion and all device outcomes, including failures [C-003] (unverified).

**Assessment.** Gap. The explicit decision tree and tabulated class counts are sound; the criterion is untested and excluded devices are not counted.

**Claims affected.** C-01, C-03, C-05, D-03.

**What would close it.** Validation on labelled devices; a four-outcome table.

## Topic 3: Fitting and derived features

**What the paper does.** a sinh(bV) within 0.5 V; Roff/Ron from fits at 0.2 V; switching rate and relaxation fits.

**What standard practice requires.** Identifiability and fit quality for stored parameters.

**Assessment.** Sound: Roff/Ron read at a common bias; the equations are stated. Gap: b in the linear regime, rate normalisation, fit quality of stored models.

**Claims affected.** D-02, E-02, E-08, F-04.

**What would close it.** Parameter uncertainties and fit-quality distributions.

## Topic 4: Sampling, confounding and selection

**What the paper does.** Pools areas and, apparently, wafers into recipe groups; filters differ by analysis.

**What standard practice requires.** State independent units and compare like with like.

**Assessment.** Gap. Segment and branch counts are large and stated; wafers per recipe are not. Recipe comparisons may include wafer effects.

**Claims affected.** C-03, C-04, C-05, E-03, E-07.

**What would close it.** Per-wafer and per-area breakdown.

## Topic 5: Curation and database design

**What the paper does.** Staged validation with stated counts; recipe files kept as BLOBs with structured records; normalized schema.

**What standard practice requires.** Exclusion rules repeatable from the text.

**Assessment.** Largely sound: the staged counts recompute and provenance design is a real strength. Gap: numeric validity limits; recipe conflict (A-04).

**Claims affected.** A-04, A-08, A-09.

**What would close it.** Publish limits and per-criterion counts.

## Topic 6: Availability

**What the paper does.** Restricted Zenodo deposit with a reserved DOI; code repository URL.

**What standard practice requires.** Open data with a resolving identifier.

**Assessment.** Gap: the data cannot be checked. The code was not opened in this run.

**Claims affected.** A-02, A-01, E-08.

**What would close it.** Publish the record.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | Topic 6; A-02 |
| P-2 | Code and analysis | not enough detail to tell | Topic 6 |
| P-3 | Consistent values | departs | A-04, A-07, C-06, E-07 |
| P-4 | Numbers recompute | departs | B-05; others recompute |
| P-5 | Figures and keys | departs | F-06, F-08 |
| P-6 | Null or control | departs | D-03, E-05 |
| P-7 | Alternatives tested | departs | C-03, C-04 |
| P-8 | Processing described | departs | A-09, E-02 |
| P-9 | Threshold robustness | not enough detail to tell | E-03, D-02 |
| P-10 | Independent units | departs | Topic 4 |
| P-11 | Exclusions counted | departs | A-09, C-05 |
| P-12 | Uncertainty, calibration | departs | Topic 1 |
| P-13 | Proportionate evidence | departs | F-05 |
| P-14 | Independent forming test | departs | C-01 |
| P-15 | Failed devices screened | departs | D-03, C-05 |
| P-16 | Read bias matched | complies | ref_14 |
| P-17 | Identifiable parameters | departs | D-02 |
| P-18 | Noise floor for magnitudes | departs | E-05 |
| P-19 | Benchmark repeats | not enough detail to tell | B-01, B-03 |

## Effect on verdicts

No verdict changed.
