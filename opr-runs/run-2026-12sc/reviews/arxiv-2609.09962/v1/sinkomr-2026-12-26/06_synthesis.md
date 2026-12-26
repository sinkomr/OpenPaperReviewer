# Review of "A unified quantum electrical platform for synchronous metrological realization of volt, ohm and ampere"

| | |
|---|---|
| Paper | arXiv:2609.09962v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper puts a programmable Josephson array and a graphene quantum Hall device in one conduction-cooled cryostat, 270 mm apart, and reports agreement of the voltage with a second array (2.6×10⁻⁹), of the resistance with the national standard (1.4×10⁻⁸), and a 50 µA current with a 6.6×10⁻⁸ budget. The co-location and the voltage and resistance comparisons stand. The current is not compared with its calculated value, so the consistency of the three units is not quantified, and the field below 50 nT is computed rather than measured. The single most important reason for caution is that no closure test of voltage, resistance and current is shown.

**In plain language.** The authors built one compact cold system that holds both a quantum voltage standard and a quantum resistance standard, which normally need very different magnetic surroundings. Checks against outside references show each works well there. The paper does not show that the current made from them is as accurate as stated.

## 2. What the paper establishes

- Both standards operate in one cryostat (F-01), with a compact prototype that supports a route to integration (F-05).
- No cross-coupling is detected in the field change or in accuracy at the stated uncertainties (F-03).
- The array voltage at 2 V agrees with an independent array: -0.7 nV, well within 2.6×10⁻⁹ (C-03, C-05). The ten trials are plotted and the Type A term follows from them.
- The Hall resistance agrees with the national standard to 8×10⁻⁹ with 1.4×10⁻⁸ uncertainty (D-03). This is an end-to-end test that gross contact or dissipation errors would fail.
- A current is derived from the two standards through a CCC (E-01, E-02).
- The magnet and array design figures are consistent (B-01, C-01).
- The statements taken from prior work on graphene, quantum anomalous Hall devices and on-chip integration match the sources read (A-01, A-03, A-05, A-06, A-07).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The 50 µA current is not tested against its expected value (E-03, E-04)

Table 3 gives a budget for reading a current over a 10 kΩ resistor, but the paper never states the current measured or its deviation from the value calculated from voltage and resistance (p. 7). Ref. [97], whose circuit is used, tests its source by exactly that deviation [C-002]. The authors can reply that voltage, resistance and circuit are each validated, so Ohm's law fixes the current; that does not show that this set-up delivers it. Without the deviation, "self-consistent" voltage, resistance and current have no number behind them, and the conclusion that the results verify transfer-free realization is not shown (the current is read through a calibrated 10 kΩ resistor and voltmeter). Reporting ΔI/I with its uncertainty would settle it.

#### I-2: "Synchronous realization with superior consistency" is only partly shown (F-04)

The paper states that both standards operate together with magnet and microwaves on (pp. 4-5), and the current loop uses both at once (pp. 7, 11). The evaluations use separate circuits (pp. 6-7, 10-11), no timeline or concurrent data are given, and no figure links the three results; at 50 µA the array supplies about 0.645 V, not the 2 V of the voltage test. What is shown is one cryostat that runs both standards and yielded all three results. A current closure result and a record of what ran together would resolve it.

#### I-3: Residual field below 50 nT is simulated, not measured (B-02)

The 38 nT figure is a static finite-element result (ED Fig. 1b). The paper says cryogenic measurements validate it (p. 9), but the only one reported is a change of about 5 nT on energizing the magnet, without data (p. 6). A change does not fix the absolute field, which can include remanence and trapped or ambient flux. The working array shows the environment was good enough for it, not that it was below 50 nT. An absolute field measurement at the chip would settle it.

## 4. Minor and cosmetic points

- F-02: "no measurable degradation" holds for accuracy, not for operating margin: the PJVS bias margin is reported to fall from about 2.4 to 1.4 mA against standalone operation (p. 5). No off/on runs isolate magnet, microwave or heat coupling; the Hall comparison made with microwaves on (p. 6) bounds their effect on resistance.
- A-02: routine GaAs operation is at about 1.5 K, not sub-kelvin [C-006].
- A-04: below 10⁻⁸ is demonstrated in the microampere range; nanoampere to milliampere is a design capability [C-002].
- B-03: the eight orders include distance; the shields give about 5.8 (simulated).
- B-04 (cosmetic): 35 µT to 38 nT is a factor of about 920, not over 1000.
- B-05: the -180 dB figure is an idealized, smoothed simulation.
- B-06: "below 4 K" conflicts with a PJVS set point of 3.8-4.2 K.
- B-07, C-02: the margin values and their cause have no data.
- C-04: 2.5 nV is the standard error; the standard deviation of the ten points is 7.9 nV.
- D-01, D-02: no plateau or R_xx data; contact resistances and current not given.
- F-06: scalability and transportability are not tested.
- Not claims: the text refers to "Fig. 2" where the figures are labelled M1 and M2; the separation is "axial" in the abstract and "horizontal" elsewhere; Table 2 and 3 totals differ from quadrature sums of the printed terms by rounding (14.1 vs 14.2, 6.54 vs 6.6).

## 6. References

Refs [74], [99], [100] and [101] support their use. Ref. [97] supports the circuit and the microampere accuracy, and only in part the nanoampere-to-milliampere range. All five were read as arXiv versions. Most of the 121 references were not opened or checked.

## 7. Methods

The voltage comparison is sound in design; the resistance comparison is a strong end-to-end test but lacks the usual device checks [C-006]; the current method lacks a closure result; shielding is computed rather than measured; no off/on controls isolate cross-coupling pathway by pathway; no data statement is given.

## 8. What would settle the open questions

1. ΔI/I of the generated current against its calculated value (I-1).
2. A timeline and data from one cooldown showing which measurements ran together (I-2).
3. Voltage, margin and resistance results with magnet, microwaves and QHR current each off and on (F-02).
4. Absolute field at the array position, cold, before and after energizing (I-3).
5. R_xy, R_xx and contact resistances; flat-spot curves.

The paper has no Critical finding; items 1, 2 and 4 would resolve the Major ones.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-02: 6 T beside below 50 nT | established in part |
| C-05: Voltage agreement | established |
| D-03: Hall resistance agreement | established |
| E-02: Current from the two standards | established |
| E-03: 50 µA current | established in part |
| F-01: Co-realization in one cryostat | established |
| F-03: Negligible cross-coupling | established |
| F-04: Synchronous volt, ohm, ampere | established in part |
| F-05: Route to integration | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Two quantities suffice | 1 | Supported | none | High |
| A-02 | GaAs operating conditions | 1 | Partially Supported | Minor | Medium |
| A-03 | Graphene QHR performance | 1 | Supported | none | High |
| A-04 | Range of Ohm's-law sources | 1 | Partially Supported | Minor | Medium |
| A-05 | Hohls on-chip integration | 1 | Supported | none | High |
| A-06 | Rodenbach prior result | 1 | Supported | none | High |
| A-07 | QAHR potential | 1 | Supported | none | High |
| B-01 | Magnet field | 1 | Supported | none | Medium |
| B-02 | 6 T beside below 50 nT | 2 | Partially Supported | Major | Medium |
| B-03 | Eight orders of attenuation | 2 | Partially Supported | Minor | High |
| B-04 | Additional attenuation | 1 | Contradicted | Cosmetic | Medium |
| B-05 | Microwave isolation | 2 | Partially Supported | Minor | Medium |
| B-06 | Temperatures below 4 K | 1 | Contradicted | Minor | High |
| B-07 | Cause of the margin loss | 2 | Unsupported | Minor | High |
| C-01 | Array output | 1 | Supported | none | High |
| C-02 | Bias margin values | 1 | Unsupported | Minor | High |
| C-03 | Mean deviation | 1 | Supported | none | High |
| C-04 | Scatter of the ten points | 1 | Contradicted | Minor | High |
| C-05 | Voltage agreement | 2 | Supported | none | Medium |
| D-01 | Plateau | 1 | Unsupported | Minor | High |
| D-02 | Longitudinal resistance | 2 | Unsupported | Minor | High |
| D-03 | Hall resistance agreement | 2 | Supported | none | Medium |
| E-01 | Triple connection | 2 | Supported | none | Medium |
| E-02 | Current from the two standards | 2 | Supported | none | Medium |
| E-03 | 50 µA current | 2 | Partially Supported | Major | High |
| E-04 | Self-consistency and no transfer | 2 | Unsupported | Major | High |
| F-01 | Co-realization in one cryostat | 2 | Supported | none | Medium |
| F-02 | No degradation | 2 | Partially Supported | Minor | Medium |
| F-03 | Negligible cross-coupling | 2 | Supported | none | Medium |
| F-04 | Synchronous volt, ohm, ampere | 2 | Partially Supported | Major | Medium |
| F-05 | Route to integration | 1 | Supported | none | Medium |
| F-06 | Practical, scalable, transportable | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | L. K. Rodenbach et al., A unified realization of electrical quantities from the quantum International System of Units, Nature Electronics 8, 663-671 (2025) | full_text | confirmed |
| C-002 | S. Djordjevic, R. Behr and W. Poirier, A primary quantum current standard based on the Josephson and the quantum Hall effects, Nature Communications 16, 1447 (2025) | full_text | confirmed |
| C-003 | F. Hohls et al., Semiconductor quantized voltage source, Physical Review Letters 109, 056802 (2012) | full_text | confirmed |
| C-004 | R. Ribeiro-Palau et al., Quantum Hall resistance standard in graphene devices under relaxed experimental conditions, Nature Nanotechnology 10, 965-971 (2015) | full_text | confirmed |
| C-005 | D. K. Patel et al., A zero external magnetic field quantum standard of resistance at the 10-9 level, Nature Electronics 7, 1111-1116 (2024) | full_text | confirmed |
| C-006 | F. Delahaye and B. Jeckelmann, Revised technical guidelines for reliable dc measurements of the quantized Hall resistance, Metrologia 40, 217-223 (2003) | full_text | corrected |
| C-007 | Consultative Committee for Electricity and Magnetism, Task Group on Graphene Quantum Hall Resistance Standards, A. F. Rigosi et al., Companion guide to the revised technical guidelines for reliable dc measurements of the quantized Hall resistance for graphene-based devices, Metrologia 63, 039001 (2026) | abstract | confirmed |

## Appendix C: Limits of this review

- Cited works were read as arXiv versions, not as published.
- The technical guidelines [C-006] were read as a 2002 working draft; the graphene companion guide [C-007] only from its opening page, so its detailed recommendations were not checked.
- Most of the paper's references were not opened or record-checked.
- No raw data are available; values from figures were read at 300 dpi.
- The review found no other graphene-QHR plus PJVS single-cryostat system in one web search; that is not a priority check.
