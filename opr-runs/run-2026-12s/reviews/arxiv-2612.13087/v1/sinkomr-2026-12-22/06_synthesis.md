# Review of "Octupole-driven anomalous Nernst terahertz emission from antiferromagnetic Mn3Ga films"

| | |
|---|---|
| Paper | arXiv:2612.13087v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports THz emission from one 30 nm Mn3Ga film with its kagome planes normal to the substrate, and attributes it to an anomalous Nernst current controlled by the magnetic octupole. The emission, its pump-polarization independence, its hysteretic and linear field dependences, its angular patterns and its survival to 300 K are shown. The attribution is established only in part. The main reason: the zero-field angle dependence is shifted by about 30° (Ey) and 20° (Ex) from what the paper's own Eq. (1) requires, which Eq. (1) alone does not explain; a likely cause is the crystal-locked signal the paper reports but leaves out of the zero-field analysis. Also, sample flipping does not separate a bulk Nernst current from demagnetization radiation.

**In plain language.** Laser pulses make this thin magnetic film give off terahertz waves, and a magnetic field can set and reset them. The paper says the waves directly show the direction of a hidden magnetic order. The data support reading its sign in one orientation, but part of the signal seems to follow the crystal instead of the magnetic order. Some other explanations have not been tested.

## 2. What the paper establishes

- Terahertz emission from a single film, well above the substrate reference (B-01, A-06).
- Independence of pump polarization, which removes polarization-driven photocurrents as the main source (B-02).
- Reversal with field, unchanged polarity on flipping, and no cap-layer spin Hall source (B-03, B-04).
- A hysteretic easy-plane response with about 34% remanence and 0.4 T coercive field, and a linear, hysteresis-free hard-axis response (C-01, C-03). The zero-field Ey signal at φ = 0 is magnetic (B-06).
- A field-independent, orientation-dependent even component, separated cleanly by odd/even analysis (C-06).
- 360° patterns at 0 T and 180° patterns at 7 T (D-01, D-02). The 7 T shapes match a field-flipped order well.
- A field-set pulse at 300 K (E-01).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The zero-field angular data are not described by the octupole term alone (D-03, D-05, E-06)

Calculation from the points of Fig. 3 (vector coordinates in the PDF). Eq. (1), with K in the kagome plane, allows current only along the in-plane c axis, so Ey must peak at φ = 0° or 180° and Ex at 90° or 270°. The 0 T fits peak at 212° and 110° (±1–2° statistical), shifts of 32° and 20°. The 7 T shapes put φ = 0 within 2°, so the angle scale is not the cause. A current fixed to the crystal along the kagome plane, 0.35–0.6 of the magnetic term, describes the shifts (at 0 T by construction). At 7 T it has the same sign and lowers the Ey rms residual from 0.39 to 0.25, but its size there matches the 0 T value only in Ex and is half of it in Ey. The paper reports such a component (Eeven) but does not include it at 0 T. Hypothesis: the shift comes from a non-magnetic current; this would be falsified if it reversed with the remanent state. Sign readout through Ey at φ = 0 is unaffected; "tracks the in-plane octupole orientation" at zero field is not established. E-06 also carries the limit of I-2.

Resolution: repeat Fig. 3a after opposite poling.

#### I-2: Demagnetization and a moment locked to the octupole are not excluded (B-07, B-08, D-04)

Flipping the sample keeps the sign of a demagnetization (magnetic-dipole) signal as well as that of a thick-film Nernst current [C-001, the paper's ref. 35], so the stated symmetries do not separate them. The weak moment moves with K, so rotating the sample excludes only a field-following magnetization; the transport literature the paper cites argues against a moment-driven current, not against demagnetization radiation. The paper asserts that demagnetization radiation is negligible without this film's moment or an estimate; a cited work reports ferromagnetic-like behaviour in Mn-rich Mn3−xGa at low temperature [C-011]. An order-of-magnitude estimate with assumed inputs (B-07) favours a Nernst current as the larger term, so the attribution may well be right; it has not been shown.

Resolution: reverse the pump direction with the sample fixed; measure M(B) at 10 K.

#### I-3: The canting origin of the linear hard-axis signal is not separated from other linear terms (C-04)

The ordinary Nernst effect and a field-induced moment also give a field-odd, linear signal without remanence. The paper excludes the ordinary Nernst effect only for the zero-field signal. Canting-induced chirality is a reasonable candidate, shown in dc transport for Mn3Sn [C-010].

Resolution: compare with the film's ordinary Nernst coefficient, or vary it.

## 4. Minor and cosmetic points

- The helical-phase statement on Mn3Sn depends on composition (A-01) [C-004].
- Low-temperature octupolar order is not shown for this composition (A-02).
- Ref. [22] reports two mechanisms, not only demagnetization (A-03) [C-002].
- Field independence of the bare-substrate background is not shown (A-05).
- The film is 1.4 times a penetration depth quoted for Mn3Sn (B-05) [C-009].
- Pinned domains, slower canting dynamics, the origin of Eeven, the cause of the temperature decline and of the 190 K kink are proposed without tests (C-02, C-05, C-07, E-04, E-05).
- The hard-axis 16% retention includes the non-magnetic even part (E-02).
- Cosmetic: the Fig. 3b reference curve labelled cos 2φ is drawn as −sin 2φ (noted under D-02).

## 6. References

Refs. [24] and [32] support their use. Refs. [22], [25], [27], [28], [29], [35], [37], [40] and [43] support their use in part; see 04_references. The most consequential: ref. [35] itself shows why flipping alone does not isolate the Nernst term. Refs. [23], [38], [39], [41] and [42] were not opened.

## 7. Methods

Odd/even decomposition and the 7 T angular analysis are sound. Gaps: no pump-direction reversal, no magnetometry or transport on the film, no ordinary-Nernst bound, a single field sign for temperature data, no stated time point for angular amplitudes, no error bars, one film, data on request only.

## 8. What would settle the open questions

1. 0 T azimuthal scan after opposite poling (I-1).
2. Pump from both directions with the sample fixed (I-2).
3. M(B, T) and Hall/Nernst data of the same film (I-2, I-3, A-02).
4. ±B at each temperature; temperature-dependent XRD.
5. Deposited waveforms and a second film.

No finding is Critical.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: THz emission from single-layer film | established |
| B-02: independent of pump polarization | established |
| B-08: symmetries identify bulk Nernst current | established in part |
| C-01: easy-plane hysteresis and remanence | established |
| C-03: linear hard-axis response | established |
| C-04: linear response via spin canting | established in part |
| D-04: octupole rather than net magnetization | established in part |
| D-05: vector tracks octupole, zero-field readout | established in part |
| E-01: persists to 300 K under field | established |
| E-06: thermomagnetic generation and readout | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | True of some Mn3Sn crystals; composition dependence omitted. | 1 | Partially Supported | Minor | High |
| A-02 | Shown for some samples; not for this composition, where a cited work reports otherwise. | 1 | Partially Supported | Minor | Medium |
| A-03 | Ref. [22] reports two mechanisms, only one of which is named. | 1 | Partially Supported | Minor | Medium |
| A-04 | Peak positions fit the stated phase and orientation. | 1 | Supported | none | Medium |
| A-05 | Weak background shown; field independence not shown for the bare substrate. | 1 | Partially Supported | Minor | High |
| A-06 | The echo is visibly smaller with the film. | 1 | Supported | none | High |
| A-07 | Consistent with the detector used. | 1 | Supported | none | Medium |
| B-01 | Emission is clearly seen from the film and not from the substrate. | 2 | Supported | none | High |
| B-02 | The main pulse does not depend on pump polarization. | 1 | Supported | none | High |
| B-03 | Both symmetries are visible in the traces. | 1 | Supported | none | High |
| B-04 | Polarity kept on flipping excludes a cap-layer spin Hall source. | 1 | Supported | none | High |
| B-05 | Thickness only modestly exceeds a depth quoted for a different compound. | 2 | Partially Supported | Minor | Medium |
| B-06 | The hysteretic remanent Ey signal is magnetic. | 1 | Supported | none | High |
| B-07 | Smallness is asserted; neither the moment nor a separating test is given. | 2 | Unsupported | Major | Medium |
| B-08 | A bulk, field-odd current is plausible, but the tests do not exclude demagnetization radiation. | 2 | Partially Supported | Major | Medium |
| C-01 | The loop and remanence are plainly in the data. | 2 | Supported | none | High |
| C-02 | The rise is real; its two stated causes are not tested. | 1 | Unsupported | Minor | Medium |
| C-03 | Linearity without hysteresis is clear. | 2 | Supported | none | High |
| C-04 | Linear response shown; canting origin not separated from ordinary Nernst or induced moment. | 2 | Partially Supported | Major | Medium |
| C-05 | A lobe position does not measure dynamics. | 2 | Unsupported | Minor | Medium |
| C-06 | Data and symmetry argument agree. | 1 | Supported | none | High |
| C-07 | A hedged explanation with no orientation or distortion data. | 2 | Unsupported | Minor | Medium |
| D-01 | The periodicity and near-quadrature are in the data. | 2 | Supported | none | High |
| D-02 | The 180° pattern is clear and consistent with flipping. | 2 | Supported | none | High |
| D-03 | The 0 T phases depart from Eq. (1) by 32° and 20°; the paper does not account for this. | 2 | Partially Supported | Major | High |
| D-04 | Excludes a field-following magnetization, not the anisotropy-locked weak moment. | 2 | Partially Supported | Major | Medium |
| D-05 | Sign readout at φ = 0 stands; vector tracking at zero field is contaminated by a crystal-locked signal. | 2 | Partially Supported | Major | High |
| E-01 | A field-set pulse is visible at 300 K. | 1 | Supported | none | High |
| E-02 | Correct for raw amplitude; the hard-axis value mixes in the non-magnetic part. | 1 | Partially Supported | Minor | High |
| E-03 | Matches what the cited work reports. | 1 | Supported | none | High |
| E-04 | Proposed cause of the decline is not measured or modelled. | 2 | Unsupported | Minor | Medium |
| E-05 | Temperature of the kink is not matched by data on this film. | 2 | Unsupported | Minor | Medium |
| E-06 | Emission and sign readout shown; mechanism and vector readout need the missing tests. | 2 | Partially Supported | Major | Medium |
| E-07 | No earlier demonstration was found. | 2 | Supported | none | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Feng et al. 2023 [35] | full_text | confirmed |
| C-002 | Zhou et al. 2019 [22] | abstract | confirmed |
| C-003 | Hamara et al. 2023 [24] | full_text | confirmed |
| C-004 | Sung et al. 2018 [25] | full_text | confirmed |
| C-005 | Liu et al. 2017 [27] | full_text | confirmed |
| C-006 | Song et al. 2024 [28] | full_text | corrected |
| C-007 | Raju et al. 2024 [29] | full_text | confirmed |
| C-008 | Wang et al. 2026 [32] | full_text | confirmed |
| C-009 | Matsuda et al. 2023 [37] | full_text | confirmed |
| C-010 | Li et al., Mn3Sn field-linear Hall [40] | full_text | confirmed |
| C-011 | Song et al. 2026 [43] | full_text | confirmed |

## Appendix C: Limits of this review

- Several sources were read as arXiv or accepted-manuscript versions, not versions of record; [22] by abstract only.
- Refs. [23], [41], [42] and other background references were not opened.
- The anomalous Nernst coefficient used in the B-07 estimate is recalled, not verified.
- Background references of the paper (among them [38] and [39], cited for the smallness of demagnetization radiation) were not opened; no finding rests on their content.
- Figure values are digitised from the PDF; no raw data were available.
- No supplementary material exists for this version.
