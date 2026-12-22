# Review of "Interfacial Orbital Rashba Edelstein Effect Identified in CoO/Cu/Pt Trilayers"

| | |
|---|---|
| Paper | arXiv:2610.34292, version v1 (25 October 2026) |
| Notices on the paper | none found on the arXiv page |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Opus 5.6 (claude-opus-5-6); effort: medium |
| Tool | Claude Code 2.1.354 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper measures the transverse magnetoresistance of epitaxial CoO/Cu/Pt films in a rotating 11 T field. It concludes that the CoO/Cu interface generates a large orbital current through the orbital Rashba–Edelstein effect. The observations hold: as little as 1 nm of Cu between CoO and Pt reverses the sign of the signal tied to the Néel vector and makes it far larger, and no oxidised Cu is detected. This shows that a deliberately oxidised Cu surface is not needed for the effect. The assignment to one interface and one mechanism is not established. The most important reason is that every Cu sample contains Pt and a Cu/Pt interface, and no control removes any source other than an oxidised surface. In addition, the sinusoidal component, whose sign inversion the paper features and which is the larger one at 6 and 25 nm, is described in the authors' own earlier work as a non-magnetic artefact of the Cu layer.

**In plain language.** Electrons in some materials can carry a kind of rotational motion that could be used to control magnets. The authors put a thin copper layer between a magnetic oxide and platinum and saw the electrical signal from the magnet flip and grow. They argue that the flip proves the rotation is created exactly where copper touches the oxide. The flip is real, but the platinum and the copper itself were present in every sample and could also play a part, so the exact origin is still open.

## 2. What the paper establishes

- **The signal changes sign with Cu.** The sinusoidal part goes from a maximum to a minimum at 45° between 0 and 6 nm Cu, through zero near 3 nm (B-04, B-05). The hysteretic part, which follows the Néel vector, reverses between 0 and 1 nm and stays reversed in all seven Cu samples (B-06). All eight raw traces are shown, with noise far below the signals.
- **A 3 nm Cu layer isolates the Néel-vector signal.** The unrelated background cancels to a few per cent (C-07).
- **The films are of good quality.** CoO grows coherently on MgO, the Cu is epitaxial with misfit dislocations at the expected 1.3 nm period (recomputed: 1.28 nm), and no Cu oxide is seen at CoO/Cu within a resolution of about 1.5 nm (A-01 to A-04).
- **Oxidised Cu is not needed.** At 6 nm the normalized hysteretic amplitude (0.258%) equals that of the earlier air-oxidised CoO/Cu* film (0.25% at 200 K) [C-001].
- **Prior work is described fairly** on the spin-flop field, the CoO/Pt reference, the background signal, the need for oxygen and the earlier oxidised devices (B-01, B-02, B-03, D-07, E-05).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The source is inferred by incomplete elimination (D-03, D-04, D-05, D-06)

The paper attributes the orbital current “solely” to the CoO/Cu interface because the Cu is capped and no oxide is found at Cu/Pt (p. 10). That excludes an oxidised Cu surface. It does not exclude orbital or spin current from Pt, from the Cu/Pt interface, or from the Cu volume, which are present in every Cu sample. The stated cause, interfacial Cu–O bonds, is not measured: EELS is used for composition only. The one theory cited [22] models a free oxygen monolayer on Cu(111), and contains no CoO. It does suggest that oxygen matters more than Cu oxide, which makes the proposal plausible, but it is not a prediction for this interface [C-003]. The earlier paper [21] placed the source at the oxidised Cu surface [C-001]; the equal amplitude found here calls that into question. The introduction (p. 4) says only that either interface was possible. A capped sample without Pt, and one with a non-oxide spacer at CoO/Cu, would settle the matter.

#### I-2: Two signals are separated, but not into spin and orbital parts (C-03, D-01, D-02)

The analysis splits each trace into a sinusoidal and a hysteretic part. The paper reads the growth of both as orbital magnetoresistance. In the preprint of [21] the sinusoidal part “likely arises as an artifact due to MR contributions from the Cu layer and is not of magnetic origin” [C-001]. At 6 nm it is 2.8 times the hysteretic part. Ordinary magnetoresistance of Cu is a natural candidate. In the preprint's Fig. S6 the part grows with field as about H^1.8, close to the quadratic form expected, although its text says linearly. Scaled as 1/ρ² with the resistivities the figures imply, the ordinary effect gives −0.2, −7.1 and −6.7 (×10⁻³) at 4, 6 and 25 nm, normalized to the 6 nm point, against −0.27, −7.13 and −5.27 in Fig. 3. This is a consistency estimate, not proof. A film without CoO, the control that ref. [30] calls crucial for Pt [C-005], is missing. For the hysteretic part the orbital reading is reasonable. No spin or orbital amplitude is given at any thickness.

#### I-3: The thickness trend does not show what is claimed (C-02, C-06)

Fig. 3 plots a ratio, ΔR_xy/R̄_xx, without giving R̄_xx. The measured hysteretic change in Fig. S1 falls from 36 to 13 mΩ between 4 and 6 nm, while the ratio rises from 1.0 to 2.58 (×10⁻³). This requires R̄_xx to fall 7.1-fold, where the paper's model gives 1.9-fold. The 5 nm sample, measured in Fig. S1(f), is missing from Fig. 3 without comment. The paper explains the trend by the share of current in Cu. That fits the hysteretic part up to 4 nm, where the two grow together to within about 30%, but the share rises by only 6% from 4 to 6 nm. Beyond 6 nm, extra Cu should dilute the signal of an interface source by a factor of about 4 to 9; the data fall by 1.4. Ref. [16] reported such a decrease in a related system [C-004]. The estimate assumes local transport, which is approximate for these thin films. A table of measured resistances and samples between 6 and 25 nm would resolve this.

#### I-4: The significance claims go beyond the tests made (E-01, E-02, E-03)

“Reproducible and stable … at ambient conditions”: no repeat device, ageing test or room-temperature measurement is reported; the data are at 200 K. “Does not require relativistic spin–orbit coupling”: all devices contain Pt, and the evidence for this comes from the earlier Pt-free work [C-001]. “Efficient sources”: no generation efficiency is extracted, and the earlier work credits the response of CoO for much of the signal size.

## 4. Minor and cosmetic points

- A-05, A-06: chemistry is shown for one lamella and reflectometry for two of eight films. Fig. S2(b) has a small Cu signal on the outer side of the Pt that the text does not mention.
- B-07: the hysteretic signal grows with Cu thickness only after division by R̄_xx; the plotted change falls from 68 mΩ at 1 nm to 2.4 mΩ at 25 nm.
- B-08: the abstract reports longitudinal changes, but no longitudinal data are shown.
- C-01: the amplitude ratio matches the earlier data to about 40%, not “closely”.
- C-04: the 82% and 94% current shares are model values, not tested on the trilayers.
- C-05: the “measured” Cu resistivities, 4.9 and 50.4 (×10⁻⁸ Ωm), have the same digits as sheet resistances in Ω/sq in the earlier preprint; the units should be checked.
- E-04: no cap other than Pt was tried.
- Cosmetic: the last panel of Fig. S1 is labelled “d” instead of “h”; “Cupper” in Fig. S2.
- There is no data availability statement.

## 6. References

- [21] supports the hysteretic signal as orbital magnetoresistance, but assigns the sinusoidal part to the Cu metal. Read as the preprint; only the abstract of the Science version was read.
- [22] supports the sentence on p. 10 only in part: it treats oxygen on a free Cu(111) surface, not CoO/Cu. It supports the one on p. 9.
- [16] and [30] support their uses, and each contains a test that the present paper lacks.
- [36]: only the abstract could be read. It suggests earlier evidence for an orbital source at the Cu/CoO side, which the paper does not discuss.
- [17] was not read.

## 7. Methods

Acquisition is sound: both rotation directions, current reversal, 100 averages and all raw traces shown. Structural work is sound for the films examined. The gaps are the undescribed extraction of amplitudes, the unreported R̄_xx, a current model that is not checked on the trilayers, and the missing controls without CoO and without Pt.

## 8. What would settle the open questions

1. CoO/Cu with a light, non-oxide cap in place of Pt (D-03, D-04, E-02, E-04).
2. The same stack with a thin non-oxide spacer at the CoO/Cu interface (D-03).
3. MgO/Cu(t)/Pt without CoO, and the field dependence of both components (C-03, D-01, D-02).
4. Measured R̄_xx for every sample, the 5 nm point, and samples between 6 and 25 nm, fitted with interface and bulk source models (C-02, C-06).
5. Several devices per thickness, and repeats after storage at room temperature (E-01).
6. Edge fine structure at CoO/Cu and a calculation for CoO(001)/Cu(001) (D-05, D-06).

There are no Critical findings; items 1 and 3 are the smallest set that would resolve the main ones.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-04: the sinusoidal signal changes sign with Cu thickness | established |
| B-06: the hysteretic signal reverses sign with thin Cu | established |
| D-01: spin and orbital contributions disentangled | established in part |
| D-02: the signal is dominated by orbital magnetoresistance | established in part |
| D-03: orbital current originates at the CoO/Cu interface through Cu–O bonds | established in part |
| E-01: reproducible and stable generation at ambient conditions | established in part |
| E-02: platform that needs no spin–orbit coupling | established in part |
| E-03: Cu–oxide interfaces are efficient sources | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Interface roughness | 1 | Supported | none | Medium |
| A-02 | Epitaxial CoO on MgO | 1 | Supported | none | High |
| A-03 | Misfit dislocations | 1 | Supported | none | High |
| A-04 | No oxidised Cu at CoO/Cu | 2 | Supported | none | High |
| A-05 | Pt cap prevents oxidation | 2 | Partially Supported | Minor | Medium |
| A-06 | Samples comparable | 2 | Partially Supported | Minor | Medium |
| B-01 | 11 T exceeds spin-flop field | 1 | Supported | none | High |
| B-02 | Hysteresis in the CoO/Pt reference | 1 | Supported | none | High |
| B-03 | Sinusoidal background is not from the Néel vector | 2 | Supported | none | High |
| B-04 | Sign change of the sinusoid | 2 | Supported | none | High |
| B-05 | Monotonic evolution to 6 nm | 2 | Supported | none | High |
| B-06 | Hysteretic signal reverses sign | 2 | Supported | none | High |
| B-07 | Hysteretic signal grows with Cu | 2 | Partially Supported | Minor | High |
| B-08 | Longitudinal changes | 2 | Partially Supported | Minor | High |
| C-01 | Match to earlier CoO/Cu* data | 2 | Partially Supported | Minor | Medium |
| C-02 | Both amplitudes rise to 6 nm | 2 | Partially Supported | Major | Medium |
| C-03 | Trend shows orbital coupling | 3 | Partially Supported | Major | Medium |
| C-04 | Current fractions | 1 | Partially Supported | Minor | Medium |
| C-05 | Model agrees with measured resistivity | 1 | Partially Supported | Minor | Medium |
| C-06 | Saturation reflects current in Cu | 2 | Unsupported | Major | Medium |
| C-07 | Sinusoid can be cancelled | 2 | Supported | none | High |
| D-01 | Spin and orbital parts disentangled | 3 | Partially Supported | Major | High |
| D-02 | Signal dominated by OMR | 3 | Partially Supported | Major | High |
| D-03 | Source is the CoO/Cu interface | 3 | Partially Supported | Major | Medium |
| D-04 | Attributed solely to this interface | 3 | Unsupported | Major | High |
| D-05 | Interfacial Cu–O bonds | 2 | Unsupported | Major | High |
| D-06 | Agreement with theory | 2 | Partially Supported | Major | High |
| D-07 | Pure Cu is not a source | 1 | Supported | none | Medium |
| E-01 | Reproducible and stable | 2 | Partially Supported | Major | High |
| E-02 | Platform without spin–orbit coupling | 3 | Partially Supported | Major | High |
| E-03 | Efficient source | 2 | Partially Supported | Major | Medium |
| E-04 | Any cap will do | 2 | Unsupported | Minor | High |
| E-05 | Earlier bilayers relied on oxidation | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | C. Schmitt et al., Giant orbital magnetoresistance in the antiferromagnet CoO driven by dynamic orbital angular momentum interaction, arXiv:2603.06425 (2026), preprint of ref. [21] | full_text | confirmed |
| C-002 | C. Schmitt et al., Orbital magnetoresistance in the antiferromagnet CoO driven by dynamic orbital angular momentum, Science 393, 76 (2026), ref. [21] | abstract | confirmed |
| C-003 | D. Go et al., Orbital Rashba effect in a surface-oxidized Cu film, Phys. Rev. B 103, L121113 (2021), ref. [22] | full_text | corrected |
| C-004 | S. Ding et al., Observation of the Orbital Rashba-Edelstein Magnetoresistance, Phys. Rev. Lett. 128, 067201 (2022), ref. [16] | full_text | confirmed |
| C-005 | L. Baldrati et al., Full angular dependence of the spin Hall and ordinary magnetoresistance in epitaxial antiferromagnetic NiO(001)/Pt thin films, Phys. Rev. B 98, 024422 (2018), ref. [30] | full_text | confirmed |
| C-006 | S. Ding et al., Generation, transmission, and conversion of orbital torque by an antiferromagnetic insulator, Nat. Commun. 16, 9239 (2025), ref. [36] | abstract | confirmed |
| C-007 | S. Sailler et al., Competing Ordinary and Hanle Magnetoresistance in Pt and Ti Thin Films, arXiv:2409.17967 (2024) | abstract | confirmed |

## Appendix C: Limits of this review

- Values were read from figures; reading uncertainties are given in `00_extraction.md`. The implied resistances combine two figures and assume that Fig. 3 plots the full gap between branches, as in the authors' earlier work. The 4-to-6 nm ratio does not depend on this.
- Ref. [21] was read as its preprint, which may differ from the Science article. Ref. [36] was read as an abstract only. Ref. [17] and the correction to ref. [29] were not read.
- The size of ordinary magnetoresistance in Cu at 200 K and 11 T was estimated for its thickness scaling only and was not checked against published Cu data.
- The bibliographic records of refs. [24], [34] and [37] were not checked.
- No raw data were available.
