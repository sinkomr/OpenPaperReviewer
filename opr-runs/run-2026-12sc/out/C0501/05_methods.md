# Phase 5: Methods deep-dive

## Topic 1: Fabrication and samples

**What the paper does.** Single-step lift-off NbTiN with recipe (SI p. 1); more than five devices characterised, two used for logic; data shown for two wires.

**What standard practice requires.** Geometry of the measured wires and statistics over devices [C-002].

**Assessment.** Gap. Recipe is given; wire length, width and gap per device, and data for the other devices, are not.

**Claims affected.** A-03, D-13.

**What would close it.** A device table.

## Topic 2: Transport and gating

**What the paper does.** V-I at each gate voltage with 200 kOhm bias resistor; Isw at a 0.05 V threshold; leakage through 10 MOhm with offset subtraction; raw sweeps deposited.

**What standard practice requires.** Leakage monitored with gating, raw data available [C-002].

**Assessment.** Sound: leakage is measured on every gate and the sweeps reproduce Table 2 [C-005]. Gaps: the 37.5 uA floor equals Ir (B-04); single sweep per gate voltage, no switching statistics (B-03).

**Claims affected.** B-01, B-03, B-04.

**What would close it.** Repeated switching histograms.

## Topic 3: Logic measurement protocol

**What the paper does.** Quasi-static inputs from a DAC with HV amplifiers, outputs on multimeters, 0.1 s samples (deposited files); inputs shifted to zero.

**What standard practice requires.** Bias/reset waveform, clocking and repetitions for latching logic [C-001].

**Assessment.** Gap. The reset is described as a requirement but its application and timing in the data are not; only the NOT file has a column that shows the bias being zeroed (identified from its value, 5.17 V, matching the file name's 5.2 V bias) [C-005]. No error counts.

**Claims affected.** D-02 to D-05, E-02.

**What would close it.** Plot bias with every trace; count errors over many cycles.

## Topic 4: Consistency of operating values

**What the paper does.** Tables 5-9 list bias, gate points and output for each gate.

**What standard practice requires.** Operating values that reproduce the measured output from the measured V-I.

**Assessment.** Gap. NOT is consistent. AND (175 uA, 0.47 V), main OR (210 uA, 0.86 V), series OR (232.5 uA, 0.47 V vs 0.71 V in SFig. 4) and COPY (200 uA, 1.72 V) are not. The deposited file names carry the same bias settings (3.5, 4.2, 4.65 V, i.e. 50 uA per volt), so the conflict is between the recorded setting and the wire response, not only a typing slip for AND and OR [C-005].

**Claims affected.** D-08 to D-11.

**What would close it.** Calibrated bias current per run.

## Topic 5: Calculations (SFig. 6)

**What the paper does.** Resistor-network outputs with stated R values and critical current.

**What standard practice requires.** Parameters of the measured device, stated bias and model.

**Assessment.** Gap: parameters unlike the device; bias unstated (43 uA reproduces the values).

**Claims affected.** E-03, E-04.

**What would close it.** Recalculation from Table 2 with retrapping and gate margins.

## Topic 6: Data availability

**What the paper does.** Zenodo record with gating sweeps and logic traces, short README; no code.

**What standard practice requires.** Data with identifiers.

**Assessment.** Sound for measured data; SFig. 6 code absent; README does not explain extra columns.

**Claims affected.** E-04.

**What would close it.** Code and a column description.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | complies | Topic 6 |
| P-2 | Calculation reproducible | departs | E-04; Topic 5 |
| P-3 | Uncertainties, calibration | departs | A-02; Topic 4 |
| P-4 | Control without gating | complies | D-01 (plateau, Vg = 0) |
| P-5 | Reset/latching alternatives | departs | D-02 to D-05 |
| P-6 | Processing described | complies | SI p. 1; Topic 2 |
| P-7 | Conclusions match results | departs | E-01, E-03, E-08 |
| P-8 | Values beyond limits | departs | D-08 to D-10 |
| P-9 | Values agree across paper | departs | B-01, D-11 |
| P-10 | Derived numbers recompute | departs | D-08 to D-10 |
| P-11 | Sample size, errors | departs | B-03, D-13 |
| P-12 | Level compatibility, gain | departs | E-01, E-05 |
| P-13 | Bias waveform, time scale | departs | Topic 3 |
| P-14 | Leakage and power | not enough detail to tell | E-09 |
| P-15 | Working points vs Isw | departs | D-06, D-08, D-09 |

## Effect on verdicts

No verdict changed.
