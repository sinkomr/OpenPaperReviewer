# Review of "Rutile GeO2 Thin Films Grown by Pulsed-Laser Deposition on Differently Oriented Sapphire Substrates for Solar-Blind UV-C Photodetection"

| | |
|---|---|
| Paper | arXiv:2611.36331v1 (a published version, doi:10.1021/acsaelm.6c01987, exists and was not accessible) |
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

The paper grows rutile GeO2 by pulsed-laser deposition on r-, a- and m-plane sapphire and compares the films and metal-semiconductor-metal UV detectors made from them. The growth result and orientations are shown, the m-plane film has the narrowest rocking curve and smoothest surface, and its detector gives far more photocurrent than the other two. What is weaker is the quantitative and interpretive layer: phase purity does not exclude amorphous GeO2, the absolute responsivities come without any irradiance although the response is sublinear, the D* values do not follow from the paper's own formula, rejection of near-UV light is modest, and attributing the differences to substrate orientation rests on one film each. No finding is Critical; the most important reason for revision is that the device numbers cannot be checked or reproduced as reported.

**In plain language.** The authors made thin crystalline films of a promising material on three cuts of sapphire and built light sensors from them. One sensor responds much more strongly than the other two. The exact sensitivity figures are uncertain because the light intensity is not reported, and some table entries do not add up. It is not yet shown that the sapphire cut itself, rather than other differences between the three samples, causes the gap.

## 2. What the paper establishes

- Rutile films with (101) out-of-plane orientation on r- and a-plane and (002) on m-plane sapphire (A-02), with rocking widths 1.20°, 0.61° and 0.46° (A-03) and RMS roughness 6.90, 6.15 and 2.70 nm (A-05). Inclined columns on r-plane (A-06).
- An apparent absorption edge near 5.1 eV (C-01), consistent with a forbidden band-edge transition and first allowed transition near 5.04 eV (C-04, C-03).
- The m-plane device responds far more strongly than the other two (D-04), with a peak-to-280 nm ratio near 34 as measured (D-02), sublinear power dependence (D-09), slower response (E-02) and signs of gain (E-04, E-03).
- Done well: full responsivity spectra to 400 nm, power series with exponents, a defined active area with an overfilling spot, and combined XRD, Raman and electron microscopy. The paper itself states limits on the Raman strain reading, the XPS surface sensitivity and the PL-trap link.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Amorphous GeO2 is not excluded (A-01)

The main Raman band of amorphous GeO2 lies near 420 cm-1 [C-013], under the sapphire line near 417 cm-1 that dominates and is clipped in Fig. 4a,e,i. XRD θ-2θ cannot see an amorphous fraction. Prior PLD films on sapphire contained amorphous GeO2 [C-002] [C-003], and at 400 °C c-plane films were fully amorphous [C-003]; these were grown at 375 °C. No clear broad hump flanks the sapphire line, which argues against a large fraction but sets no limit. "Phase-pure" holds as "no second crystalline phase detected". A substrate-subtracted spectrum or a water-rinse test would settle it.

#### I-2: Responsivity reported without irradiance (D-01)

R = (Ion − Idark)/(Pλ S), but no Pλ is given, and with Iph ∝ P^0.71 the value depends on it (R ∝ P^-0.29). Reading the inset power as total spot power, the m-plane point at 5.1 µW gives about 1.96 A/W, the right order; but the same reading gives 16 and 3.3 mA/W for r and a against 5.8 and 1.8 mA/W stated. Reading it as power on the device gives values 10 to 30 times below those stated. The I-V curve (330 nA) and the on/off plateau (about 148 nA) also differ, which the paper attributes to incomplete saturation. "Of order 1 A/W near 220 nm at 5 V" is what stands.

#### I-3: "Solar-blind" and "extended selectivity" go beyond the spectra (E-01, E-07, E-08)

Rpeak/R280 is 9.2, 4.5 and 34.1; response continues to 400 nm. At 260 nm, near the stated gap, the devices keep about 10 to 37% of peak response. Half maximum lies at about 236-250 nm, so the main rise is above the gap, but no onset criterion is given, and nothing isolates an effect of the forbidden band-edge transition on device selectivity. The strong-absorption edge near 5.1 eV is shown; a device advantage from it is not.

#### I-4: Orientation as the controlling variable (E-09)

One film per substrate is compared; the number of growths and devices is not stated; thickness differs by 27% and dark conductance differs. Between r and a, the narrower rocking curve goes with the weaker detector. The data show that these three films differ greatly, not that orientation alone causes it. Repeat growths with several devices each would settle it.

## 4. Minor and cosmetic points

- D-05 (Contradicted): with the stated formula, R, S = 1.008e-3 cm2 and Idark, D* is 5.3e10 (r), 3.2e10 (a) and 3.3e12 (m) Jones, not 4.4e10, 7.4e10 and 4.6e12. Table 1 should be recomputed.
- C-02 (Contradicted): reference [13] predicts 4.44 eV, not 4.7-4.8 eV [C-001]; it quotes 4.64 eV (an earlier hybrid-functional calculation) and 4.68 eV (experiment). The figure recurs in the abstract and conclusions.
- F-01 (Contradicted): AlGaN and SiC UV photodiodes are sold commercially [C-012].
- D-06: the m-plane trace starts near 10 nA although the dark current is quoted as 750 pA; Iphoto/Idark of 50 and 95 (r, a) disagrees with about 140 and 190 from the I-V curves.
- D-07: m-plane rise and fall times come from a signal that neither saturates nor returns to baseline.
- D-08: the factor of two between I-V and transient currents is explained but not tested.
- D-03: "nearly three orders" holds for a-plane (890) better than r-plane (280); other panels give 30 to 200.
- C-05: 266 nm (4.66 eV) excitation is below the measured edge, so band-edge emission was not tested. C-06: brighter PL does not by itself show fewer losses.
- A-11: the c-plane failure may simply reflect the 375 °C growth temperature; prior c-plane films needed 500-600 °C [C-003].
- E-06: reference [43] reports cathodoluminescence and no correlation between an emission band and gain [C-005]. E-05: the 3.15 eV link is one co-occurrence.
- E-10: 1.6 A/W is below the cited diamond and AlGaN values (about 13 A/W) [C-008] [C-009].
- A-04: interface comparison is qualitative. A-07: STEM thicknesses read about 225, 200, 290 nm against 268, 267, 338 nm by ellipsometry.
- B-02: the Ge:O = 1:1.7 deficit is not shown to exceed XPS quantification error (reviewer judgement).
- F-02, F-03: prior PLD films included amorphous material; [9] also tested a quartz device with higher responsivity.
- Cannot Evaluate: A-09, A-10, D-10 (supplement), E-11 (sources not readable), F-06 (52.9 W/mK; [6] gives 51, cosmetic).
- Cosmetic, within A-08: the growth direction is the (101) plane normal, which is not the [101] direction in a tetragonal cell.

## 6. References

All 46 records match by DOI; corrections are registered on [10] and [19]. [13] supports the selection rules but not the quoted gap. [43] does not support the PL-gain analogy. [9], [21] support narrower statements than a reader might infer. [20] and the content of [37]-[40] could not be read. [22] and [29] support what they are cited for.

## 7. Methods

Orientation identification is sound; amorphous and in-plane checks are missing (Topic 1). Replication is not stated (Topic 2). Photodetector calibration and derived values are the weakest part (Topic 3), followed by temporal measurements (Topic 4). PL excitation is below the gap (Topic 5). Supplementary figures are not on arXiv and data are on request (Topic 6).

## 8. What would settle the open questions

Smallest set for the Major findings: (1) irradiance per wavelength, R against irradiance for all three devices, and a recomputed Table 1; (2) repeat growths with several devices per orientation; (3) substrate-subtracted Raman or a water-rinse test; (4) spectral response with dark waits and a solar-simulator test.

Further: PL above 5.2 eV; long-pulse transients; log-scale dark I-V; c-plane growth at 500-600 °C; phi scans.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: phase-pure r-GeO2 on r, a, m | established in part |
| A-02: (101) on r, a; (002) on m | established |
| A-03: narrowest rocking curve on m-plane, 0.46° | established |
| A-05: lowest roughness on m-plane, 2.70 nm | established |
| E-01: solar-blind UV-C response in all three | established in part |
| D-01: 1.60 A/W at 220 nm | established in part |
| D-02: Rpeak/R280 = 34.1 | established |
| D-04: m-plane device far better than the others | established |
| E-02: higher responsivity, slower response | established |
| E-03: defect-mediated gain suggested | established |
| C-01: absorption edge about 5.1 eV | established |
| E-07: blue-shifted photoconductive onset | established in part |
| E-08: selectivity extended into UV-C | established in part |
| E-09: orientation controls material and detector | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Phase purity on three substrates | 2 | Partially Supported | Major | Medium |
| A-02 | Out-of-plane orientations | 1 | Supported | none | High |
| A-03 | Narrowest rocking curve on m-plane | 1 | Supported | none | Medium |
| A-04 | Better interface on m-plane | 2 | Partially Supported | Minor | Low |
| A-05 | Lowest roughness on m-plane | 1 | Supported | none | Medium |
| A-06 | Inclined columns on r-plane | 1 | Supported | none | High |
| A-07 | Ellipsometry and STEM thickness agree | 1 | Partially Supported | Minor | Medium |
| A-08 | Atomic-resolution growth directions | 1 | Supported | none | Medium |
| A-09 | Temperature optimum | 1 | Cannot Evaluate | Minor | High |
| A-10 | No crystalline film on c-plane | 1 | Cannot Evaluate | Minor | High |
| A-11 | Why c-plane failed | 2 | Unsupported | Minor | Medium |
| B-01 | A1g shift on m-plane | 1 | Supported | none | Medium |
| B-02 | Oxygen-deficient surface from XPS | 1 | Unsupported | Minor | Medium |
| C-01 | Apparent optical gaps | 1 | Supported | none | Medium |
| C-02 | Predicted fundamental gap | 1 | Contradicted | Minor | High |
| C-03 | Strain cannot explain the offset | 2 | Supported | none | Medium |
| C-04 | Forbidden-transition reading of the edge | 2 | Supported | none | Medium |
| C-05 | Defect emission, no band-edge emission | 1 | Partially Supported | Minor | High |
| C-06 | Brighter PL as fewer losses | 2 | Unsupported | Minor | Medium |
| D-01 | Peak responsivity of the m-plane device | 2 | Partially Supported | Major | Medium |
| D-02 | Solar-blind rejection ratio 34.1 | 2 | Supported | none | Medium |
| D-03 | Three orders of magnitude above the other films | 2 | Partially Supported | Minor | High |
| D-04 | m-plane device outperforms the others | 2 | Supported | none | High |
| D-05 | D* and its trend | 2 | Contradicted | Minor | High |
| D-06 | Dark currents | 1 | Partially Supported | Minor | Medium |
| D-07 | Response times | 2 | Partially Supported | Minor | Medium |
| D-08 | Gap between I-V and transient currents | 2 | Unsupported | Minor | Medium |
| D-09 | Sublinear power dependence | 1 | Supported | none | Medium |
| D-10 | Stable cycling over 15 minutes | 1 | Cannot Evaluate | Minor | High |
| E-01 | All three are solar-blind UV-C detectors | 2 | Partially Supported | Major | High |
| E-02 | Higher responsivity comes with slower response | 1 | Supported | none | High |
| E-03 | Defect-mediated gain suggested | 2 | Supported | none | Medium |
| E-04 | EQE proves gain | 1 | Supported | none | Medium |
| E-05 | PL band linked to traps | 2 | Unsupported | Minor | Medium |
| E-06 | Precedent in amorphous gallium oxide | 1 | Unsupported | Minor | Medium |
| E-07 | Photoconductive onset blue-shifted | 2 | Partially Supported | Major | Medium |
| E-08 | Selectivity extended into UV-C | 2 | Partially Supported | Major | Medium |
| E-09 | Orientation controls material and detector | 2 | Partially Supported | Major | Medium |
| E-10 | Comparable to high-performance UWBG detectors | 2 | Partially Supported | Minor | Medium |
| E-11 | Rejection comparable to other oxides | 2 | Cannot Evaluate | Minor | High |
| F-01 | State of commercial detectors | 1 | Contradicted | Minor | High |
| F-02 | PLD gives phase-pure films on sapphire | 1 | Partially Supported | Minor | Medium |
| F-03 | Earlier 213 nm detector | 1 | Partially Supported | Minor | Medium |
| F-04 | Phase-pure detectors not yet studied systematically | 2 | Supported | none | Medium |
| F-05 | Predicted mobilities | 1 | Supported | none | High |
| F-06 | Thermal conductivity value | 1 | Cannot Evaluate | Cosmetic | Medium |
| F-07 | Anisotropic absorption in bulk crystals | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | K. A. Mengle, doi:10.1063/1.5111318 | full_text | confirmed |
| C-002 | G. Deng et al., doi:10.1063/5.0071918 | abstract | confirmed |
| C-003 | T. Suzuki et al., doi:10.1021/acsanm.5c01137 | abstract | confirmed |
| C-004 | C. Wei et al., doi:10.1038/s41598-025-86834-x | full_text | confirmed |
| C-005 | Y. Qin et al., doi:10.1002/advs.202101106 | full_text | confirmed |
| C-006 | Z. Galazka et al., doi:10.1002/pssb.202400326 | abstract | confirmed |
| C-007 | S. Chae et al., doi:10.1063/5.0011358 | full_text | confirmed |
| C-008 | C. Lin et al., doi:10.1364/OE.27.029962 | abstract | confirmed |
| C-009 | B. Choubey, doi:10.1109/TED.2025.3584324 | abstract | confirmed |
| C-010 | C. Langpoklakpam et al., doi:10.1002/adpr.202500008 | abstract | confirmed |
| C-011 | S. Chae et al., doi:10.1063/5.0056674 | full_text | confirmed |
| C-012 | F. Massabuau et al., arXiv:2608.07049 | full_text | confirmed |
| C-013 | A. Cornet et al., arXiv:2402.05326 | full_text | confirmed |
| C-014 | G. Deng et al., doi:10.1016/j.matlet.2022.132945 | metadata | unverified |
| C-015 | Y. Wang et al., doi:10.1016/j.matdes.2022.110917 | abstract | unverified |
| C-016 | Y. Wang et al., doi:10.1016/j.mtadv.2022.100324 | abstract | unverified |
| C-017 | S.-H. Yuan et al., doi:10.1109/LED.2017.2782693 | abstract | unverified |
| C-018 | X. Hou et al., doi:10.1088/1361-6463/abbb45 | abstract | unverified |

## Appendix C: Limits of this review

- Figs. S1-S7 were not available (not on arXiv; publisher returned HTTP 403). The published version was not read and may differ.
- [20] was not reached; [37]-[40] were read only as abstracts; [21], [22], [29], [44]-[46] only as abstracts.
- [4] and [36] were not opened. The photodetector-metrology standard applied here is the reviewer's judgement.
- [9] and [43] were read through a fetching sub-agent; their later parts reached the review as summaries.
- Values read from figures carry the stated reading uncertainties; no raw data were available.
