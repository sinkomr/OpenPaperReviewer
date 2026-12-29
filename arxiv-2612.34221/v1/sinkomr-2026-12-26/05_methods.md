# Phase 5: Methods

## Topic 1: Quantum-capacitance extraction and the fit

**What the paper does.** Subtracts a pre-onset offset (Eq. 3), fits C_FG with a series model: C_GM = C_G + aV + bV^2 and a sigmoid C_QM with C_Q1 fixed at the bare single-valley value (Eq. 4-5), then inverts Eq. 1 with the fitted C_GM (p. 3-4).

**What standard practice requires.** A geometric term fixed or checked independently of the quantity extracted, parameters with uncertainties, and the sensitivity to each fixed input (series model, [C-009], record only; the requirement itself is the reviewer's judgement).

**Assessment.** Gap. (a) Because 1/C = 1/C_G + 1/C_Q and C_G is free, the data cannot set C_Q1. An algebraic identity (scrutiny, D-03) shows the data fix only (1 - 1/R)/C_Q1. Reviewer refit of the digitized Fig. 3b model curves confirms it:

| C_Q1 input (nF) | 5.1 | 8.1 | 10.2 | 12.2 | 15.0 |
|---|---|---|---|---|---|
| R at 100 V | 1.33 | 1.66 | 1.98 | 2.46 | 3.70 |
| R at 60 V | 1.30 | 1.58 | 1.86 | 2.24 | 3.13 |
| fitted C_G(0) at 100 V (pF) | 127.14 | 125.96 | 125.57 | 125.32 | 125.08 |
| rms at 100 V (pF) | 0.0037 | 0.0037 | 0.0037 | 0.0037 | 0.0037 |

(b) What is fixed is Δ(1/C) = (1/C_Q1)(1 - 1/R): 4.87e-5 (100 V) and 4.55e-5 pF^-1 (60 V), against 4.92e-5 for a bare one-to-two-valley change. This is the strongest quantitative result in the data. (c) Background form: a linear background reproduces the 100 V model curve to within 0.065 pF, under the symbol half-height, with R = 3.73 instead of 1.98; at 60 V the linear fit runs to the window edge (R about 20). The cubic result (1.96, 1.76) is no test, since the curves were generated with a quadratic. (d) Fit window: at 100 V, trimming 0.15-0.4 V from either end gives R = 1.97-1.99; at 60 V, R = 1.56-1.90, where the digitized curve is noisier (hollow symbols). (e) The fitted C_G(0) at 100 V, 125.57 pF, equals ε_ox A/(t_FOX + t_SOI ε_ox/ε_Si) = 125.6 pF. This is for an assumed C_Q1 and for electrons placed exactly at the BOX interface; the reviewer's Schrodinger-Poisson centroid is about 1.3 nm from that interface at 100 V, which would give about 128.1 pF, so the nominal match is not an independent calibration.

Caveat on the refit: it uses curves digitized from Fig. 3b where the symbols cover the data, so it tests the model's degeneracies and sensitivities, not the raw data. Fit residuals on these curves measure digitization error, not the quality of the paper's fit.

**Claims affected.** C-04, D-03, D-04, F-03.

**What would close it.** Report C_G, a, b, R, V_b, ω with uncertainties; show the SP background; give R or Δ(1/C) for alternative backgrounds and windows.

## Topic 2: Magnetocapacitance

**What the paper does.** Maps C_exp at 14 T and compares feature spacings with computed intervals (p. 2-3).

**What standard practice requires.** Intervals from known geometry, filling labels from an independent density measurement (reviewer judgement).

**Assessment.** Sound for the spacings: 0.314, 0.345 and 1.26 V all recompute and match the map. Gap: line cuts and the Hall data used for labels are not shown.

**Claims affected.** B-04, B-05, B-06.

**What would close it.** Line cuts at one positive and one negative V_BG with the Hall trace.

## Topic 3: Feature positions and the splitting conversion

**What the paper does.** Takes A and B from the second derivative and converts their separation with C_GB and the bare single-valley density of states (p. 4).

**What standard practice requires.** A stated peak-finding and smoothing procedure and an uncertainty budget (reviewer judgement).

**Assessment.** The conversion (12.3 meV per volt) recomputes. Gap: no derivative or smoothing procedure, no account of how the per-volt points of Fig. 4c were made, no uncertainty. Reviewer budget: onset versus midpoint definition about 2-3 meV at 100 V; 1 nm in t_FOX about 5%.

**Claims affected.** E-04, E-05.

**What would close it.** Extracted A and B voltages with uncertainties.

## Topic 4: Controls, alternatives and interactions

**What the paper does.** Uses V_BG = -60 V as the small-splitting reference and SP energies to exclude an orbital state (p. 3, 5).

**What standard practice requires.** A reference measurement under the same analysis, and consideration of interaction terms in the compressibility [C-007].

**Assessment.** The SP exclusion is sound and was reproduced. Gaps: no zero-field fit or C_Q for the -60 V trace, where no 10 nF to 20 nF step is expected at these densities; its plotted onset disagrees with Fig. 2 (C-01). Interactions: a reviewer Hartree-Fock-type estimate (speculative; screening, finite thickness and correlation neglected, which would reduce it) gives |dμ_x/dn| = (e^2/4πε) sqrt(2/(πn)) = 1.5 eV nm^2 at n = 1e16 m^-2 and ε = 7.8, against a kinetic 1/D = 1.3 eV nm^2. Corrections to the bare value used for C_Q1 and for the splitting conversion therefore need not be small.

**Claims affected.** C-01, D-04, E-04.

**What would close it.** The same analysis on the -60 V sweep; an estimate of interaction corrections for this geometry.

## Topic 5: Samples, statistics and availability

**What the paper does.** One device; no data or code statement; no uncertainties.

**What standard practice requires.** Stated replication and available data (checklist cards).

**Assessment.** Gap, mostly optional for the physics but needed to judge generality.

**Claims affected.** F-06 (scope only).

**What would close it.** A second device; deposited C-V sweeps.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data available | departs | Topic 5 |
| P-2 | analysis repeatable | departs | Topics 1, 3 |
| P-3 | uncertainties stated | departs | D-04, E-04 |
| P-4 | assumption uncertainty carried | departs | Topic 1 |
| P-5 | instrument and geometry calibration | not enough detail to tell | Topic 1 |
| P-6 | control without effect | not enough detail to tell | Topic 4; C-01 |
| P-7 | alternatives tested | complies for orbital state only | E-02, E-03 |
| P-8 | processing steps described | departs | Topic 3 |
| P-9 | unprocessed data shown | complies, except that fit symbols hide the data in Fig. 3b | Fig. 2, 3a, 3b |
| P-10 | robust to choices | departs | Topic 1 |
| P-11 | evidence proportionate | departs for D-04, F-03 | D-04, F-03 |
| P-12 | independent lines | complies (14 T, transport literature) | E-06 |
| P-13 | conclusions match results | departs | F-03 |
| P-14 | values beyond limits | complies | E-04 |
| P-15 | same values everywhere | departs | C-01 |
| P-16 | numbers recompute | complies | B-03, B-04, D-01, E-04 |
| P-17 | figures show text | complies except Fig. 3a at -60 V | C-01 |
| P-18 | separate data separate | complies | figures |
| P-19 | replication stated | departs | Topic 5 |
| P-20 | selection disclosed | departs | E-05 |
| P-21 | scatter consistent | not enough detail to tell | E-05 |
| P-22 | independent geometric capacitance | departs | Topic 1 |
| P-23 | sensitivity to parasitics | departs | D-03 |
| P-24 | interaction corrections | departs | Topic 4 |
| P-25 | frequency independence shown | departs | A-07 |
| P-26 | independent filling assignment | not enough detail to tell | B-06 |

## Effect on verdicts

No verdict changed in Phase 5. Phase 7 later changed F-06 (see the verification log).
