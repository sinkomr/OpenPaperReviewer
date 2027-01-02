# Review of "Defect Engineering for Stabilizing Magnetic and Topological Properties in Mn(Bi1-xSbx)2Te4"

| | |
|---|---|
| Paper | arXiv:2512.21680, v1 |
| Notices on the paper | none found (arXiv listing, publisher article page, Crossref) |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

Several findings use the Supplementary Information and Source Data of the published version (Nature Communications, doi:10.1038/s41467-025-67774-6) [C-001], which may differ from what accompanied v1.

## 1. Summary

The paper reports DFT of antisite defects, a modified chemical vapor transport growth of Mn(Bi1-xSbx)2Te4, and magnetization, ARPES and transport on the crystals. The growth works: near-stoichiometric crystals with well-developed antiferromagnetic order, defect levels at the low end of published values, charge neutrality near x = 0.20 and a Hall anomaly of opposite sign on the two sides of it. Several stronger statements do not hold as written. The record mobility divides a Hall coefficient of the ferromagnetic state by the resistivity of the antiferromagnetic state (a convention also used in earlier work); the hole-pocket ellipsoid is longer than the Brillouin zone; a measured sample near neutrality that breaks the AHE trend is not plotted; and the link from fewer defects to preserved topology is not tested. The most important reason for caution is that the evidence for the topological conclusions is consistent with a type-II Weyl state known from earlier work but does not independently establish it.

**In plain language.** The researchers grew better-ordered crystals of a magnetic material expected to host unusual electrons. The crystals look good, but the claim to be better than all earlier crystals is overstated in places. The evidence that the improvement preserves the special electronic state is indirect.

## 2. What the paper establishes

- Growth and composition: near-stoichiometric crystals with nearly unchanged c (B-02, B-03); the cited work does report more defects for ordinary vapor transport with Sb (B-04).
- Magnetism over nine compositions: AFM order (C-01), critical fields falling with Sb (C-02).
- Electronic structure: ARPES and Hall data agree on an n-to-p transition, neutral near x = 0.20, lower than in earlier self-flux crystals (D-01, D-02, D-03); mobility rises towards neutrality (D-08), and a two-band fit in one magnetic state gives 1833 cm²/Vs, above the earlier bulk values the paper lists.
- Oscillations in the ferromagnetic state (E-01), a light mass of about 0.06-0.07 m0 in one sample (E-04), and an AHE of opposite sign for electrons and holes (E-05), in line with earlier work [C-005].
- Calculations: antisites weaken interlayer AFM coupling (A-02); Sb moves the Weyl points towards Γ (A-03).
- Method done well: an STM defect count at x = 0.20 agrees with the magnetization estimate, and source data are published with the journal version.

## 3. Main problems

### 3.1 Critical

None. Each headline claim survives in a narrower form.

### 3.2 Major

#### I-1: Mobility, density and "record" (D-06, D-07)
The 2519 cm²/Vs point of Fig. 6d is at x ≈ 0.213 with n = 1.6×10^18 cm^-3, not in the sample with the lowest density (6-7×10^17, mobility about 1000-1400) [C-001]. The formula μ = R_H(FM)/ρxx(0) combines two magnetic states. For the similar x = 0.21 sample of Fig. 6b it gives 2220 cm²/Vs, and about 950 with ρxx at 10 T; the latter includes ordinary magnetoresistance, so it measures the sensitivity, not the true value (calculation from [C-001]; the record sample's ρxx(B) is not shown). In the paper's favour, ref. 8 uses the same formula [C-006], and a one-state two-band fit gives 1833, above the listed bulk values. "Highest reported to date" is broader than the bulk comparison: a cited work reports 2500 for a MnBi2Te4 thin-flake device [C-002]. Resolution: ρxx(B) and ρyx(B) for the record sample, analysed in one magnetic state.

#### I-2: The AHE trend near neutrality (E-06)
The published source data contain a ninth AHE sample, n = −2.1×10^18 cm^-3, that Fig. 7e-g do not show. Its ρAHE at 10 T is −0.09 mΩ·cm, against −0.67 at −3.2×10^18 and +0.73 at +1.6×10^18 [C-001]. |ΘAHE| therefore does not simply rise as neutrality is approached. The paper limits its statement to "a moderate doping range", and an AHE that changes sign must weaken near the crossing, but this sample lies inside the plotted range and no limit or exclusion rule is given. Resolution: plot all samples and state any exclusion rule.

#### I-3: What the data say about Weyl topology (E-03, E-07, E-08)
The hole fit (ka = kb = 0.107 kc) implies kc ≈ 0.3-0.4 Å^-1 at the measured hole densities, beyond the zone boundary near 0.23 Å^-1; the hole oscillation frequencies show no density trend. A sign change of the total AHE is not by itself a test of tilt [C-003] [C-004]. The type-II identification rests mainly on earlier work [C-005] [C-006], with which the present data are consistent.

#### I-4: Defects and preserved topology (A-01, F-01, F-02, D-04)
The trivial-insulator result comes from one ordered cell per density and bands on a path, without an invariant. Taken at face value, its trivial case (6.25 % / 12.5 %) is close to the levels of the paper's near-neutrality crystals (about 5 % / 10-12 %), with nothing calculated between 0 and that. No measurement compares topology across defect levels, and the neutrality shift is not isolated from growth chemistry or iodine.

#### I-5: Comparison with earlier crystals (B-01, C-03, C-06)
At x = 0 and x = 0.26 the best earlier crystals match the OCVT Msat to within a few percent, and defect levels in the paper's own supplementary table are comparable for some flux and CVT crystals. The higher values near neutrality in Fig. 6e compare crystals of different Sb content; within this work Msat and TN are largest at x = 0.

## 4. Minor and cosmetic points

- C-04: absolute defect levels rest on M0 = 4.6 μB and carry no uncertainty (MnBi at x = 0.20 would be 2.2 % with 4.04 μB); STM at that composition agrees with the quoted value.
- C-05: the b-Msat correlation is built into Eq. 2.
- C-06: near-neutrality OCVT crystals exceed the plotted flux crystals in Msat and TN, but at lower Sb content.
- D-05: the two-band value of 7×10^17 comes from a 20 K fit, below TN; Fig. 6d mixes 2, 20 and 50 K results.
- E-02: state that only the electron side shows the F-n trend.
- Fig. 7f signs are opposite to Fig. 7e and 7g under the stated definition of σAHE.
- Supplementary Note 11 says mobility may be underestimated; that argument holds for negative MR, not for samples with positive MR.
- "ΘAHE ~33.6 % near the CNP" is not the sample closest to neutrality.

## 5. Concerns raised at intake

None (standard review).

## 6. References

Refs. 29, 34, 42, 49, 55, 6 and 8 support their use (ref. 8 also uses the paper's mobility formula). Ref. 7 supports the sign change, not a sign change alone as a test. Ref. 56 supports non-universality, not a doping sign-reversal test. Ref. 26 gives a per-formula-unit value of one x = 0 crystal used for all compositions. Ref. 39 supports its use and bears against the unrestricted "highest reported to date". All were read as arXiv versions. The other references were checked for their records only; ref. 67 carries a correction [C-013] to acknowledgements and references only.

## 7. Methods

DFT: SOC included and energies tabulated; topology not established by invariant. Magnetometry: broad and consistent; defect levels depend on an assumed moment. Transport: mobility definition and mixed temperatures need repair. SdH: two to three periods, coarse FFT. AHE: incomplete sample set. Availability: source data with the journal version, no code, ARPES data not included.

## 8. What would settle the open questions

Smallest set for the main issues:
1. Per-sample table (x, n, μ, temperature, method) with ρxx(B), ρyx(B) for the record and near-neutrality samples (I-1).
2. Fig. 7g with every sample, including −2.1×10^18 (I-2).
3. Chern number or node search for several antisite configurations at 3-6 % MnBi (I-4).

Then: angle-dependent high-field oscillations (I-3); identical magnetization and STM analysis of flux and OCVT crystals (I-5); 50-60 T magnetization (C-04); iodine analysis (I-4).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: antisites drive a trivial insulator | established in part |
| B-01: significantly fewer antisites | established in part |
| C-03: significantly higher Msat and TN | established in part |
| D-03: neutrality at x ≈ 0.20 | established |
| D-06: minimum density and record mobility at x = 0.20 | established in part |
| D-07: record mobility | established in part |
| E-05: opposite AHE signs | established |
| E-06: AHE grows towards neutrality | established in part |
| E-08: type-II Weyl confirmed | established in part |
| F-01: defect reduction stabilizes topology and magnetism | established in part |
| F-02: critical role of antisites | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Antisites give trivial insulator | 2 | Partially Supported | Major | Medium |
| A-02 | Antisites weaken interlayer AFM | 1 | Supported |  | Medium |
| A-03 | Sb moves Weyl points to Γ | 1 | Supported |  | Medium |
| B-01 | Significantly fewer antisites | 2 | Partially Supported | Major | Medium |
| B-02 | Near stoichiometric | 1 | Supported |  | Medium |
| B-03 | c unchanged | 1 | Supported |  | High |
| B-04 | CVT gives more defects with Sb | 1 | Supported |  | High |
| C-01 | AFM cusp | 1 | Supported |  | High |
| C-02 | Critical fields fall | 1 | Supported |  | High |
| C-03 | Higher Msat and TN | 2 | Partially Supported | Major | High |
| C-04 | Defect concentrations | 2 | Partially Supported | Minor | Medium |
| C-05 | b-Msat correlation | 2 | Unsupported | Minor | High |
| C-06 | Msat, TN maxima near CNP | 2 | Partially Supported | Minor | Medium |
| D-01 | ARPES n to p | 1 | Supported |  | Medium |
| D-02 | Hall n to p | 1 | Supported |  | High |
| D-03 | CNP x ~ 0.20 | 2 | Supported |  | Medium |
| D-04 | Shift due to fewer defects | 2 | Unsupported | Major | Medium |
| D-05 | Fits above TN | 1 | Contradicted | Minor | High |
| D-06 | Min density, record mobility at 0.20 | 2 | Partially Supported | Major | High |
| D-07 | Record mobility | 3 | Partially Supported | Major | Medium |
| D-08 | Mobility peaks at low n | 1 | Supported |  | Medium |
| E-01 | SdH in FM state | 1 | Supported |  | High |
| E-02 | F falls with n both sides | 1 | Partially Supported | Minor | High |
| E-03 | Anisotropy shows tilted cone | 2 | Unsupported | Major | High |
| E-04 | m* = 0.06 | 1 | Supported |  | Medium |
| E-05 | Opposite AHE signs | 2 | Supported |  | High |
| E-06 | AHE grows to CNP | 2 | Partially Supported | Major | Medium |
| E-07 | Sign reversal criterion | 2 | Partially Supported | Major | Medium |
| E-08 | Type-II confirmed | 2 | Partially Supported | Major | Medium |
| F-01 | Stabilizes magnetism and topology | 3 | Partially Supported | Major | Medium |
| F-02 | Critical role of antisites | 2 | Partially Supported | Major | Medium |
| F-03 | Family stands out | 1 | Supported |  | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Chen et al., published version with SI and Source Data | full_text | confirmed |
| C-002 | Hu et al. 2021 | full_text | corrected |
| C-003 | Burkov 2014 | full_text | confirmed |
| C-004 | Zyuzin and Tiwari 2016 | full_text | confirmed |
| C-005 | Jiang et al. 2024 | full_text | confirmed |
| C-006 | Lee et al. 2021 | full_text | confirmed |
| C-007 | Lai et al. 2021 | full_text | confirmed |
| C-008 | Zhang et al. 2019 | full_text | confirmed |
| C-009 | Yan et al. 2019 | full_text | confirmed |
| C-010 | Yan et al. 2022 | full_text | confirmed |
| C-011 | Chen et al. 2019 | full_text | confirmed |
| C-012 | Ma et al. 2021 | full_text | confirmed |
| C-013 | Sanchez et al. 2022, Author Correction | full_text | confirmed |

## Appendix C: Limits of this review

- The supplement and source data used are those of the published version; v1 had no ancillary files. The peer-review file was not opened.
- Cited works were read as arXiv versions, mostly by searching for the relevant passages.
- References outside the reading list were checked for record only.
- Fig. 5 (ARPES) was judged from the figure; its data are not in the source data.
- The record mobility sample's field-dependent resistivity is not available.
- Core checklist benchmark sources were not opened.
- Refs. 10 and 18 were marked medium priority and were not read; no finding rests on them.
