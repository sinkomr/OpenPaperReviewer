# Review of "Coordination-locked entanglement for wave attenuation and impact resistance"

| | |
|---|---|
| Paper | arXiv:2612.11429v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | claude-sonnet-5-6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports a polyacrylamide hydrogel rich in CaCl2 (CL-HEN) with strain hardening, low hysteresis, broadband damping (tan δ above 0.5 from 10^1 to 10^13 Hz, peak above 3) and resistance to penetration. The quasi-static comparison with two lower-salt gels and the repeat-impact cushioning series hold up. The broadband damping result does not: at high reduced frequency the paper's loss factor is inconsistent with its own modulus curves (and the plotted range is slightly narrower than stated). The drop-weight penetration record absorbs about 3 J of a 132 J impact, so it does not show that the sheet stopped the weight.

**In plain language.** Adding a lot of calcium chloride makes this gel stretchier in a useful way and less bouncy. The claim that it damps vibrations over twelve powers of ten in frequency is not supported by the graph shown. One of the two puncture tests has numbers that do not add up.

## 2. What the paper establishes

- Three gels differing in CaCl2 content were made by one recipe (A-01); relaxation times shorten with salt (A-05).
- CL-HEN strain-hardens without yielding in quasi-static tension, with narrow loops at small stretch and tough pure-shear values (B-01, B-02, B-03, B-05, E-03).
- Under ball drop, CL-HEN transmits much less acceleration than the two commercial elastomers tested (C-07).
- Behind a 1 mm layer the peak force stays low over twenty impacts (D-06), and SHPB loops persist over ten impacts (D-02).
- A clamped 1 mm sheet was not perforated by a 0.7 g aluminium projectile up to 190 m/s in the shots shown (D-08).

## 3. Main problems

### 3.1 Critical

#### I-1: The broadband damping result is not supported by the master curve (C-01, C-02, C-04)

Fig. 3a gives tan δ ≈ 0.47 at 10 Hz (crossing 0.5 near 20 Hz) and ends near 10^12.6 Hz, against the stated 10^1 to 10^13 Hz. These gaps are small; the main problem is consistency. Fig. 3b carries the same curve two decades past Fig. 3a. For a local power law E* ∝ (iω)^n one has tan δ = tan(nπ/2). Above 10^10.7 Hz, E' has n ≈ 0.13, giving about 0.2 where 1.7–2.0 is plotted; at 10^7–10^9 Hz, about 0.9 against 2.2–2.7; in the −20 °C segment holding the peak, about 1.6 against about 3.3. Using |E*| changes little, and the −50 and −40 °C stretches are single isothermal sweeps, so shifting does not explain it. The moduli reach 150–250 GPa for a water-containing gel, and the low-rate E' (7–10 MPa) is about 20–30 times the small-strain slope of the tension test (about 0.3–0.4 MPa). No thermal analysis shows that the CaCl2 solution stays liquid or glassy down to −50 °C. Which of ice, clamping or data processing is responsible cannot be told from the paper. Raw isotherms, shift factors and DSC would settle it.

![Master curve of Fig. 3a](figures/fig3a_master_curve.png)

*What to look at: the dashed 0.5 line against the tan δ circles near 10^1 Hz, and the modulus axis reaching 10^5 MPa. From Fig. 3a of Lu et al., arXiv:2612.11429v1; cropped and enlarged.*

#### I-2: The drop-weight record does not show the weight being stopped (D-07)

Impact energy is 19.3 kg × 9.81 m/s² × 0.7 m = 132 J. The plotted curves enclose about 3 J (mean near 0.5 kN over 6 mm) and return to zero force at 6.5–7.3 mm while displacement is still increasing. Stopping 132 J at 0.5–0.6 kN (the text says 600 N) needs 22–27 cm. A mechanical stop, a different actual energy, a truncated or mis-scaled axis, or passage through the sheet could explain it; the paper does not say, and the photographs cited (Fig. S14) were not available (Medium confidence). The full force–velocity record and test settings would resolve it.

![Force-displacement curves of Fig. 4g](figures/fig4g_force_displacement.png)

*What to look at: force falls to zero near 7 mm. From Fig. 4g of Lu et al., arXiv:2612.11429v1; cropped and enlarged.*

### 3.2 Major

#### I-3: Entanglement is not measured (A-02, E-01, E-02)

SEN, HEN and CL-HEN differ only in CaCl2 concentration; monomer and initiator are identical. Nothing measures entanglement density, chain length, pull-out or stress delocalisation. The improvement with salt stands; attributing it to locked entanglements does not yet. Reversible Ca2+ bridges alone could explain it.

#### I-4: Compression stresses and the stated machine are inconsistent (B-04)

90.2 MPa on a 6 mm radius cylinder is 10.2 kN; even the 90% cycling peak (37 MPa) is 4.2 kN. A published description of the same Instron model lists a 3 kN load cell [C-001]. A radius that is really a diameter or another load cell could explain it; the source is one laboratory's configuration. The 5,000-cycle series (B-06, now Minor) would take about 25 h with no drying control described.

#### I-5: Damping bandwidth ranking (C-05)

Fig. 3a gives about 11.3 decades above 0.5; a compared gel is reported at 10^-4 to 10^7 Hz [C-004]. A clear margin rests on the Fig. 3b curve, which runs two decades past Fig. 3a.

#### I-6: SHPB moduli (D-01)

No equilibrium check or modulus definition for a soft specimen in the main text (Fig. S8 not supplied); strain ranges differ between Fig. 4a and 4c.

#### I-7: Polyurea–Kevlar ranking (D-09)

The cited work used a 1.1 g fragment-simulating projectile and other fixtures [C-003]. Similar areal density is plausible for a 1 mm gel but is not stated.

## 4. Minor and cosmetic points

- A-03: 288.1 eV is where amide carbon is expected [C-002]; it does not show carboxyl groups.
- A-04: XPS shifts on dried gels with no charge reference.
- B-07, C-03, D-03, D-05: evidence only in the missing supplement.
- C-06: joule values not reproducible from what is given.
- C-08: PAAm control has different geometry; HEN omitted.
- C-10: no polyurea value given; source not opened.
- B-06: energy falls to about 80% over 5,000 cycles (stated by the paper), so 'nearly unchanged' overstates it.
- C-09: 3.4 Np/mm rests on one 4/5 mm pair without uncertainty; the implied 118 dB loss needs an unstated high gain.
- D-04: cushioned impulses digitised at 0.57 N s (300 mm) and 0.97 N s (800 mm), below m v0 = 0.66 and 1.07 N s.
- Cosmetic: 0.25 T corresponds to a 10.6 MHz proton frequency, not the 12 MHz stated; "Hysterisis" on Fig. 2 axes; Fig. 2b curves are offset without saying so; the BPP equation is never used.

## 6. References

All 46 records were found. [1] and [13] support the damping work they report, though the bandwidth [13] reports is close to that of CL-HEN in Fig. 3a; [10] does not support the ballistic ranking. [11], [46], [25], [30] and [31] could not be read.

## 7. Methods

The recipe, instruments and specimen sizes are mostly stated, and the mechanical comparisons across three gels use one protocol. Gaps: characterisation of the gels, TTS validation, load range and drying, ultrasonic referencing, SHPB equilibrium, impact energy balance, ballistic repeats, and posting of the supplement and data.

## 8. What would settle the open questions

Smallest set for the Critical issues: (1) raw DMA isotherms with shift factors and DSC to −50 °C; (2) the full drop-tower record with velocity, stopper settings and specimen photographs. Then: load cell and specimen dimensions for compression; molar mass or plateau modulus; controls that vary salt and entanglement separately; attenuation with several thicknesses and a water reference; SHPB pulses; matched ballistic tests.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-01: Damping bandwidth, 12 decades | contradicted |
| C-02: Peak tan δ above 3 | not established |
| D-06: Twenty repeated drop-weight impacts | established |
| D-07: Drop-weight penetration resistance | contradicted |
| D-08: No perforation by projectile | established |
| E-01: Coordination-locked entanglement reshapes the trade-off | established in part |
| E-02: Mechanism of locked entanglements | established in part |
| E-03: No plastic yielding | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Composition series | 1 | Supported | none | High |
| A-02 | Sparsely versus highly entangled | 2 | Unsupported | Major | High |
| A-03 | Carboxylate from hydrolysis | 2 | Unsupported | Minor | Medium |
| A-04 | Ca 2p shift | 1 | Partially Supported | Minor | Medium |
| A-05 | T2 distribution | 1 | Supported | none | High |
| B-01 | Tensile response | 2 | Supported | none | High |
| B-02 | Small-stretch hysteresis | 1 | Supported | none | Medium |
| B-03 | Fracture toughness | 2 | Supported | none | Medium |
| B-04 | Compressive strength at 95% strain | 2 | Unsupported | Major | Medium |
| B-05 | Tensile cycling at stretch 2.7 | 1 | Supported | none | High |
| B-06 | 5,000 compression cycles | 2 | Partially Supported | Minor | Medium |
| B-07 | Energy retention at larger stretches | 1 | Cannot Evaluate | Minor | High |
| C-01 | Damping bandwidth, 12 decades | 3 | Contradicted | Critical | High |
| C-02 | Peak tan δ above 3 | 3 | Unsupported | Critical | Medium |
| C-03 | WLF shift factors | 1 | Cannot Evaluate | Minor | High |
| C-04 | Master curve as a material property | 2 | Contradicted | Major | High |
| C-05 | Comparison with other damping materials | 2 | Unsupported | Major | Medium |
| C-06 | Ultrasonic heating | 2 | Partially Supported | Minor | Medium |
| C-07 | Ball-drop vibration | 2 | Supported | none | Medium |
| C-08 | Rebound energy absorption | 1 | Partially Supported | Minor | Medium |
| C-09 | Ultrasonic attenuation coefficients | 2 | Partially Supported | Minor | Low |
| C-10 | Comparison with polyurea attenuation | 2 | Cannot Evaluate | Minor | Medium |
| D-01 | Rate stiffening in SHPB | 2 | Partially Supported | Major | Medium |
| D-02 | Ten repeated SHPB impacts | 2 | Supported | none | Medium |
| D-03 | SEN and HEN softening | 1 | Cannot Evaluate | Minor | High |
| D-04 | Backing-force reduction | 1 | Partially Supported | Minor | Medium |
| D-05 | Comparison with commercial cushions | 1 | Cannot Evaluate | Minor | High |
| D-06 | Twenty repeated drop-weight impacts | 2 | Supported | none | High |
| D-07 | Drop-weight penetration resistance | 3 | Contradicted | Critical | Medium |
| D-08 | No perforation by projectile | 2 | Supported | none | Medium |
| D-09 | Better than polyurea–Kevlar | 3 | Unsupported | Major | High |
| E-01 | Coordination-locked entanglement reshapes the trade-off | 3 | Partially Supported | Major | Medium |
| E-02 | Mechanism of locked entanglements | 3 | Partially Supported | Major | Medium |
| E-03 | No plastic yielding | 2 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Yu, Z., Voumard, B., Shea, K (doi:10.1016/j.dib.2021.107527) | full_text | confirmed |
| C-002 | Renault, J.-P (doi:10.3390/ijms23158227) | full_text | confirmed |
| C-003 | Li, X., Yuan, M., Huang, C (doi:10.1016/j.heliyon.2024.e29113) | full_text | confirmed |
| C-004 | Chen, G (doi:10.1126/sciadv.adv5292) | full_text | confirmed |
| C-005 | Huang, J (doi:10.1038/s41467-021-23984-2) | full_text | confirmed |
| C-006 | Booij, H (doi:10.1007/BF01520701) | metadata | unverified |
| C-007 | Kim, J., Zhang, G., Shi, M (doi:10.1126/science.abg6320) | none | unverified |
| C-008 | Cheng, J (doi:10.1007/s10409-019-00906-6) | metadata | unverified |
| C-009 | Hassan, S., Kim, J (doi:10.1016/j.jmps.2021.104675) | metadata | unverified |
| C-010 | Li, X (doi:10.1016/j.jcrysgro.2019.01.027) | metadata | unverified |
| C-011 | Gao, Y (doi:10.1016/j.jcis.2017.10.045) | metadata | unverified |

## Appendix C: Limits of this review

- No supplementary figures or videos were available (S1–S6, S8–S15, V1–V3).
- Values read from figures carry the stated reading uncertainty; no raw data were available.
- [11], [46], [25], [30], [31] and Booij–Thoone were not read; statements resting on them are not used for any negative verdict.
- [13] and the load-cell source were read through a page-fetch tool; [1] only in part.
- The load-cell rating of the testing machine was not confirmed from the manufacturer (its site was not reachable).
- No source for the freezing point of the CaCl2 solution was opened; ice formation is raised only as an alternative.
