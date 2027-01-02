# Phase 5: Methods deep-dive

## Topic 1: Synthesis and structural characterisation

**What the paper does.** SHS, remelting at 1273 K, cleavage from one crystal; powder and face XRD, Raman, EDS (pp. 2-4).

**What standard practice requires.** Refinement, composition cross-check, orientation test.

**Assessment.** Sound in its main lines: the route is described in usable detail and the (00l) pattern of the cleaved face is clear. Gaps: no refinement, one weak unindexed shoulder, composite-only EDS map.

**Claims affected.** A-03, A-05, A-07, A-08

**What would close it.** Rietveld fit; element maps; WDS or ICP.

## Topic 2: Photoresponse measurement and mechanism

**What the paper does.** Chopped white LED, two glued contacts, zero bias, six intensities in two cycles each (p. 3, Fig. 2).

**What standard practice requires.** A zero-bias signal needs a stated source of the emf; photovoltaic and photothermoelectric origins can be probed by spot position and wavelength [C-001]; contact shading and time-constant tests are further checks suggested by this review.

**Assessment.** Gap. The raw trace is shown, a strength. No I-V curve, contact geometry, illumination footprint, heating control or position dependence. The 12-16 µA dark current at zero bias is not discussed; it implies an offset or thermal emf of some microvolts if the device resistance is near the flake value (calculation).

**Claims affected.** D-02, D-03, B-06, C-05, E-07

**What would close it.** I-V in dark and light through zero; contact shading; heater control.

## Topic 3: Noise and detectivity

**What the paper does.** D = R√(S/2eI_dark) per intensity (p. 5).

**What standard practice requires.** Noise current density at a stated bandwidth; shot-noise estimate only where shown to dominate [C-001].

**Assessment.** Gap. Johnson noise is omitted. Sweep below (calculation; T = 300 K, I_dark = 13 µA, R = 8.66 mA/W, S = 0.08 cm²; white noise only, so 1/f and readout noise would lower D* further):

| Device resistance | Johnson noise (A/√Hz) | D* (Jones) |
|---|---|---|
| 0.48 Ω (flake alone) | 1.9×10⁻¹⁰ | 1.3×10⁷ |
| 5 Ω | 5.8×10⁻¹¹ | 4.3×10⁷ |
| 50 Ω | 1.8×10⁻¹¹ | 1.3×10⁸ |
| 500 Ω | 5.8×10⁻¹² | 4.0×10⁸ |
| 5 kΩ | 1.8×10⁻¹² | 9.0×10⁸ |
| 50 kΩ | 5.8×10⁻¹³ | 1.16×10⁹ |

Scaling: D* = R√S / √(4kT/R_dev + 2eI_dark). It is most sensitive to R_dev below about 4 kΩ, where D* ∝ √R_dev.

**Claims affected.** E-04, D-04, E-07

**What would close it.** Measure noise spectrum; report R_dev.

## Topic 4: Calibration, uncertainty and replication

**What the paper does.** One device, no uncertainties, area and power calibration not stated.

**What standard practice requires.** Stated area, calibrated power, combined uncertainty, more than one device.

**Assessment.** Gap. The two-cycle repeat is sound within-run evidence.

**Claims affected.** E-01, E-04, C-02, C-06

**What would close it.** Uncertainty budget; second flake.

## Topic 5: Topological and dimensional framing

**What the paper does.** TI character by analogy; 0.1 mm flake called 2D (p. 2).

**What standard practice requires.** Direct surface-state evidence; thickness compared with physical length scales.

**Assessment.** Gap. Bulk conduction dominates (Table S1).

**Claims affected.** B-01, B-03

**What would close it.** ARPES or thickness-dependent transport.

## Topic 6: Availability

**What the paper does.** No data or code statement; supplement included.

**What standard practice requires.** Raw traces and noise data available.

**Assessment.** Gap, modest: the analysis is simple enough to repeat from the figures.

**Claims affected.** none

**What would close it.** Deposit raw current-time data and I-V curves.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and method availability | departs | Topic 6; B-06 |
| P-2 | Uncertainties on values | departs | Topic 4; E-01 |
| P-3 | Power, area, offset calibration | not enough detail to tell | Topic 4; E-01 |
| P-4 | Null control | departs | Topic 2; D-02 |
| P-5 | Alternatives tested | departs | D-02, D-03 |
| P-6 | Net current and dark values | departs | C-02, D-04 |
| P-7 | Conclusions match results | departs | E-07 |
| P-8 | Independent lines of evidence | departs | B-01, D-02 |
| P-9 | Consistency of values | departs | C-01, C-02, E-01 |
| P-10 | Derived numbers recomputable | complies | E-01, E-04, B-04, A-08 |
| P-11 | Labels and cross-references | departs | A-05, A-07, C-04 |
| P-12 | Devices and cycles | departs | C-03, Topic 4 |
| P-13 | Scatter against noise | departs | E-04, E-02 |
| P-14 | Zero-bias origin shown | departs | D-02 |
| P-15 | Noise basis of D* | departs | E-04 |
| P-16 | Power law used within limits | departs | D-03, C-05 |
| P-17 | Raman selection rules | departs | A-05 |
| P-18 | Site-resolved HEA count | departs | A-01 |

## Effect on verdicts

No verdict changed.
