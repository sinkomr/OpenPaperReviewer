# 05 Methods deep-dive

## Topic 1: Gap transmission measurement

**What the paper does.** One-port-to-receiver S21 through a WR6 joint with and without a pin flange, gaps in 10 µm steps, normalized to the no-flange, zero-gap joint (§3, Fig. 5).

**What standard practice requires.** Comparison against plain and choke flanges, with and without screws [C-013].

**Assessment.** Sound as a paired with/without comparison with small noise (about ±0.05 dB). Gap: no S11, no repeat mounts, no statement of how zero gap was set, no tilt or lateral offset, and no-flange traces above 0 dB (to +0.65 dB) show residual standing waves in the normalization.

**Claims affected.** B-03, D-02, D-03.

**What would close it.** Repeated mounts, S11 and S21, offset and tilt sweeps.

## Topic 2: Simulations

**What the paper does.** HFSS for one resonator (Fig. 3), ten resonators (Fig. 4), and, by statement only, the flange.

**What standard practice requires.** Conductor model, roughness model, frequency, convergence, and for filterbanks loaded Q, Qloss and efficiency [C-010].

**Assessment.** Gap: none is stated, the flange simulation is not shown, and Fig. 3b's roughness dependence cannot be reproduced with a loss factor capped at 2 (Hammerstad–Jensen form [C-016], recalled, unverified). The smooth-Au curve (Q ≲ 1050) is of the same scale as a measured Au value of 1116 at 260 GHz [C-010].

**Claims affected.** A-01, C-01, C-02, D-06, D-07.

**What would close it.** A table of simulation settings and an overlay of the flange simulation on Fig. 5a.

## Topic 3: Fabrication metrology

**What the paper does.** Single SEM sections with two to four labelled dimensions (Fig. 6); unlabelled sections (Fig. 7).

**What standard practice requires.** Coverage along the whole depth, including scallop undersides, and a loss measurement [C-010].

**Assessment.** Gap: no positions, repeats or spread; the minimum Au value is below the stated requirement; WR6 sidewall thickness is never given (the 600 nm is the e-beam deposit on the front side); e-beam evaporation is directional, so sidewall coverage in the narrow irises (0.2 mm wide, 825 µm deep) is doubtful (hypothesis). The stated 0.1 mbar Nb sputtering pressure is high for dense films and may contribute to the columnar growth (hypothesis, not checked against a source).

**Claims affected.** E-03, E-06, E-07, E-08, E-11.

**What would close it.** Sections at three depths for each metal and route; DC resistivity and Tc of Nb; through-guide loss.

## Topic 4: Assembly and RF readiness

**What the paper does.** Clamped, dowel-aligned wafer pair in a printed box, tested with commercial contactless flanges (§4.3).

**What standard practice requires.** Stated achieved alignment [C-010].

**Assessment.** The E-plane split is a sound choice, since the joint lies where wall current crossing it is small. No RF data; the 20 µm figure is unmeasured. The test uses commercial Proxi-Flanges, so it will not test the SWISS flange.

**Claims affected.** E-01, E-12.

**What would close it.** VNA data with a straight-through reference guide of the same process.

## Topic 5: Availability and uncertainty

**What the paper does.** No data or code statement; no uncertainties on measured values.

**What standard practice requires.** Stated uncertainty and accessible data (core cards C-UNCERTAINTY, C-AVAILABILITY).

**Assessment.** Gap, minor for a proceedings progress report.

**Claims affected.** D-05, E-03.

**What would close it.** Deposit the S-parameter files and HFSS projects.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 5 |
| P-2 | Uncertainties and calibration | departs | Topics 1, 3; D-04 |
| P-3 | Controls isolating effects | departs (flange pair present; no wall or choke control) | D-02, D-07 |
| P-4 | VNA normalization described | complies | Topic 1 |
| P-5 | Conclusions matched to results | departs | A-01, A-05, D-03, E-08 |
| P-6 | Numbers recompute and agree | departs in places | E-04, E-05, E-07, B-05 |
| P-7 | Number of devices and repeats | departs | Topics 1, 3 |
| P-8 | S11, choke, tilt, offset | departs | Topic 1 |
| P-9 | Loaded Q, Qloss, efficiency | not enough detail to tell | Topic 2 |
| P-10 | Coverage along depth, measured loss | departs | Topic 3 |
| P-11 | Simulation settings | departs | Topic 2 |

## Effect on verdicts

No verdict changed.
