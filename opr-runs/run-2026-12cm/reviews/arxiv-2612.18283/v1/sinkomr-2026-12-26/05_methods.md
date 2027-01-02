# Phase 5: Methods deep-dive

## Topic 1: Device fabrication and geometry

**What the paper does.** SU-8/PDMS chip, 80 µm high, rounded by a PDMS/heptane coating, one confocal cross-section (p. 2–3, Fig. 1).

**What standard practice requires.** Dimensions of the finished channels wherever quantities depend on them.

**Assessment.** Sound: a connected two-way network with a rounded profile is shown and imaged. Gap: no table of post-coating widths and heights; the Fig. 1d scale bar has no length; stems drawn several times wider than 80 µm cannot be circular. The punch size "OD = 0.2 mm" for 1.52 mm tubing looks like a typing error.

**Claims affected.** A-02, D-01, D-02, B-09.

**What would close it.** Cross-section dimensions for each branch order.

## Topic 2: The margination index and its null value

**What the paper does.** MI = fraction of trajectories within 12 µm of a wall (Eq. 1), used for all regions and branches.

**What standard practice requires.** A reference value for no migration, or lateral concentration profiles [C-008 measures distributions directly].

**Assessment.** Gap. Calculation: for centres uniform over the accessible projected width (W − d_p), with d_p = 10 µm and wall band b = 12 µm, MI0 = 2 (b − d_p/2)/(W − d_p) = 14 µm/(W − 10 µm), valid for W ≥ 24 µm (1 below that).

| W (µm) | 25 | 40 | 60 | 85 | 100 | 300 | 600 |
|---|---|---|---|---|---|---|---|
| MI0 | 0.93 | 0.47 | 0.28 | 0.19 | 0.16 | 0.05 | 0.02 |

MI0 is most sensitive to W and to the band width, and assumes uniform lateral positions with no depth weighting. For a circular section with all depths visible the near-wall projected fraction differs; the direction of the width dependence is the same. The index is also a flux-weighted count, so it is not a concentration.

**Claims affected.** C-01, C-05, D-01, D-02, E-01.

**What would close it.** Report MI/MI0 or lateral density profiles per branch.

## Topic 3: Detection, illumination and tracking

**What the paper does.** YOLO11m detector, Trackpy linking with zero memory, wall-crossing checks (p. 4–5); LED settings change with Ht (Table 1).

**What standard practice requires.** Test-set performance, performance by imaging condition, and a check of tracks per particle.

**Assessment.** Sound: annotated data split, training settings and software versions are reported in detail; physically impossible links are rejected. Gap: no test-split result; no per-Ht performance; fragmentation at recall 0.905 (A-05); the UV setting at Ht 20 % (70 %) is far from the others; frame skipping and pixel size not given; it is not said how particles outside the focal plane are treated although the depth of field is called "a few micrometres".

**Claims affected.** A-04, A-05, C-01, C-02.

**What would close it.** Recall and tracks per particle for each Ht, wall and core separately.

## Topic 4: Velocity data and flow consistency

**What the paper does.** Bin medians with bootstrap intervals (Fig. 4); Vw and Vc against Ht and ΔP (Figs. 5, 6).

**What standard practice requires.** Conservation of flow across the confluence, independent data for separate regions, and a tracer-only profile as a check.

**Assessment.** Sound: Fig. 4 shows all points with bootstrap intervals and says what the intervals cover. Gap: junction and upper-inlet Vc coincide at 14 of 20 conditions; inlet Vw coincides at 5 mbar at four Ht; Vc ratios of about 2 between outlet and inlet are not what the widths and Fig. 4 suggest; Vw is defined with 12 µm (p. 5) and 10 µm (p. 6); error bars of Figs. 5, 6 undefined; text references to Figs. 5 and 6 are swapped; flat near-wall profile unexplained; ΔP–velocity offset (hydrostatic head not stated).

![Upper-inlet and junction Vc panels](figures/fig6_upper_inlet_vs_junction.png)

**Claims affected.** B-02, B-07, B-09, B-10, B-13, B-14.

**What would close it.** Release of the per-track table and code that produces Figs. 4–7.

## Topic 5: Samples, replication and statistics

**What the paper does.** Donor blood washed in PBS, fixed particle concentration (1 % in the Fig. 8 caption only).

**What standard practice requires.** Numbers of donors, chips, repeats and tracks, and uncertainties on the headline index.

**Assessment.** Gap: none of these is given; MI has no uncertainty.

**Claims affected.** B-07, C-01, C-02, D-01, D-05.

**What would close it.** A table of n per condition and replicate-level intervals.

## Topic 6: Availability

**What the paper does.** Data on request (p. 11); no code.

**Assessment.** Gap; the questions in Topic 4 cannot be resolved from the paper.

**Claims affected.** all quantitative ones.

**What would close it.** A repository with tracks, annotations, weights and analysis code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | departs | Topic 6 |
| P-2 | Uncertainties and calibration | departs | Topic 5 |
| P-3 | Null or control | departs | Topic 2; E-01 |
| P-4 | Alternatives measured | departs | B-02, C-04, D-03 |
| P-5 | Processing described | not enough detail to tell | Topic 3 |
| P-6 | Proportionate evidence | departs | C-04, D-02 |
| P-7 | Conclusions match results | departs | A-03, E-02 |
| P-8 | Established limits | departs | B-09, B-12 |
| P-9 | Internal consistency | departs | Topic 4 |
| P-10 | Separate data differ | departs | B-10 |
| P-11 | Sample size stated | departs | Topic 5 |
| P-12 | Index against uniform value | departs | Topic 2 |
| P-13 | Flux or concentration; single count | departs | A-05, A-06 |
| P-14 | Detection per condition | departs | Topic 3 |
| P-15 | Flow conservation | departs | B-09 |
| P-16 | Near-wall profile physical | departs | B-02 |

## Effect on verdicts

No verdict changed.

The width correction has no unique form for a partly marginated population; D-02 gives both MI/MI0 and the excess over MI0.
