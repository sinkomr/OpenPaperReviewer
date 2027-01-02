# Review of "Unusual magnetic and charge transport properties in In-Substituted Half-Metallic Kagome Ferromagnet Co3Sn2S2"

| | |
|---|---|
| Paper | arXiv:2603.02664v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports magnetization, resistivity, magnetoresistance and Hall data on a polycrystalline pellet of nominal composition Co3SnInS2, with GGA band calculations. It establishes that the large ferromagnetic moment and large anomalous Hall effect of Co3Sn2S2 are almost gone in this pellet, and that it shows a small hysteretic Hall signal and a low-field negative, higher-field positive magnetoresistance. It does not establish the more specific picture: predominantly antiferromagnetic correlations, an intrinsic field-induced ferromagnetism, semiconducting behaviour beyond a weak upturn, or an impurity-scattering origin of the Hall effect. The single most important reason is that the sample is not characterized well enough to say what is being measured: no composition or site measurement, no exclusion of a small ferromagnetic second phase, and transport unlike that reported for single crystals at this composition [C-001].

**In plain language.** The authors swapped part of the tin in a magnetic material for indium and saw its magnetism and unusual electrical behaviour mostly disappear. That part holds up. The further explanations of what remains are not yet supported, because a little magnetic contamination or an off-target recipe could produce the leftover signals.

## 2. What the paper establishes

- The 178 K ferromagnetism of Co3Sn2S2 is essentially absent and the net moment is small (B-01, B-03, B-09, B-10), consistent with earlier single-crystal and muon work [C-001] [C-003].
- A hysteretic anomalous Hall signal is present, visible in the raw data, and its conductivity is more than four orders of magnitude below that published for Co3Sn2S2 crystals (D-03, D-04, D-08, D-09). The Hall numbers recompute from the plotted curves (D-01).
- The 2 K resistivity is about 280 and 960 times that of the Co3Sn2S2 and Co3In2S2 pellets (C-04), and the MR changes sign with field at 2-10 K (C-05).
- The ordered-cell GGA calculation gives a nonmagnetic 0.23 eV gap (E-01, E-02, E-04).
- Both end members were measured with the same instruments, which gives useful comparisons (D-06).

## 3. Main problems

### 3.1 Critical

#### I-1: Antiferromagnetic correlations are not demonstrated (B-02)

The evidence is a magnetization that falls slowly on cooling from 380 K to about 100 K and a ZFC peak near 23 K. There is no Curie-Weiss or other susceptibility analysis and no microscopic probe. The variation being interpreted at 0.01 T (about 0.0013 µB/f.u.) sits on a signal of 0.006-0.007 µB/f.u. A saturating component (0.135 µB/f.u.) survives at 300 K; from its 2 K initial slope it could supply about 0.005 µB/f.u. at 0.01 T (Fig. 2c), and it is not separated. Earlier µSR work reports a mostly paramagnetic state with dynamic fluctuations in a small fraction at x = 1 [C-003]. Ferromagnet-corrected χ(T) and neutron or µSR data would resolve it.

### 3.2 Major

#### I-2: The sample's composition and site order are assumed (A-01, A-02)

The abstract says all Sn in the Co3Sn layer is replaced by In. The paper's own Supplementary Table 1 site list and DFT cell (Sec. 3) instead put In between the layers and keep Sn in the Co plane (A-01). Cu Kα XRD cannot separate In from Sn, and published neutron diffraction [C-002] (abstract) and single-crystal work [C-001] also put In mainly on the interlayer site. The listed precursors omit indium, which is probably a typing error (A-05). Single-phase purity at the percent level is not shown. EDS or ICP, neutron or Mössbauer data and elemental mapping would settle it.

#### I-3: The field-induced ferromagnetism may be extrinsic (B-04, B-06)

Fig. 2c shows remanence at 2 K and saturation still at 300 K, which a few per cent of a high-Curie-temperature ferromagnet would also give; 0.135 µB/f.u. corresponds to under 3 % of the Co as metallic Co (textbook moment, not checked in this run). This is an alternative that is not excluded, not a demonstrated contamination. The Co3In2S2 pellet saturates near 0.5 µB/f.u. at 300 K with no transition in Fig. S2b, which makes the check more pressing. The 23 K ZFC peak, labelled antiferromagnetic, has the shape also produced by glassy freezing or blocking (B-06).

#### I-4: Transport shows only a weak upturn, not a semiconductor, and does not match the calculated gap (C-01, E-05, F-04)

Resistivity rises 8 % below about 30 K, and otherwise increases with temperature from 35 to 300 K; the hole density stays near 10^21 cm^-3 (Fig. 2d, 3c). That points to a disordered poor metal with a weak upturn rather than a gapped semiconductor. The calculated nonmagnetic state agrees with the small moment but the 0.23 eV gap does not agree with this pellet's transport. x = 1 single crystals are reported insulating [C-001], so the pellet may differ in composition.

#### I-5: The Hall-effect mechanism is not identified (D-07, D-10)

The impurity-scattering attribution rests on a comparison with EuTiO3 films whose authors explain their effect through band-structure Weyl nodes [C-004] (abstract). At σxx ≈ 190 Ω^-1 cm^-1 the pellet is in the bad-metal regime, not where skew scattering dominates [C-005]. "Weak spin-orbit coupling" is not measured or calculated. A scaling analysis over samples of varying disorder, after impurity exclusion, is needed.

## 4. Minor and cosmetic points

- Cell volumes in Supplementary Table 1 omit the √3/2 factor; Co3SnInS2 is 335 Å3, not 386.89 (A-04). The a-axis change is within the printed parentheses (A-03).
- The Co3Sn2S2 ZFC moment is about 0.14 µB/f.u. in Fig. S2a, not 0.3 (B-08).
- Published Co3Sn2S2 carrier densities are about 10^20 cm^-3, not 10^21 [C-006] [C-001] (D-02).
- Fig. S5 at 2 K does not show the quoted 16 µΩ cm; the scale matches 130-170 K (D-05).
- The 9 T temperature sweep lies about 2 % below 0 T at all temperatures, unlike the field sweeps (C-02).
- The claim that the T2 anomaly is non-magnetic starts from a premise Fig. 2a contradicts (C-03).
- The MR fit has a linear-in-B term in a quantity even in B and misses the low-temperature data (C-06). Small MR alone does not show that Weyl nodes moved (C-07).
- Co3In2S2 MR is too noisy for a B² statement (C-08); negative MR near Tc in Co3Sn2S2 is not shown (C-09); the shift of T1 is not quantified (B-07).
- Weyl bands "above 1 eV" cannot be seen in Fig. 5 (E-03); the DFT citations could not be read (E-06); strong correlation and pseudogap are speculation (E-07).
- The introduction says detailed measurements on Co3SnInS2 were not reported; earlier transport and magnetization exist [C-001] [C-002] (F-01). Agreement with ref. [19] is partial (F-02).
- 5 up and 2 down electrons give 3 µB, not 1.5 (F-05).

## 6. References

Refs [6] and [18] support their use. Ref [19] supports the loss of ferromagnetic order but not a broader agreement. Ref [26] does not support the impurity-scattering attribution. Ref [25] supports the definitions, not the assignment. Ref [27] could not be read; ref [28] was not opened. Two relevant studies are not cited [C-001] [C-002].

## 7. Methods

XRD identifies the main shandite phase. Magnetometry and transport include both end members. The AHE magnitude extraction is straightforward and reproducible from the plots. Gaps: composition and site order; second-phase limit; separation of ferromagnetic background; symmetrization and sweep consistency in MR; scaling for the AHE; uncertainties; data only on request.

## 8. What would settle the open questions

1. Composition (EDS/ICP), elemental mapping and a stated limit on ferromagnetic second phases. (Smallest set, with 2, for the Critical finding.)
2. Ferromagnet-corrected χ(T), AC susceptibility, and neutron or µSR data.
3. Neutron diffraction or 119Sn Mössbauer for In/Sn order.
4. Transport and Hall data on composition-verified crystals; σxy-σxx scaling.
5. Symmetrized MR consistent with ρ(T) at 9 T.
6. Corrections to Table 1, the quoted end-member values and Fig. S5.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: long-range FM nearly quenched | established |
| B-02: predominantly antiferromagnetic correlations | not established |
| B-03: very small net moment | established |
| B-04: turns ferromagnetic in a field | established in part |
| C-01: semiconducting at low temperature | established in part |
| C-05: MR changes sign with field | established |
| D-03: AHE observed | established |
| D-04: AHE much smaller than Co3Sn2S2 | established |
| E-02: no topological features near E_F | established (within the ordered-cell calculation) |
| E-05: DFT semiconductor agrees with experiment | established in part |
| F-03: topology and half-metallicity suppressed | established |
| F-04: semiconducting state with unusual paramagnetism | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | In replaces all Sn in the Co3Sn layer | 2 | Contradicted | Major | High |
| A-02 | single R-3m phase | 1 | Partially Supported | Major | Medium |
| A-03 | lattice parameter changes | 1 | Partially Supported | Minor | Medium |
| A-04 | tabulated cell volumes | 1 | Contradicted | Minor | High |
| A-05 | synthesis precursors | 1 | Contradicted | Minor | Medium |
| B-01 | long-range FM nearly quenched | 2 | Supported | none | Medium |
| B-02 | predominantly antiferromagnetic correlations | 2 | Unsupported | Critical | Medium |
| B-03 | very small net moment | 1 | Supported | none | High |
| B-04 | turns ferromagnetic in a field | 2 | Partially Supported | Major | Medium |
| B-05 | slope change near 300 K | 1 | Supported | none | Medium |
| B-06 | antiferromagnetic transition at 23 K | 2 | Unsupported | Major | Medium |
| B-07 | field dependence of T1 and T2 | 1 | Partially Supported | Minor | Medium |
| B-08 | comparison of 2 K ZFC moments | 1 | Contradicted | Minor | High |
| B-09 | 2 K isotherm | 1 | Supported | none | High |
| B-10 | 300 K saturation | 1 | Supported | none | High |
| C-01 | semiconducting at low temperature | 2 | Partially Supported | Major | High |
| C-02 | 9 T leaves ρ(T) shape unchanged | 1 | Partially Supported | Minor | Medium |
| C-03 | T2 anomaly is electronic | 2 | Contradicted | Minor | High |
| C-04 | resistivity ratio to end members | 1 | Supported | none | High |
| C-05 | MR changes sign with field | 1 | Supported | none | Medium |
| C-06 | origin of negative MR | 2 | Unsupported | Minor | Medium |
| C-07 | small MR shows Weyl nodes moved | 2 | Partially Supported | Minor | Medium |
| C-08 | B² MR in Co3In2S2 | 1 | Unsupported | Minor | High |
| C-09 | negative MR of Co3Sn2S2 near Tc | 1 | Partially Supported | Minor | Medium |
| D-01 | hole density of Co3SnInS2 | 2 | Supported | none | Medium |
| D-02 | carrier density versus end members | 2 | Contradicted | Minor | High |
| D-03 | AHE observed | 1 | Supported | none | Medium |
| D-04 | AHE much smaller than Co3Sn2S2 | 1 | Supported | none | High |
| D-05 | Co3Sn2S2 ρA at 2 K | 1 | Contradicted | Minor | Medium |
| D-06 | no AHE in Co3In2S2 | 1 | Supported | none | Medium |
| D-07 | impurity scattering from EuTiO3 comparison | 2 | Unsupported | Major | Medium |
| D-08 | anomalous Hall angle | 1 | Supported | none | High |
| D-09 | topological contribution removed | 2 | Supported | none | Medium |
| D-10 | mechanism from Hall angle | 2 | Unsupported | Major | Medium |
| E-01 | DFT narrow-gap semiconductor | 1 | Supported | none | Medium |
| E-02 | no topological features near E_F | 2 | Supported | none | Medium |
| E-03 | Weyl bands above 1 eV | 2 | Cannot Evaluate | Minor | Medium |
| E-04 | Co moment vanishes in DFT | 1 | Supported | none | Medium |
| E-05 | DFT semiconductor agrees with experiment | 2 | Partially Supported | Major | High |
| E-06 | agreement with previous reports | 1 | Cannot Evaluate | Minor | Low |
| E-07 | strong correlation | 2 | Unsupported | Minor | Medium |
| F-01 | no earlier detailed measurements | 1 | Contradicted | Minor | High |
| F-02 | agreement with Guguchia et al. | 1 | Partially Supported | Minor | High |
| F-03 | topology and half-metallicity suppressed | 2 | Supported | none | Medium |
| F-04 | semiconducting state with unusual paramagnetism | 2 | Partially Supported | Major | Medium |
| F-05 | Co spin moment arithmetic | 1 | Contradicted | Cosmetic | High |
| F-06 | Ni substitution background | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Zhou et al., arXiv:2003.02412 | full_text | confirmed |
| C-002 | Corps et al., doi:10.1021/acs.chemmater.5b00801 | abstract | confirmed |
| C-003 | Guguchia et al., doi:10.1038/s41535-021-00352-3 | full_text | confirmed |
| C-004 | Takahashi et al., doi:10.1126/sciadv.aar7880 | abstract | confirmed |
| C-005 | Nagaosa et al., doi:10.1103/RevModPhys.82.1539 | full_text | confirmed |
| C-006 | Liu et al., doi:10.1038/s41567-018-0234-5 | full_text | confirmed |
| C-007 | Thakur et al., doi:10.1021/acs.chemmater.9b05009 | full_text | confirmed |
| C-008 | Saadi et al., doi:10.1140/epjb/e2020-10253-8 | metadata | unverified |
| C-009 | Kar et al., doi:10.1016/j.matpr.2022.04.887 | metadata | unverified |
| C-010 | Woods-Robinson, dataset, OSTI 1996545 | metadata | unverified |
| C-011 | Xu et al., doi:10.1103/PhysRevX.11.041029 | metadata | unverified |

## Appendix C: Limits of this review

- C-002 was read as an abstract only, and C-004 is recorded as abstract (part of the article text was also seen through a fetch tool). C-008 and C-009 were not read; of ref [28] only the OSTI record was seen [C-010], and of ref [24] only the bibliographic record [C-011]. C-001, C-005, C-006 and C-007 were read as arXiv versions.
- Other references in the paper were not checked.
- No raw data; values read from figures carry the stated reading uncertainty.
- The moment of metallic Co used in I-3 is a textbook value not verified against a source in this run.
- No human has checked this review.
