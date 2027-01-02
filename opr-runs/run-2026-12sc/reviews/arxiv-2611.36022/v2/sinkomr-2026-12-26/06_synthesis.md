# Review of "RF Heating in a TESLA 9-Cell Cavity Using Modes of the First Dipole Passband: The reversed role of HOM Couplers"

| | |
|---|---|
| Paper | arXiv:2611.36022v2 |
| Notices on the paper | none found on the arXiv abstract page (2026-12-26) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper heats a warm, open TESLA 9-cell niobium cavity in air by feeding rf into a higher-order-mode (HOM) coupler on four modes of the first dipole passband, and maps the surface with an infrared camera. The central demonstration stands: the dipole modes accept power through these couplers far better than the fundamental passband does through the main coupler, the π mode gives the most even heating of the four, and the measured patterns follow the simulated fields. The headline numbers in the abstract are stated more broadly than the data allow. The 14 K limit on surface temperature span holds for the π mode only; the paper's own profiles give about 22 K for 7π/9 and 17 K for 6π/9. Only one run averaged above 200 W, at 201.5 ± 7.5 W. "Almost ideal" coupling holds as input matching for the π and 8π/9 modes, and the claim that in-air gradients represent vacuum ones is not shown for end-to-centre differences. All of these can be repaired by narrowing the wording; one (transfer to vacuum) needs a calculation or a measurement.

**In plain language.** The authors warmed a metal accelerator cavity with radio waves through ports normally used to remove unwanted energy, and watched it with a heat camera. The idea works as a warm bench test. The summary sentence promises a more even temperature, more power and more general conclusions than some of their own graphs show.

## 2. What the paper establishes

- **Coupling.** The first dipole passband couples much better than the fundamental through HOM couplers; the π, 8π/9, 7π/9 and 6π/9 modes are the best, and port R is stronger than port L (B-01, B-03, B-04). Input reflection at HOM (R) is about 1 % for π and 8π/9 (B-05). Independent room-temperature work agrees [C-001].
- **Cutoff.** The drive frequencies lie below the beam-pipe cutoff (B-02).
- **Patterns.** Iris maxima, the 90° shift between iris and equator, hot end cells in 8π/9 and the larger iris peaks in 7π/9 and 6π/9 agree with simulation or are plain in the data (B-08, C-01, C-05, D-01, D-07, D-08).
- **Equators.** Azimuthal differences on Li6–Li9 reach 4 K (π) and 4.5 K (8π/9) and settle within 20 min (C-02, C-03, C-04, C-07).
- **Ranking.** π is the most uniform single mode of the four (E-03).
- **Method.** Coating the cavity, referencing emissivity to contact sensors, testing its sensitivity, and rotating the cavity to widen the view are sound and give detail that point sensors would miss (A-03, A-04, A-06, A-07, E-07). The paper itself says that transfer to vacuum is not demonstrated and that power handling without convection is unknown.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The temperature spread is narrower in scope than stated (D-04, D-02, D-03)

The abstract says spans do not exceed 14 K. Fig. 16 (7π/9) runs from about 33.2 °C on the cells to 55.0 °C, about 22 K; Fig. 17 (6π/9) about 17 K. For 8π/9, Table III (52.0 °C at an iris) and Fig. 12 (about 30 °C on Li6) suggest about 22 K, from separate runs.

![7π/9 temperature profile after 20 minutes](figures/fig16_7pi9.png)

*What to look at: the peak near 55 °C and the cell minima near 33 °C. From Fig. 16 of R. Schöder et al., arXiv:2611.36022v2; cropped.*

The 13.6 K of the conclusion is a π-mode estimate. Its base, 10.6 K, is described as the spread "along the entire cavity contour", but the same trace in Fig. 15 reaches 29.5 °C on the beam pipe (18 K to the maximum). The dip to about 34 °C at the central cell is the taped sensor region, which p. 3 says reads irregularly. Leaving out the beam pipes may be reasonable, but it is not stated. The added 1 K for the iris is a judgement, and the unseen back of the cavity is not reported although PT100 sensors sit there. **What holds:** about 14 K over the visible cells in the π mode at 140 W. **To resolve:** say so in the abstract, state the excluded regions, give the other modes' spans and the PT100 readings.

#### I-2: Power above 200 W is within one run's uncertainty (B-06)

Forward powers at the coupler were 177, 190, 201.5 and 193 W. Only the 7π/9 run is above 200 W, by less than its ±7.5 W. The conclusion quotes ±5 W for the same powers. Runs lasted 20 min in air; no coupler temperature or leak test is given. **What holds:** one HOM coupler carried about 180 to 200 W forward cw for 20 min in air without visible damage. **To resolve:** quote that, or run clearly above 200 W.

#### I-3: Transfer of the gradients to vacuum is asserted in the abstract (E-01)

The abstract says the gradients depend only weakly on absolute temperature and are therefore accessible in air. Surface heat loss, which differs between air and vacuum, is left out (the arXiv listing abstract does name it), and the conclusion says transfer is not demonstrated. The reviewer's estimate (05_methods.md, Topic 5; assumed h ≈ 8 W/m²K, recalled Nb conductivity) is that iris-to-equator and azimuthal differences change by roughly 5 to 20 %, but end-to-centre differences could grow by up to several times in a long vacuum run with no end heat sinks. **To resolve:** a vacuum run with the PT100s, or a thermal model with both boundary conditions; meanwhile limit the statement to local gradients.

## 4. Minor and cosmetic points

- A-01 (cosmetic): the lens focal length cannot be 10 cm with a 42° view and 1.8 mm pixels; 10 mm is evidently meant.
- B-05 (note, no severity): the abstract should name the modes and port for "almost ideal" coupling; at port R reflection is 6 % for 7π/9 and 14 % for 6π/9, and 66 to 87 % of forward power is dissipated in the cavity.
- A-05: coating raises radiative loss severalfold, but the temperature rise falls by less (about 1.4 to 2.5 in a rough estimate) because of convection.
- A-08: R² on fitted points does not test the interpolation across the taped region.
- A-09: ±7.5 W is assigned, not composed; give a budget.
- C-06: ΔT in 8π/9 is not generally larger than in π (4.5, 2.8, 1.3, 1.0 K against 4.0, 2.8, 1.9, 2.0 K).
- D-06: 6π/9 does not heat the central cell; alternation is untested.
- D-09: the tape emissivity of 0.97 is given without data.
- D-10: the 8π/9 iris spread is not shown to bound 7π/9 or 6π/9.
- E-02: the "preliminary analytical investigations" are not shown.
- E-05: the asymmetry may come from field flatness, or from always feeding the same port; swapping ports would tell.
- E-06: that hot end cells would compensate beam-pipe losses is untested.
- Other: the CST results are cited as Fig. 9 (should be Fig. 7); the drive-frequency tracking method is not described; no data statement.

## 6. References

[6] and [11] support their use. [8], on which the FPC-coupling statement and mode alternation lean, could not be opened (publisher refused; no open copy found); the coupling statement is independently supported by Berrutti et al., arXiv:1902.03172 [C-001]. That work, which feeds 1.3 GHz 9-cell cavities through HOM couplers on these passbands, is not cited and should be. [9] and [10] could not be reached. References [3], [5] and [7] were not opened; no finding rests on them.

## 7. Methods

Thermometry is sound for temperature differences. The power balance is well conceived but lacks an uncertainty budget and a description of frequency control. The surface is only partly sampled and the sampled region is not always stated. There is one run per mode, always fed from one port. No data are offered.

## 8. What would settle the open questions

No finding is Critical. In order of value:

1. A vacuum run, or a two-boundary-condition thermal model (I-3).
2. Per-mode table of spans, with regions included, and the PT100 readings (I-1).
3. The frequency-control method and an uncertainty budget for the power balance.
4. A longer run clearly above 200 W with a feedthrough thermometer and leak check (I-2).
5. A π run fed from HOM (L), and one repeat.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: much better coupling on the dipole passband | established |
| B-05: almost ideal rf coupling | established |
| B-06: coupler power handling above 200 W cw | established in part |
| C-07: azimuthal ΔT 4 K (π), 4.5 K (8π/9) | established |
| D-03: π-mode overall spread 13.6 K | established in part |
| D-04: spans not exceeding 14 K | established in part |
| E-01: gradients weakly dependent on absolute temperature | established in part |
| E-03: π the most promising mode | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | lens focal length | 1 | Contradicted | Cosmetic | High |
| A-02 | pixel footprint | 1 | Supported | none | High |
| A-03 | coverage above 50 percent | 1 | Supported | none | Medium |
| A-04 | rotation time short against thermal time | 1 | Supported | none | High |
| A-05 | coating and temperature rise | 2 | Unsupported | Minor | Medium |
| A-06 | emissivity 0.95 | 1 | Supported | none | Medium |
| A-07 | sensitivity to emissivity | 1 | Supported | none | High |
| A-08 | polynomial interpolation | 1 | Partially Supported | Minor | Medium |
| A-09 | uncertainty of derived powers | 1 | Partially Supported | Minor | Medium |
| B-01 | favourable coupling in the dipole passband | 1 | Supported | none | High |
| B-02 | below beam-pipe cutoff | 1 | Supported | none | High |
| B-03 | four modes with strongest coupling | 1 | Supported | none | High |
| B-04 | right coupler couples more strongly | 1 | Supported | none | High |
| B-05 | almost ideal rf coupling | 1 | Supported | none | Medium |
| B-06 | power handling above 200 W | 2 | Partially Supported | Major | Medium |
| B-07 | no damage seen | 1 | Supported | none | Medium |
| B-08 | 90° shift between iris and equator maxima | 1 | Supported | none | High |
| C-01 | hot spots move with the cavity | 1 | Supported | none | Medium |
| C-02 | Li9 hottest, 4 K | 1 | Supported | none | High |
| C-03 | spread settles after 15 min | 1 | Supported | none | High |
| C-04 | cooler cells, smaller spread | 1 | Supported | none | High |
| C-05 | end cells hotter in 8π/9 | 1 | Supported | none | High |
| C-06 | field differences reflected in ΔT | 2 | Partially Supported | Minor | High |
| C-07 | largest equator differences | 1 | Supported | none | Medium |
| D-01 | iris maxima | 1 | Supported | none | High |
| D-02 | contour spread of 10.6 K | 1 | Partially Supported | Major | Medium |
| D-03 | 13.6 K overall spread | 2 | Partially Supported | Major | Medium |
| D-04 | spans not exceeding 14 K | 2 | Partially Supported | Major | High |
| D-05 | middle cells cooler | 1 | Supported | none | High |
| D-06 | modes for heating the middle cells | 2 | Partially Supported | Minor | High |
| D-07 | larger iris excess in 7π/9 and 6π/9 | 1 | Supported | none | High |
| D-08 | iris azimuthal spread 2.9 K | 1 | Supported | none | Medium |
| D-09 | in-situ tape emissivity | 1 | Cannot Evaluate | Minor | Medium |
| D-10 | 8π/9 iris spread as a conservative bound | 2 | Unsupported | Minor | Medium |
| E-01 | gradients transfer from air to vacuum | 2 | Partially Supported | Major | Medium |
| E-02 | analytical investigations | 2 | Cannot Evaluate | Minor | High |
| E-03 | π mode the most promising | 2 | Supported | none | High |
| E-04 | single-mode use unsuitable | 2 | Supported | none | Medium |
| E-05 | asymmetry from field flatness | 2 | Unsupported | Minor | Medium |
| E-06 | hot end cells compensate end losses | 2 | Unsupported | Minor | Medium |
| E-07 | finer detail than point sensors | 1 | Supported | none | High |
| E-08 | HOM antennas as power input | 1 | Supported | none | High |
| E-09 | fundamental power coupler limitation | 1 | Supported | none | Medium |
| E-10 | thermal treatments improve Q0 | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Berrutti et al., arXiv:1902.03172 | full_text | confirmed |
| C-002 | Aune et al. (read as arXiv:physics/0003011) | full_text | confirmed |
| C-003 | Glock et al., arXiv:2412.13628 | full_text | confirmed |
| C-004 | Schöder et al., PRAB 29, 074401 | metadata | unverified |
| C-005 | Wanzenberg, TESLA 2001-33 | none | unverified |
| C-006 | Posen et al. (read as arXiv:1907.00147) | full_text | confirmed |
| C-007 | Tamashevich et al. (abstract page and arXiv:2307.09094) | full_text | confirmed |
| C-008 | Ito et al., SRF2021 | full_text | confirmed |
| C-009 | Schöder et al., IPAC'26 | none | unverified |

## Appendix C: Limits of this review

- [8], [9], [10] were not read (publisher refusal or hosts blocked in this environment). No Major finding rests on them.
- No camera datasheet could be opened; A-01 rests on the paper's own numbers and optics.
- Niobium thermal conductivity, natural-convection coefficients, bare-niobium emissivity and the 39 mm beam-pipe radius are recalled values, used in estimates only.
- Plot readings are from 350 dpi crops (about ±0.5 K on Figs. 16 and 17).
- No raw data were available.
