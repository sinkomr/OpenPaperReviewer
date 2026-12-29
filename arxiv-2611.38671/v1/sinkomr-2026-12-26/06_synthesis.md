# Review of "Stacking-ratio-tuned interlayer coupling in EuCu2ZnAs2 and Eu3Cu4Zn4As6 intergrowths"

| | |
|---|---|
| Paper | arXiv:2611.38671, v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports two new Eu-Cu-Zn-As intergrowths with 1:1 and 1:2 block stacking, and their magnetic and transport properties. The average crystal structures, the existence of magnetic transitions near 22.5 K and 20.5 K, metallic resistivity and a lower Hall density in the 1:2 compound are supported. Several headline statements hold only in a narrower form. The positive magnetoresistance does not appear throughout the ordered state: the paper's own curves show negative magnetoresistance at 9 T at 20 K and 15 K. The magnetic structures are inferred without a structural magnetic probe. One structural premise for the weak moment conflicts with the paper's own coordinates. Flux, mass normalization and phase purity are not fully documented, and the mechanism claims lack calculation or direct measurement. The single most important reason is that "stacking ratio as a disorder-free control parameter" rests on two compounds in which disorder, impurities and superconducting flux are present and not quantified. No finding is rated Critical: each headline claim survives in a narrower form.

**In plain language.** The authors made two new layered crystals and measured how they behave when cooled. The basic structures and the main magnetic transitions are convincing. The explanations of why they behave that way, and some summary statements, go further than the measurements. Some leftover lead from crystal growth probably affects the lowest-temperature data.

## 2. What the paper establishes

- A-01, A-05: the average R3̄m stacking sequences and block thicknesses (recomputed from the refined coordinates). The paper also discloses and answers the checkCIF alerts.
- B-01: an ordering transition in EuCu2ZnAs2 near 22.5-23 K, seen in susceptibility and heat capacity, with field dependence.
- B-03, C-05: the 7 K feature is Pb superconductivity, and the low-field step that survives at 20.5 K is not Pb.
- C-04 (in part): the large low-field response of 3446 is not from EuCu4As2.
- C-08, C-10: the 3446 transition shifts down in field; the Curie-Weiss fit gives 8.0 µB per Eu, so Eu is divalent.
- D-03: both ordering temperatures lie between those of the parents.
- E-01, E-04, E-07, E-09: metallic resistivity, negative magnetoresistance above TN, magnetoresistance features that track M(H), and a Hall density about twice as large in the 1:1 compound.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Positive magnetoresistance is not a property of the ordered state (E-05)

The abstract says negative magnetoresistance above TN "reverses to a large positive MR in the ordered state". TN is 22.5 K (1212) and 20.5 K (3446). In Fig. 5(c,d) the 9 T magnetoresistance is -18 % at 20 K in 1212 (0.0213 to 0.0175 mΩ cm) and -16 % at 15 K in 3446 (0.147 to 0.124 mΩ cm). At 9 T it is positive only at 10 K (+48 %, 1212), 8 K (+19 %, 3446) and 2 K (large); at 20 K the 1212 value is positive below about 3 T. Resolving it needs a corrected sentence and MR(9 T) against temperature.

#### I-2: The symmetry argument for the weak moment (D-07; with C-02, C-03)

The introduction says the extra Zintl layer breaks local inversion symmetry at inequivalent Eu sites, producing a moment that 1212 lacks. Table I shows the reverse for the added site: Eu(1) is on Wyckoff 3b, an inversion centre, between two Zn blocks, while every Eu in 1212 (6c) lacks inversion. The text of Sec. III.B also places both sites between unlike blocks; only Eu(2) is. The two sites do differ, so a moment from inequivalent sublattices remains possible, but the stated contrast with 1212 needs a corrected argument.

#### I-3: Magnetic structures are not determined (B-02, C-01, C-03)

The 1212 feature near 14 K raises chi threefold at 100 Oe and fades with field, so it has a ferromagnetic-like component; "AFM-to-AFM" is not shown. In 3446 a soft step of about 0.7-1 µB/Eu appears below the transition. The paper's data exclude EuCu4As2 as its source (chi at 30 K is about 2.7 against 21 at 20.5 K, 100 Oe), but not a ferrimagnetic or other arrangement instead of a canted antiferromagnet, and no site-resolved probe supports the stated origin. The paper says diffraction is needed, yet the abstract states the structures without that caveat.

#### I-4: Mechanisms of coupling, transfer and intergrowth stability (A-07, A-09, D-01, D-02)

Charge transfer is inferred from block thickness changes of under 0.1 Å; non-formation of other stackings and the competition between FM and AFM blocks are argued without calculation or measurement; no interlayer coupling is extracted. Calculated charges, formation energies and exchange constants would address all four.

#### I-5: "Disorder-free" control parameter (D-05, D-06)

The paper reports stacking faults, possible Cu/Zn mixing and residual density it attributes to disorder. Two compounds with different TN (by 2 K) and density (by about 2) are established; a single-variable tuning law is not.

#### I-6: Which sublattice conducts, and why 3446 conducts less (E-02, E-10)

Conduction through the Cu blocks is assumed from the parents. Fixed carriers per Cu block predict a density ratio of 227.5/337.3 = 0.67; observed 2.8/6.0 = 0.47. The resistivity ratio near 45 K is about 7, implying mobilities of about 30 and 9 cm²/Vs, which dilution does not explain.

## 4. Minor and cosmetic points

- B-04: Fig. S1(c,d) saturates at 3.85 and 3.57 µB per formula unit (one Eu), about half of 7 µB, not "slightly lower"; Pb mass would have to be about half the weighed mass. The absolute 1212 magnetization is uncertain by up to about a factor of two, though no conclusion uses it.
- A-02: no powder or 00l diffraction shows the phase of the measured crystals, although both phases grow from the same charge.
- C-02: the sentence placing both Eu sites between unlike blocks needs correction (see I-2).
- C-04: the ZFC-FC onset alone does not exclude a small impurity contribution to the splitting.
- C-07: the 14.2 K heat-capacity peak is as prominent as that at 21.3 K; separate ordering of the two Eu sites is an untested alternative to spin reorientation.
- E-11: "weak" anisotropy holds at 1000 Oe and above, not at 500 Oe, where Fig. S3 gives 0.033-0.050 mΩ cm against 0.074 at 2000-5000 Oe. No temperature is given, and these values lie below the zero-field ones of Fig. 5(d), so the cause is unclear.
- A-03: EDS As is 6.78 against 6 in Table S3; Fig. 2 prints 5.90. Rows S3 and S7 of Table S2 are identical.
- A-04: maximum residual density is given as 8.62 and 9.75 e/Å³.
- A-06 (cosmetic): 4.202 Å is the 1:2 weighted mean, not the arithmetic mean (4.197 Å).
- A-08: negative synthesis results are not listed (Cannot Evaluate).
- A-10: cooling rate is confounded with peak and end temperature.
- C-06: the EuCu4As2 amount is not quantified.
- C-09: the chi anisotropy ratio of about 10 holds only at 100 Oe.
- C-11 (cosmetic): the H // c plateau reads 7.2 µB, not 7.0.
- C-12: weighing error cannot make ab and c moments differ on one crystal.
- D-04, D-08, D-09, D-10: the impurity argument covers only the main transitions; 1212 also has a weak field-dependent component; altermagnetism and the general route are speculation.
- E-03, E-06, E-08: mobility not measured at the resistivity drop; 2 K MR reference sits in a dip; the resistivity ratio is 5 at 300 K but about 7 at 50 K and 16 at 2 K.
- E-12: the cited study calls EuZn2As2 a semimetal [C-001].
- Other: the Fig. S1 caption says 1.8 K while the legend says 2, 10, 20 K; legends read "0.03 Oe" and "0.1 T Oe"; Table S1 has h = -5 to 56; ref. [36] has a placeholder URL.

## 6. References

Ref. [22] supports the parent lattice constants and ordering, and describes EuZn2As2 as a semimetal rather than a semiconductor [C-001]. Ref. [24] could not be read [C-002]; the EuCu4As2 transition near 35 K was checked only through a secondary statement [C-003]. A closely related intergrowth, Eu2CuZn2As3, is not cited [C-004]. Other references were checked at most for their bibliographic record.

## 7. Methods

Sound: SCXRD refinement of the average structure with alerts disclosed; heat capacity and susceptibility locating transitions; the 3446 Curie-Weiss fit; Hall densities that recompute. Gaps: Cu/Zn ordering not distinguishable by X-rays; no phase check of measured crystals; flux and mass not quantified; no magnetic-structure probe; Pb not excluded from low-temperature transport; no sample counts or uncertainties; data on request only.

## 8. What would settle the open questions

1. MR(9 T) against temperature through both transitions, and rho(T, H) from 2 to 10 K at 0-1 kOe before and after flux removal.
2. 00l diffraction of every measured crystal; temperature and sample of Fig. S3.
3. Remeasured 1212 magnetization on a flux-free weighed crystal, with a Curie-Weiss fit.
4. Neutron or resonant X-ray magnetic diffraction.
5. DFT charge, exchange constants and formation energies.
6. Neutron or resonant diffraction for Cu/Zn occupancy.

No finding is Critical, so there is no minimal set for Critical findings; items 1, 4 and 5 address most Major ones.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: two intergrowths with alternating blocks in R3̄m | established |
| B-01: TN = 22.5 K in 1212 | established |
| B-02: AFM-to-AFM spin reorientation | established in part |
| C-01: canted AFM with weak moment in 3446 | established in part |
| C-03: moment from inequivalent Eu sublattices | established in part |
| D-01: stacking ratio tunes interlayer coupling | established in part |
| D-05: disorder-free control | established in part |
| D-06: control of magnetic order and carrier density | established in part |
| E-01: metallic transport | established |
| E-02: conduction dominated by Cu blocks | established in part |
| E-04: negative MR above TN | established |
| E-05: positive MR in the ordered state | established in part |
| E-10: Zintl spacer dilutes carriers and lowers conductivity | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | The two intergrowths and their structure | 2 | Supported | none | Medium |
| A-02 | Phase purity of batches | 1 | Unsupported | Minor | Medium |
| A-03 | EDS compositions | 1 | Partially Supported | Minor | High |
| A-04 | Reliability of the refined models | 1 | Partially Supported | Minor | Medium |
| A-05 | Block thicknesses | 1 | Supported | none | High |
| A-06 | In-plane lattice constant | 1 | Partially Supported | Cosmetic | High |
| A-07 | Charge transfer across blocks | 2 | Unsupported | Major | Medium |
| A-08 | Only two architectures could be made | 1 | Cannot Evaluate | Minor | Medium |
| A-09 | Why other stackings do not form | 2 | Unsupported | Major | Medium |
| A-10 | Cooling rate selects the phase | 2 | Unsupported | Minor | Medium |
| B-01 | Antiferromagnetic order in 1212 | 2 | Supported | none | Medium |
| B-02 | Spin reorientation in 1212 | 2 | Partially Supported | Major | Medium |
| B-03 | Pb causes the 7 K drop | 1 | Supported | none | Medium |
| B-04 | Cause of the low saturation moment | 1 | Contradicted | Minor | Medium |
| C-01 | Canted AFM state of 3446 | 2 | Partially Supported | Major | Medium |
| C-02 | Environment of the two Eu sites | 1 | Contradicted | Minor | High |
| C-03 | Origin of the weak moment | 2 | Partially Supported | Major | Medium |
| C-04 | Exclusion of FM impurities | 2 | Partially Supported | Minor | Medium |
| C-05 | Low-field step is not Pb | 1 | Supported | none | High |
| C-06 | 34.5 K hump | 1 | Partially Supported | Minor | Medium |
| C-07 | Second transition at 14.5 K | 2 | Unsupported | Minor | Medium |
| C-08 | Field dependence of the Cp peak | 1 | Supported | none | Medium |
| C-09 | Easy-plane anisotropy | 1 | Partially Supported | Minor | Medium |
| C-10 | Curie-Weiss fit | 1 | Supported | none | High |
| C-11 | Out-of-plane saturation | 1 | Partially Supported | Cosmetic | Medium |
| C-12 | Cause of the low in-plane moment | 1 | Unsupported | Minor | Medium |
| D-01 | Interlayer coupling tuned | 2 | Partially Supported | Major | Medium |
| D-02 | Competing AFM and FM blocks | 2 | Unsupported | Major | Medium |
| D-03 | TN between the parents | 1 | Supported | none | High |
| D-04 | Anomalies are intrinsic | 1 | Partially Supported | Minor | Medium |
| D-05 | Disorder-free control | 2 | Partially Supported | Major | High |
| D-06 | Stacking ratio as a control parameter | 2 | Partially Supported | Major | Medium |
| D-07 | Local inversion breaking and the 1212 comparison | 2 | Contradicted | Major | High |
| D-08 | 1212 lacks the weak moment | 2 | Unsupported | Minor | Medium |
| D-09 | Possible altermagnetism | 3 | Unsupported | Minor | Medium |
| D-10 | General route to new materials | 2 | Unsupported | Minor | Medium |
| E-01 | Metallic transport | 1 | Supported | none | High |
| E-02 | Conduction through Cu blocks | 2 | Partially Supported | Major | Medium |
| E-03 | Origin of the resistivity drop | 1 | Partially Supported | Minor | Medium |
| E-04 | Negative MR above TN | 1 | Supported | none | High |
| E-05 | Positive MR in the ordered state | 2 | Partially Supported | Major | High |
| E-06 | MR magnitudes | 2 | Partially Supported | Minor | Medium |
| E-07 | MR features track field-induced magnetic changes | 1 | Supported | none | Medium |
| E-08 | Resistivity ratio | 1 | Partially Supported | Minor | High |
| E-09 | Carrier densities | 2 | Supported | none | Medium |
| E-10 | Dilution explains carriers and conductivity | 2 | Partially Supported | Major | Medium |
| E-11 | Field-angle anisotropy | 1 | Partially Supported | Minor | Medium |
| E-12 | EuZn2As2 as a semiconductor | 1 | Partially Supported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Wang et al., Phys. Rev. B 105, 165122 (2022), arXiv:2202.09963 | full_text | confirmed |
| C-002 | Li et al., J. Alloys Compd. 916, 165460 (2022) | metadata | unverified |
| C-003 | Malick et al., arXiv:2510.14774 | full_text | confirmed |
| C-004 | Chen et al., arXiv:2509.17761 | full_text | confirmed |

## Appendix C: Limits of this review

- Ref. [24] was not read; OpenAlex, Crossref and arXiv gave no abstract or open copy.
- Ref. [22] was read as the arXiv preprint.
- CIFs, structure factors and raw data were not available.
- Values read from plots carry about ± 0.1 µB or ± 2 % of the axis range.
- The Pb critical field and Tc used for the low-temperature arguments are recalled textbook values.
- The checklist benchmarks for technique-specific items are reviewer judgement and were not checked against outside sources.
- References other than those above were not read for content.
