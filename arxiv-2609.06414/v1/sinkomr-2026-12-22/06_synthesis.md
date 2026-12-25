# Review of "β-(Al0.19Ga0.81)2O3/β-Ga2O3 Modulation-Doped Field-Effect Transistors with > 6 kV Breakdown"

| | |
|---|---|
| Paper | arXiv:2609.06414, v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports (AlGa)2O3/Ga2O3 modulation-doped FETs with breakdown up to 6.6 kV (LGD = 28 µm), about 2.35 MV/cm average field and a figure of merit of 222 MW/cm2. The breakdown result and its scaling with spacing are shown and stand, and no higher value for this device class was found. The on-state side is weaker: the two panels of the DC figure disagree by about 3 V in gate voltage, the quoted on-resistance is a slope above a non-ohmic knee, and the on-state data behind the 222 MW/cm2 are not shown. The statement that 222 MW/cm2 is the highest MODFET value is contradicted by the paper's own benchmark plot (about 400 MW/cm2 points) and by reference [35] (408 MW/cm2).

**In plain language.** The researchers made transistors that can hold off a very high voltage, and the measurements showing this look reasonable, though each case rests on one device. How well the transistors conduct when switched on is documented less well, and two graphs of the same quantity do not agree. One "best so far" statement, about an overall performance score, is not correct as written.

## 2. What the paper establishes

- Working MODFETs with multi-kV blocking (A-01), with breakdown rising with spacing to 6.6 kV (D-01) and average field 2.34–2.36 MV/cm at LGD of 13 µm and above (D-02).
- 6.6 kV is the highest MODFET value known to this review (E-05) and high among lateral β-Ga2O3 FETs (E-06).
- 54 mA/mm, 94 mV/dec and ION/IOFF above 10^8 for the short device (C-01, C-04, C-05), and about 11 mS/mm (C-06).
- Hall and C-V sheet charges agree (B-01, B-04), and contact resistance is dominated by the regrowth/channel interface (B-07).
- Seven gate–drain spacings give a consistent breakdown trend, a sound internal check.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: On-resistance and figure of merit rest on incomplete on-state evidence (C-02, E-03)

149 Ω·mm is the slope between about 2 and 4 V (the window is drawn in Fig. 3a); V/I on the same curve is about 250 Ω·mm at 1 V and higher below. The paper gives no definition and does not mention the knee. For the 28 µm device, which carries the 222 MW/cm2, no output curve or RON is shown; the implied 622 Ω·mm agrees with the stated fit to measured RON (620), so the gap is the missing curve and definition. Leaving out contact transfer length adds a further 4% optimism there (about 213 MW/cm2 with it). Resolution: show the 28 µm output curve and define RON.

#### I-2: The record claim for figure of merit is contradicted (E-04)

Two MODFET points in Fig. 5b correspond to about 395 and 409 MW/cm2, and [35] reports 408 MW/cm2 (abstract read). The sentence could stand if restricted, for example, to multi-kV MODFETs; the value 222 is not affected by this issue.

## 4. Minor and cosmetic points

- The DC figure is not self-consistent in gate voltage (C-07). Fig. 3b gives 29 mA/mm at VG = +2 V; the Fig. 3a curve labelled +2 V gives 2.8 mA/mm, and about 29 mA/mm appears on the curve labelled about +5 V (same nominal device, VDS = 10 V). The labels may be wrong, the threshold may have moved about 3 V between sweeps, or the panels may be from different devices; the paper does not say. The quoted DC values are read from the curves without a gate bias, so they stand, but the figure needs correcting or the shift reporting.
- x = 0.19 and layer thicknesses are not measured (A-02); "high-quality" Al2O3 is not characterised (A-03).
- Sec. III gives LG = 2 µm for the 1 µm device (A-05); VT = −0.7 V against −1.26 V in Fig. 3b (C-03).
- The cause given for low mobility is untested (B-03); no C-V depth profile (B-05).
- The expression for parasitic resistance gives 61 or 78 Ω·mm, not 71.57; fit axis is ambiguous (B-08).
- A "Ga2O3 cap" is not part of the described stack (D-05).
- Simulated fields in the dielectrics (about 17–22 MV/cm by colour) are higher than the quoted 12 MV/cm and not discussed (D-04).
- Area normalisation omits transfer length (E-01, E-02); benchmark is incomplete and mixes definitions (E-10).
- The >300 nm / >3 µm statement is too general (E-08); advantage of modulation doping is not isolated (E-11).
- "Flourinert" is a misspelling of Fluorinert.

## 5. Concerns raised at intake

None (standard review).

## 6. References

[34], [38], [7], [8] support their use (abstracts, or preprint full text for [38]). [35] supports the plotted points and contradicts the figure-of-merit record sentence. [15] supports in part: the preprint pairs 4.4 kV with 148 mΩ·cm2 while the plotted point is near 219 (published version not opened). [19] could not be judged from its abstract as to device class. Other references were checked for their records only; the record lookup of [23] failed (rate limit).

## 7. Methods

Growth recipe and transport cross-checks are reasonably documented, and breakdown scaling over seven spacings is a useful consistency test. Gaps: composition unmeasured, no uncertainties or device counts, no breakdown criterion or gate current, simulation inputs absent, no data statement.

## 8. What would settle the open questions

1. Output curve, RON definition and value for the 28 µm device (I-1).
2. Repeated output and transfer sweeps on one device in a stated order (C-07).
3. Rewording or scoping of the MODFET figure-of-merit record (I-2).
4. Gate current, breakdown criterion and several devices per spacing.
5. XRD or XPS composition; simulation inputs.

No finding is Critical.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-01: Maximum drain current | established |
| C-02: On-resistance | established in part |
| C-04: Subthreshold slope | established |
| C-05: On/off ratio | established |
| D-01: 6.6 kV breakdown | established |
| D-02: Average lateral field | established |
| E-03: 222 MW/cm2 figure of merit | established in part |
| E-05: Highest MODFET breakdown voltage | established |
| E-06: Among the highest lateral Ga2O3 values | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Devices demonstrated | 1 | Supported | none | High |
| A-02 | Aluminium fraction | 1 | Unsupported | Minor | High |
| A-03 | High-quality gate dielectric | 2 | Unsupported | Minor | Medium |
| A-04 | Regrown contact properties | 1 | Supported | none | Medium |
| A-05 | Dimensions of the Fig. 3 device | 1 | Contradicted | Minor | High |
| B-01 | Hall transport values | 1 | Supported | none | Medium |
| B-02 | Mobility below prior reports | 1 | Supported | none | High |
| B-03 | Cause of the low mobility | 2 | Unsupported | Minor | Medium |
| B-04 | C-V sheet charge | 1 | Supported | none | High |
| B-05 | No parasitic channel | 2 | Partially Supported | Minor | Medium |
| B-06 | TLM channel values | 1 | Supported | none | Medium |
| B-07 | Interface resistance dominates | 1 | Supported | none | Medium |
| B-08 | RON fit agrees with TLM | 2 | Partially Supported | Minor | High |
| C-01 | Maximum drain current | 2 | Supported | none | Medium |
| C-02 | On-resistance | 2 | Partially Supported | Major | High |
| C-03 | Threshold voltage | 1 | Contradicted | Minor | High |
| C-04 | Subthreshold slope | 1 | Supported | none | Medium |
| C-05 | On/off ratio | 1 | Supported | none | High |
| C-06 | Peak transconductance | 1 | Supported | none | Medium |
| C-07 | Gate bias of the output curves | 1 | Contradicted | Minor | High |
| D-01 | 6.6 kV breakdown | 2 | Supported | none | Medium |
| D-02 | Average lateral field | 2 | Supported | none | High |
| D-03 | Field crowding at the gate edge | 1 | Supported | none | High |
| D-04 | Simulated peak field | 2 | Partially Supported | Minor | Medium |
| D-05 | Cap layer in the structure | 1 | Unsupported | Minor | High |
| D-06 | Room for field management | 1 | Supported | none | Medium |
| E-01 | Short-device figure of merit | 2 | Partially Supported | Minor | Medium |
| E-02 | Area normalisation | 1 | Partially Supported | Minor | Medium |
| E-03 | 222 MW/cm2 figure of merit | 2 | Partially Supported | Major | Medium |
| E-04 | Highest MODFET figure of merit | 3 | Contradicted | Major | High |
| E-05 | Highest MODFET breakdown voltage | 2 | Supported | none | Medium |
| E-06 | Among the highest lateral Ga2O3 values | 2 | Supported | none | Medium |
| E-07 | Prior uniformly doped records | 1 | Supported | none | Medium |
| E-08 | Limits of uniformly doped channels | 2 | Partially Supported | Minor | Medium |
| E-09 | Field largely unexplored | 1 | Supported | none | Medium |
| E-10 | Benchmark against prior devices | 2 | Partially Supported | Minor | Medium |
| E-11 | Promise of modulation doping | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | N. K. Kalarickal et al., β-(Al0.18Ga0.82)2O3/Ga2O3 Double Heterojunction Transistor With Average Field of 5.5 MV/cm, IEEE Electron Device Letters 42, 899 (2021) | abstract | confirmed |
| C-002 | C. Joishi et al., Breakdown Characteristics of β-(Al0.22Ga0.78)2O3/Ga2O3 Field-Plated Modulation-Doped Field-Effect Transistors, IEEE Electron Device Letters 40, 1241 (2019) | abstract | confirmed |
| C-003 | N. K. Kalarickal et al., Electrostatic Engineering Using Extreme Permittivity Materials for Ultra-Wide Bandgap Semiconductor Transistors, IEEE Transactions on Electron Devices 68, 29 (2021) | abstract | confirmed |
| C-004 | A. Bhattacharyya et al., 4.4 kV β-Ga2O3 Power MESFETs with Lateral Figure of Merit exceeding 100 MW/cm2, arXiv preprint (2022) | full_text | confirmed |
| C-005 | Y. Zhang et al., High Mobility 2DEG in modulation-doped β-(AlxGa1-x)2O3/Ga2O3 heterostructures, arXiv preprint (2018) | full_text | confirmed |
| C-006 | Y. Qin et al., 10 kV, 250°C Operational, Enhancement-Mode Ga2O3 JFET with Charge-Balance and Hybrid-Drain Designs, IEDM (2024) | abstract | confirmed |
| C-007 | A. Bhattacharyya et al., High-Mobility Tri-Gate β-Ga2O3 MESFETs With a Power Figure of Merit Over 0.9 GW/cm2, IEEE Electron Device Letters 43, 1637 (2022) | abstract | confirmed |

## Appendix C: Limits of this review

- Every source the review relies on was opened, several as abstracts only and [15] and [38] as preprints; other references cited by the paper were not read; the record lookup of [23] failed.
- No raw data; plot values were read from vector paths (Figs. 2–5b) or the embedded raster image (Fig. 5a).
- The search for prior records was not exhaustive.
- Core checklist benchmark sources were not opened.
- No supplementary material exists or was supplied.
