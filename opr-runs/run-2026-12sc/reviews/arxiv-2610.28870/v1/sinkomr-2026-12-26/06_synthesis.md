# Review of "Development of a Prototype Superconducting Radio-Frequency Multicell Cavity for Compact, Conduction-Cooled Accelerators"

| | |
|---|---|
| Paper | arXiv:2610.28870v1 |
| Notices on the paper | none found on the arXiv listing; publisher page not opened |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | claude-sonnet-5-6; effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports the preparation and testing of a three-cell Nb3Sn-coated 1.3 GHz cavity, first in liquid helium and then conduction cooled. The engineering record is concrete and the main sequence holds: a good 2 K baseline, 8.9 MV/m after the second coating, degradation after a handling deformation, a second deformation in the test cryostat, and a conduction-cooled test ended by a damaged RF input line. The main reservation is how the conduction-test result is read: the quoted 4.3 MV/m is a centre-cell field in the π/3 mode, while the accelerating π mode gave 3.9 MV/m in one cell and about 3.1 MV/m over the cavity, and the comparison with the IMP cavity overstates the margin. Several numbers or signs in the text disagree with the paper's own tables and figures.

**In plain language.** The team built and tested a small superconducting accelerating structure cooled by refrigerators instead of liquid helium. It was bent during handling and performed well below its goal. The tests and failures are useful to know about, but the headline gradient is more favourable than what the accelerating mode delivered.

## 2. What the paper establishes

- Ring welding left the field flatness essentially unchanged (A-01), and the uncoated cavity met a 16.3 MV/m baseline at 2 K (A-03).
- Coated-cavity performance after the first coating (A-04) and clear improvement after electropolishing and recoating (A-06).
- The shortfall against the design gradient is mainly from handling damage (D-02), though the conduction run did not reach a measured cavity limit.
- A handling deformation degraded the film (B-05), the damage lying by elimination in the centre cell (B-06).
- The second deformation is well documented by frequencies, photographs and bead pull (C-02, D-08), and the flange heating is traced to the input connection (C-04).
- The π-mode conduction-cooled field in cell 3 (C-09), low heat load at these fields (D-10, D-06).
- A useful account of fabrication and handling lessons (D-09). The sacrificial-cavity weld trials, the post-test bead pull and the re-evaluation of fields with it are sound practice.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The headline gradient is not the accelerating-mode gradient, and the IMP comparison fails (D-01, D-03)

18.4 mT was reached in the centre cell in the π/3 mode (Fig. 30). Dividing by the π-mode ratio 4.30 mT/(MV/m) gives an equivalent, not a gradient that would accelerate a beam. The π mode reached 16.9 mT (3.9 MV/m) in cell 3. Weighting the cells by bead-pull amplitude (0.56 : 0.81 : 1, calculation in C-08) gives about 3.1 MV/m over the cavity; the paper's own first estimate was 3.3 MV/m. The statement that IMP's 2.3 MV/m is "less than half" of 4.3 is false arithmetically (ratio 0.53), and like for like it is 2.3 against about 3.1 MV/m. The IMP preprint also reports 14.90 MV/m peak electric field in pulsed mode [C-001], not mentioned. *Resolve:* quote the π-mode cavity gradient in abstract and conclusion and compare CW with CW.

#### I-2: Field reached is not performance reached (B-07)

The end cells reached 43-44 mT in the 2π/3 mode (Fig. 15, plotted against forward power only). No Q0 is given, while the design target is Q0 = 1×10^10 at 10-12 MV/m. *Estimate (calculation):* if the input coupling was fixed, the flattening of field with power implies Q0 fell at least about 3-fold over the ramp. "Near 10 MV/m" is shown for peak field only. The same gap limits the outlook for the design target (D-04, Minor). *Resolve:* Q0 against field for that mode.

#### I-3: The flange-cover mitigation has no comparison (A-08)

The conclusion says the molybdenum covers successfully mitigated an early Q-slope and furnace contamination. The single-cell qualification is not shown, and no coating of an NbTi-flanged cavity without covers or composition analysis is given. What stands is that coatings made with covers showed no strong low-field slope. A separate sentence says peak temperatures were lowered (A-09); no lower temperature is reported.

## 4. Minor and cosmetic points

- C-05: further damage from the second deformation is likely but not isolated. Near 17 mT, Q0 was about 1.6-1.8×10^9 in the cryostat against about 1×10^9 in the last vertical test (Figs. 13, 30; different temperature and field distribution), while low-field Q0 was lower. Fig. 25 fluxgates read 40-130 µT in places, not discussed (offsets are likely part of this), against 1 µT in the simulation and components up to about 15 µT at Tc in the earlier single-cell run [C-002]. *Estimate (calculation; sensitivity from C-002):* about 44 nΩ or more of excess surface resistance corresponds to about 6 µT trapped (4-22 µT for 12-2 nΩ/µT). *Falsifier:* a low-field cooldown with zeroed sensors, or a vertical re-test, recovering the low-field Q0 would favour trapped flux.
- B-04: post-plating Q0 printed as 3.5×10^9; Fig. 13 shows about 4×10^8 at 4.5 MV/m.
- B-08: Eq. 4 lacks the 10 K reference of Eq. 2. A refit of the plotted points reproduces 158.4 nm and 17.830 K with the printed form, and gives 186.7 nm and 17.94 K with the reference term (174 nm, 17.89 K with a free offset).
- C-01: the frequency shifts are decreases in Tables I and II; the text says increases.
- C-08: "field ratios 1 : 2.1 : 3.2" are energy ratios; field ratios are about 1 : 1.45 : 1.8.
- A-09: no lower peak coating temperature or reference for it is given.
- A-06: the last points at 8.9 MV/m plot near 4.3-4.5×10^9, slightly under the quoted 5.0×10^9. A-04: 7.7 MV/m converts to 33 mT, not 32.
- A-02, A-05, A-07: weld, hysteresis and defect diagnoses are plausible but incompletely shown.
- B-01: model uses 2.4 mm rings, 5 mm copper and 1 µT; hardware has 2.8 mm, about 3.6 mm, and plotted fields far higher. B-02, B-09: data not shown.
- B-03: an unchanged cooldown shift does not show a reduced pinch. D-07: no stress comparison.
- C-03: the 75-135 mK gradient excludes a sensor reading about 0.4-0.5 K high.
- C-06, C-07: heater-field and feedthrough explanations are not isolated; heating was largest in the π/3 mode.
- D-05: the 150-200 kHz threshold needs a source and a stated cavity type.
- Reference [15]: the registry's first author differs from the one cited.

## 6. References

[5] supports the CW numbers but not the comparison drawn from them. [17] supports the 50 mT record and set-up. [12] could not be opened. [20] supports the frequency-shift method [C-010]. An uncited report [C-003] supports the sensitivity of Nb3Sn to room-temperature deformation. [4], [6], [11], [13], [15], [19], [23] were not read.

## 7. Methods

RF data carry error bars and the post-test field redistribution is measured. Gaps: coupling and power calibration after line damage, ambient magnetic field, unshown qualification data, the penetration-depth fit, and no data-availability statement.

## 8. What would settle the open questions

1. A vertical 4.3 K re-test of the returned cavity in low field, all three modes (separates film damage from trapped flux, C-05).
2. π-mode cavity V_acc from the measured profile, with Qext and calibration (I-1).
3. Q0 against field for the 2π/3 end-cell data (I-2).
4. Fluxgate zero check and heater on/off test.
5. Flange-cover comparison data (I-3).
6. Corrected signs, exponent, ratios and fit.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| D-01: 18.4 mT, 4.3 MV/m in one cell | established in part |
| D-02: shortfall primarily from deformation | established |
| D-08: end cells strong in peak field; handling degraded film | established |
| B-07: end cells capable of near 10 MV/m | established in part |
| A-08: covers mitigated Q-slope and contamination | established in part |
| D-09: insights and guidance | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Welding leaves field flatness unchanged | 1 | Supported | — | High |
| A-02 | Weld parameters do not disturb the RF surface | 2 | Partially Supported | Minor | Medium |
| A-03 | Baseline 2 K performance | 1 | Supported | — | High |
| A-04 | Performance after first coating | 1 | Supported | — | High |
| A-05 | Weld defect explains Q hysteresis | 2 | Partially Supported | Minor | Medium |
| A-06 | Performance after second coating | 2 | Supported | — | Medium |
| A-07 | Centre-cell defect limits the second coating | 2 | Partially Supported | Minor | Medium |
| A-08 | Molybdenum covers removed Q-slope and contamination | 2 | Partially Supported | Major | Medium |
| A-09 | Mitigation used a lower peak temperature | 1 | Unsupported | Minor | Medium |
| B-01 | Thermal simulation predicts 10.5 MV/m | 2 | Cannot Evaluate | Minor | Medium |
| B-02 | Pulse-plated copper conducts ten times less | 1 | Cannot Evaluate | Minor | Low |
| B-03 | Partial plating reduced the cooldown pinch | 2 | Unsupported | Minor | High |
| B-04 | Post-plating maximum gradient and Q0 | 2 | Contradicted | Minor | High |
| B-05 | Degradation caused by handling deformation | 2 | Supported | — | Medium |
| B-06 | Damage localised to the centre cell | 2 | Supported | — | Medium |
| B-07 | End cells can support near 10 MV/m | 2 | Partially Supported | Major | Medium |
| B-08 | Tc and penetration depth from frequency shift | 2 | Contradicted | Minor | High |
| B-09 | Frequency shift occurred mostly during cold spray | 1 | Cannot Evaluate | Minor | Medium |
| C-01 | Sign of the frequency shift in conduction test | 1 | Contradicted | Minor | High |
| C-02 | Plastic deformation during HTC assembly | 1 | Supported | — | High |
| C-03 | Cooldown gradient 75-135 mK | 2 | Partially Supported | Minor | High |
| C-04 | Flange heating from the input connection | 1 | Supported | — | High |
| C-05 | Deformation further degraded the film | 2 | Partially Supported | Minor | Medium |
| C-06 | Heater configuration generates local magnetic fields | 2 | Partially Supported | Minor | Medium |
| C-07 | Field shift explains feedthrough damage | 2 | Unsupported | Minor | Medium |
| C-08 | Quoted cell field ratios | 1 | Contradicted | Minor | High |
| C-09 | π-mode peak field and gradient | 2 | Supported | — | Medium |
| D-01 | Headline peak field and gradient | 2 | Partially Supported | Major | High |
| D-02 | Shortfall due mainly to deformation | 2 | Supported | — | Medium |
| D-03 | More than twice the IMP gradient | 2 | Contradicted | Major | High |
| D-04 | Design target still achievable | 2 | Partially Supported | Minor | Medium |
| D-05 | Frequency-shift damage threshold | 1 | Partially Supported | Minor | Medium |
| D-06 | Partial copper plating works thermally | 2 | Supported | — | Medium |
| D-07 | Partial plating reduced mass and stress | 1 | Partially Supported | Minor | Medium |
| D-08 | Vertical tests strong in end cells; handling degraded the film | 2 | Supported | — | Medium |
| D-09 | Insights and guidance from the work | 1 | Supported | — | Medium |
| D-10 | Low dynamic load at the reached gradients | 1 | Supported | — | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Yang et al., arXiv:2404.09187 ([5]) | full_text | confirmed |
| C-002 | Ciovati et al., arXiv:2302.07201v2 ([17]) | full_text | corrected |
| C-003 | Eremeev et al., arXiv:2307.10268 | full_text | confirmed |
| C-004 | Eremeev et al., SRF2015 ([12]) | none | unverified |
| C-005 | Geng et al., SRF2025 ([23]) | none | unverified |
| C-006 | Vennekate et al., SRF2023 ([6]) | none | unverified |
| C-007 | [19], copper thermal conductivity | none | unverified |
| C-008 | [13], Safa et al. | none | unverified |
| C-009 | [15], Quadt et al., OST response | metadata | unverified |
| C-010 | [20], Miyazaki and Venturini Delsolaro, arXiv:1806.04443 | full_text | confirmed |

## Appendix C: Limits of this review

- The publisher version (IEEE TASC) was not opened; it may differ from arXiv v1.
- accelconf.web.cern.ch, indico.jacow.org and www.ecfr.gov were refused by the session network policy and did not resolve through the fetch tool, so [6], [11], [12], [23] and [4] were not read.
- [5] and [17] were read as preprints.
- The B-08 refit uses points taken from the figure's vector paths, unweighted.
- Values read from figures carry the reading uncertainties in the extraction. Bead-pull phase is read as proportional to field squared, as the paper itself states (Sec. III-C); this agrees with its 97 % and 44 % flatness values.
- No raw data were available. A search result surfaced an automated summary page of this paper; it was not opened or used.
