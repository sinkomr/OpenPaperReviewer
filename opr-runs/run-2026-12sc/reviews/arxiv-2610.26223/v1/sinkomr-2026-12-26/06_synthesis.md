# Review of "Sidewall Metrology Protocol for Superconducting Qubit Devices"

| | |
|---|---|
| Paper | arXiv:2610.26223v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper proposes a tilted-AFM protocol for qubit sidewalls with two descriptors, a lateral RMS roughness and a curvature-equivalent radius, and applies it to Al junctions, capacitor pads and resonators. The measurements exist and large roughness contrasts are clearly seen. The quantitative core does not yet hold: the probe-radius correction does not follow from the paper's own characterization data, the printed tilt projection is wrong, several quoted numbers disagree with the figures, and the stated repeatability and combined uncertainty do not follow from the plotted data and table. No finding is Critical: each headline claim survives in a narrower form, essentially as a draft protocol that still needs validation.

**In plain language.** The authors describe how to measure the roughness and shape of the edges of tiny metal structures used in quantum computers. The idea is useful and the pictures are informative. But some of the arithmetic and numbers do not match each other, so other laboratories could not yet rely on it to compare results.

## 2. What the paper establishes

- Descriptors and procedures were applied to junctions, pads, couplers and resonators (F-01); the gap in qubit-specific protocols is fair (A-01).
- The curvature-equivalent radius is explicitly defined (B-02).
- Sidewall shapes differ strongly between devices and features, and angle distributions can be broad and bimodal (D-04, D-05).
- Same-probe repeats scatter less than changes of probe (E-06).
- Good practice: explicit ISO Gaussian cutoffs, a record of which probe took each resonator point, a stated resolution floor, and stated AFM acceptance criteria.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The probe-radius correction and what rests on it (B-04, D-02, F-03)

The characterizer's protrusions are stated to be below 5 nm. The 93-line average gives image radii of 21.7 nm, which for dilation (image radius = probe + sample) means a probe of 16.7 to 21.7 nm. Single lines give 8.5 nm, which would mean a probe no blunter than 8.5 nm [C-006], unless those values are noise. The adopted 10.9 nm is half of 21.7 under an assumption that sample and probe are alike; its stated uncertainty (6.3 nm) reaches only the edge of either case (App. C.1, C.2, E; Figs. 7, 8). Rρ uses this value and a 21.8 nm floor, so its absolute values (35 to 151 nm) are not established, and no reference geometry validates either descriptor. Resolve with blind tip reconstruction or a calibrated characterizer, and Rρ plotted against radius, floor and λS.

#### I-2: Tilt projection (B-03)

Eq. (B1) is X = Z cos θ with θ measured from the substrate normal. For a vertical wall, geometry gives X = Z sin θ, as used in prior tilted-AFM work [C-007]; for a wall perpendicular to the AFM axis, Z/sin θ. At 50° the printed factor is low by 1.19 to 2.03 for walls between 50° and 90° to the substrate, and by more for shallower ones. If the software applied Eq. (B1), every lateral roughness is affected by that factor; the paper does not show which conversion was coded.

#### I-3: Repeatability and combined uncertainty (E-02, E-05)

App. G reports 4.1% as an upper limit for every source including probe change. Fig. 3h gives about 20% relative scatter on the two devices measured with two probes (9.3, 10.5, 6.9 nm; 8.7, 12.9, 12.1 nm), against 3-5% on two others. The one set matching App. G's count (devices 8, 10, 11, 12) gives about 10%; 4.1% resembles one probe's own repeats. The 15-30% combined uncertainty has no calculation; root-sum-square of Table II spans about 9% (mitigated) to 34% (upper ends, no particles) or 60% (with particles), and no plotted value carries it.

#### I-4: Conclusions go further than the demonstration (B-01, F-02, F-04)

The "refined" roughness is a specified, height-averaged Rq resting on the faulty projection; Rq of tilted-AFM sidewall profiles exists [C-007] and no gain is shown (B-01). Cross-laboratory comparison was not tested, and the text alone would not let another group reproduce the numbers (F-02). Sidewall position and angle methods are illustrated on two profiles without repeatability; the only average angles are the two profiles' medians (F-04).

## 4. Minor and cosmetic points

- Quoted Rq ranges disagree with Fig. 3: junctions 0.8-2.5 nm, not 2-5 nm; readout resonators about 4-13 nm, not about 20 nm; the two classes also use different λC (C-01).
- Eq. (1) gives a rate, not T1 (A-03).
- |E| ∝ 1/ρ is not a consequence of Gauss's law; a rounded right-angle edge scales more like ρ^(-1/3) (A-04).
- Ref. [11] reports a negligible edge-profile effect, opposite to the use made of it (A-02).
- Eq. (C4), App. C.4 and Sec. III.B have branch or sign errors (B-06); the −10.9 nm radius is the floor, not a measurement (B-08); the floor's effect is not quantified (B-07).
- λS is assigned oppositely in Sec. III.B and VI.C (B-11).
- Traceability of the correction is not shown (B-05); robustness of detection rests on two profiles (B-09); validity checks, particle influence and calibration show no data (B-10, E-03, E-04).
- The 30 nm pit value is not plotted (C-02); scatter values and error bars are unclear (C-03); device 8 agreement is only within wide line scatter (C-04).
- Devices 11 and 12 differ by 65%, not by a repeat-level amount (C-05).
- The outlying capacitor profile appears to be device 3, not 4 (D-01); Rρ error bars reach about ±20 nm, not 10 nm (D-03).
- Probe-to-probe 10-20% is asserted (E-01); the bias-as-method argument conflicts with correcting Rρ (E-07).
- Capacitor step heights of 300-400 nm on a 200 nm film are unexplained (an unlevelled-frame effect of 1/cos 50° could give about 310 nm); the device 6 electrode Rρ sits at 0 nm (D-02); six type-2 resonators are listed and five measured.
- Refs. [16]/[19] and [28]/[45] duplicate the same works.

## 6. References

[8], [12], [13], [42], [54] support their use ([8] in part, given Eq. (1)). [11] contradicts its use. [20] supports and also shows the correct projection. [16] could not be accessed and [63] was confirmed as a record only.

## 7. Methods

Sound: tilted scanning to reach the walls, stated acceptance criteria, ISO filtering, probe bookkeeping. Gaps: projection formula, tip-radius determination, common bandwidth, repeatability design and budget, data and code release (05_methods.md).

## 8. What would settle the open questions

No finding is Critical. In order of weight:

1. Release raw scans and the analysis code; state the projection actually used.
2. Determine tip radius by blind reconstruction or a calibrated characterizer; show Rρ against radius, floor and λS.
3. Recompute the quoted ranges and list per-device values with cutoffs.
4. Run a probe × site × repeat study and publish the propagated budget.
5. Validate on a reference structure or against FIB/TEM cross sections.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: protocols are lacking | established |
| B-01: refined lateral roughness descriptor | established in part |
| B-02: new curvature-equivalent radius | established |
| F-01: applied to device components | established |
| F-02: foundation for cross-laboratory comparison | established in part |
| F-03: consistent, meaningful measures | established in part |
| F-04: position and angle methods established | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | gap in standard protocols | 1 | Supported | none | Medium |
| A-02 | sidewall angle and coherence | 1 | Partially Supported | Minor | High |
| A-03 | Eq. (1) | 1 | Contradicted | Minor | High |
| A-04 | field versus curvature | 1 | Partially Supported | Minor | Medium |
| A-05 | penetration depth value | 1 | Supported | none | High |
| B-01 | refined lateral roughness | 2 | Partially Supported | Major | Medium |
| B-02 | new curvature radius | 2 | Supported | none | Low |
| B-03 | tilted-scan projection | 1 | Contradicted | Major | High |
| B-04 | effective probe radius | 2 | Unsupported | Major | High |
| B-05 | traceability of the correction | 2 | Unsupported | Minor | Medium |
| B-06 | curvature correction formulae | 1 | Partially Supported | Minor | High |
| B-07 | protrusion floor | 1 | Partially Supported | Minor | Medium |
| B-08 | reported minimum radius | 2 | Partially Supported | Minor | High |
| B-09 | robust sidewall detection | 2 | Unsupported | Minor | High |
| B-10 | validity checks | 1 | Cannot Evaluate | Minor | Medium |
| B-11 | cutoffs for Rρ | 1 | Contradicted | Minor | High |
| C-01 | lateral roughness ranges | 2 | Contradicted | Minor | High |
| C-02 | pit at 30 nm | 1 | Unsupported | Minor | High |
| C-03 | profile-to-profile scatter | 1 | Partially Supported | Minor | Medium |
| C-04 | device 8 agreement | 2 | Partially Supported | Minor | High |
| C-05 | devices 11 and 12 | 1 | Contradicted | Minor | High |
| D-01 | the differing profile | 1 | Contradicted | Minor | Medium |
| D-02 | Rρ ranges | 2 | Partially Supported | Major | Medium |
| D-03 | Rρ scatter | 1 | Contradicted | Minor | Medium |
| D-04 | angle distributions | 1 | Supported | none | Medium |
| D-05 | variety of shapes | 1 | Supported | none | Medium |
| E-01 | probe-to-probe uncertainty | 2 | Unsupported | Minor | Medium |
| E-02 | residual variation 4.1% | 2 | Contradicted | Major | High |
| E-03 | particle influence | 1 | Cannot Evaluate | Minor | Medium |
| E-04 | calibration below 3% | 1 | Cannot Evaluate | Minor | Medium |
| E-05 | combined uncertainty | 2 | Unsupported | Major | High |
| E-06 | same-probe precision | 1 | Supported | none | Medium |
| E-07 | bias as part of method | 1 | Partially Supported | Minor | Medium |
| F-01 | applied to device components | 1 | Supported | none | High |
| F-02 | cross-laboratory foundation | 2 | Partially Supported | Major | Medium |
| F-03 | consistent and meaningful measures | 2 | Partially Supported | Major | Medium |
| F-04 | position and average angle | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Martinis 2022 [8] | full_text | confirmed |
| C-002 | Quintana et al. 2014 [11] | full_text | confirmed |
| C-003 | Kim et al. 2025 [12] | full_text | confirmed |
| C-004 | Murthy et al. 2025 [13] | full_text | confirmed |
| C-005 | López-Núñez et al. 2025 [42] | full_text | confirmed |
| C-006 | Villarrubia 1997 [54] | full_text | confirmed |
| C-007 | Yoo et al. 2022 [20] | full_text | confirmed |
| C-008 | Kizu et al. 2020 [16] | none | unverified |
| C-009 | Liu et al. 2008 [63] | metadata | unverified |

## Appendix C: Limits of this review

- [16] could not be opened (publisher host refused; no arXiv copy); [63] only as a record; [62] is a product sheet that was not available. No finding rests on them.
- Several sources were read as arXiv versions, including [11] on which A-02 rests.
- Raw data and code were not available. Plot values were read from rendered figures with the stated reading uncertainties.
- The wedge-field scaling in A-04 is textbook recall, not checked against an opened source.
- Core checklist benchmark sources were not re-opened.
