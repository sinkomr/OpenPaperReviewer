# Review of "Effect of oxygen plasma treatment on the structural and superconducting properties of atomic-layer-deposited NbN thin films"

| | |
|---|---|
| Paper | arXiv:2610.32529, v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.354 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper exposes four ALD NbN chips to an O2 plasma for 0, 20, 40 and 60 s and reports a surface Nb2O5 layer, an unchanged film interior and critical temperature, higher normal-state resistivity, and switching currents that are unchanged at 4.2 K but end at lower temperature in the treated wires, which it links to a proximity-coupled surface layer. The surface oxide, the resistivity rise, the absence of a dose trend at 4.2 K and the endpoint difference between the measured wires are shown. The attribution of that endpoint difference to oxygen is the main weakness: it rests on one untreated wire, which was also etched for 49 s against 70-80 s for the treated ones, and whose curve departs from the model used. Some supporting statements go further than what is shown (the coherence-length argument, the low interior oxygen content), and the 0.06 K disorder shift cannot be checked.

**In plain language.** The authors oxidised the surface of thin superconducting films and compared wires made from them. The surface clearly oxidises and the films become more resistive. The treated wires stop superconducting slightly earlier on warming than the one untreated wire. With only one untreated wire, processed differently, one cannot yet say that oxygen causes this.

## 2. What the paper establishes

- A surface Nb2O5 signal appears after 60 s of plasma (A-03), with no net loss of thickness (A-01), and the cubic NbN reflections persist (A-05). Carbidic carbon is present (A-09).
- dc and optical resistivity rise monotonically with dose (B-01); the RRR values agree with added scattering (B-05); transport is consistent with connected grains (B-08).
- Switching current densities at 4.2 K show no dose trend within roughly 20% device scatter (C-01). The treated wires lose supercurrent at least 0.5 K below the untreated one (C-05).
- The depairing formula, its prefactor and the diffusion coefficient from Bc2 are applied correctly (C-12, C-03); the low-temperature collapse agrees within 4% for two wires (C-07, in part), and the efficiencies of 39-46% recompute from inputs measured on a matched film (C-03, no uncertainty given) and agree with earlier published ratios near 500 nm (C-04). The fit-temperature offset has precedent (C-09).
- Measuring XPS before and after sputtering on both doses, and dc alongside optical resistivity, are informative design choices.

## 3. Main problems

### 3.1 Critical

No finding is rated Critical.

### 3.2 Major

#### I-1: Attribution of the near-Tc difference to oxygen, with one device per dose (B-02, C-06, D-06)

The comparison has one untreated wire. Its CF4 etch lasted 49 s against 80, 72 and 70 s (Sec. II A), and damaged NbN strip edges (studied after Ar ion milling) change critical-current behaviour [C-003]. The longer etches may follow from the oxide itself, but that would not show that a surface layer, rather than edge exposure, causes the difference. The paper replies that the constant dc/optical resistivity ratio rules out chip-to-chip edge effects (Sec. IV B); that ratio bounds average resistance, not weak regions that limit supercurrent. The treated endpoints do not order with dose. Tc spreads over 0.42 K with 0.01 K instrument accuracy, and a Hall bar of the same recipe gives 11.55 K against 12.13 K for wire A_0s, so chip-to-chip variation is of the size of the effect. What stands: no monotonic Tc trend at the 0.4 K level, and a difference between these particular wires. Resolution: matched-etch, replicated treated and untreated bridges.

#### I-2: Proximity-layer mechanism and the exclusion of edge damage (B-06, D-01, D-02, D-03, D-04)

No measurement or model calculation identifies the metallic degraded layer, and the constriction argument does not cover edge damage that differs between chips (D-01, D-03). A proximity layer remains possible. Smaller points: the coherence length is about a third of the thickness, so the low-temperature effect is weaker but not shown to be negligible (D-02); the 0.06 K disorder shift depends on data in [21] that were not read (B-06), although Table I shows that C_40s loses supercurrent early with an unchanged resistive Tc (D-04).

#### I-3: Kupriyanov-Lukichev temperature dependence (C-02, C-11)

Read from Fig. 3(a), the untreated data lie 7, 16 and 23% above the fit at 9, 10 and 11 K; B_20s also deviates. C_40s and D_60s are described closely. The quoted R2 and the collapse of Fig. 3(b) do not remove this smooth excess. Related (Minor): Appendix A compares the spread of D with a systematic band that the paper does not contain (C-11).

#### I-4: What XPS shows about the interior and grain boundaries (A-04, A-08, A-10, A-11)

One sputter depth and one duplicate pair on a different substrate, without atomic fractions. What stands: line shapes and element-to-Nb ratios of the two interiors agree at that depth. That does not show the whole interior and the grain boundaries unchanged (A-04, A-11). Smaller points: integrating Fig. 2 as plotted gives an interior O 1s area about 1.2 times the N 1s area (about 15% reading uncertainty), which does not fit "low concentration" (A-08), and XPS cannot place oxygen at grain boundaries (A-10).

#### I-5: Thickness saturation (A-07)

The flat step (12.8 to 12.9 nm) is a single interval after the largest step, without uncertainties, from unpublished analysis; optical resistivity still rises over it.

## 4. Minor and cosmetic points

- Section V says current density decreases with increasing dose; the treated wires order 20 s < 60 s < 40 s, and the abstract says no systematic dependence (C-10).
- A_0s agrees with the collapse curve within 4% only at the low-temperature end (C-07).
- The efficiencies (C-03) carry no uncertainty; with D = 0.32 cm2/s from an earlier film on sapphire [C-001] they would be about 0.30-0.36.
- XPS samples are not the "same sample series" the abstract states (A-02).
- Crystallite sizes have no uncertainty and come from one line (A-06).
- Carrier and mobility changes (B-03) and pre-treatment optical equality (B-09) rest on unpublished work.
- The constant dc/optical ratio bounds only the net extra resistivity (B-04); only dc saturates (B-07).
- B_20s, not D_60s, deviates most from the collapse (C-08).
- The etched edges did not exist during the plasma step (D-05).
- The statements on oxidation strength, equivalence to natural aging and passivation are untested (E-01, E-02, E-03).

## 6. References

[8], [32], [38] support their use; [36], [46], [48] support it in part. [11], [21], [37] could not be read; [23] is unpublished.

## 7. Methods

Diffraction phase identification and the depairing arithmetic are sound. Gaps: no replication or matched etching, unquantified XPS, no uncertainties on thickness, sizes or efficiencies, and key inputs in an unpublished companion.

## 8. What would settle the open questions

1. Several treated and untreated bridges patterned on one chip in one etch, with measured widths (smallest set for I-1).
2. Bc2(T) on treated and untreated films, and a bilayer or edge-band calculation of Jsw(T).
3. XPS atomic fractions and depth profile, or STEM-EELS, on the transport chips.
4. XRR curves with uncertainties at longer doses; release of the ellipsometry analysis.
5. The inputs behind the 0.06 K estimate and an uncertainty budget for the efficiencies.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: oxidation without etching | established |
| A-03: surface converted to Nb2O5 | established |
| A-04: bulk chemically identical | established in part |
| A-05: delta-NbN intact | established |
| A-07: thickness saturates | established in part |
| B-01: resistivity rise | established |
| B-02: Tc and width unchanged | established in part |
| C-01: no dose dependence at 4.2 K | established |
| C-02: follows KL | established in part |
| C-03: efficiency 39-46% | established |
| C-04: agrees with width dependence | established |
| C-05: earlier endpoint | established |
| C-06: oxygen signature near Tc | established in part |
| D-01: proximity layer | established in part |
| D-06: narrowed temperature range | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Oxidation without etching | 1 | Supported | none | Medium |
| A-02 | Same sample series for XPS | 1 | Contradicted | Minor | High |
| A-03 | Surface converted to Nb2O5 | 1 | Supported | none | Medium |
| A-04 | Bulk chemically identical | 2 | Partially Supported | Major | Medium |
| A-05 | delta-NbN remains | 1 | Supported | none | Medium |
| A-06 | Crystallite sizes | 1 | Partially Supported | Minor | Medium |
| A-07 | Thickness saturation | 2 | Partially Supported | Major | Medium |
| A-08 | Interior oxygen is a minor species | 2 | Unsupported | Minor | Medium |
| A-09 | Carbide in the film | 1 | Supported | none | Medium |
| A-10 | Oxynitride at grain boundaries | 2 | Unsupported | Minor | High |
| A-11 | Boundaries and interior untouched | 2 | Unsupported | Major | Medium |
| B-01 | Resistivity rise | 1 | Supported | none | Medium |
| B-02 | Tc and width unchanged | 2 | Partially Supported | Major | Medium |
| B-03 | Carriers and mobility | 1 | Cannot Evaluate | Minor | High |
| B-04 | dc/optical ratio | 2 | Partially Supported | Minor | Medium |
| B-05 | RRR shift | 1 | Supported | none | High |
| B-06 | Disorder-induced Tc shift | 2 | Cannot Evaluate | Minor | Medium |
| B-07 | Saturation with thickness | 1 | Partially Supported | Minor | Medium |
| B-08 | Grains well connected | 1 | Supported | none | Low |
| B-09 | Films equal before treatment | 2 | Cannot Evaluate | Minor | High |
| C-01 | No dose dependence at 4.2 K | 2 | Supported | none | High |
| C-02 | Follows KL temperature dependence | 2 | Partially Supported | Major | High |
| C-03 | Depairing efficiency 39-46% | 2 | Supported | none | Medium |
| C-04 | Agreement with width dependence | 2 | Supported | none | Medium |
| C-05 | Supercurrent endpoint | 2 | Supported | none | High |
| C-06 | Oxygen signature near Tc | 2 | Partially Supported | Major | Medium |
| C-07 | Collapse agreement | 1 | Partially Supported | Minor | Medium |
| C-08 | Largest deviation | 1 | Contradicted | Minor | High |
| C-09 | Tcfit offset | 1 | Supported | none | High |
| C-10 | Dose lowers current density | 2 | Contradicted | Minor | Medium |
| C-11 | Film-to-film variation of D is small | 2 | Unsupported | Minor | Medium |
| C-12 | D measured from Bc2 | 1 | Supported | none | High |
| D-01 | Proximity-layer explanation | 2 | Partially Supported | Major | Medium |
| D-02 | Coherence-length argument | 2 | Unsupported | Minor | Medium |
| D-03 | Constrictions excluded | 2 | Partially Supported | Major | Medium |
| D-04 | Homogeneous disorder excluded | 2 | Partially Supported | Minor | Medium |
| D-05 | Penetration along etched edges | 1 | Partially Supported | Minor | High |
| D-06 | Narrower temperature range, same capacity | 2 | Partially Supported | Major | Medium |
| E-01 | Nb2O5 needs stronger oxidation | 2 | Unsupported | Minor | Medium |
| E-02 | Proxy for natural aging | 2 | Unsupported | Minor | Medium |
| E-03 | Usable as passivation | 2 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | E. Knehr et al. / arXiv:1906.05214 | full_text | confirmed |
| C-002 | J. R. Clem et al. / arXiv:1207.6421 | full_text | confirmed |
| C-003 | I. Charaev et al. / arXiv:1708.04883 | full_text | confirmed |
| C-004 | H. L. Hortensius et al. / arXiv:1203.4253 | full_text | confirmed |
| C-005 | D. Henrich et al. / arXiv:1204.0616 | full_text | confirmed |
| C-006 | Ya. V. Fominov et al. / arXiv:cond-mat/0008038 | full_text | confirmed |
| C-007 | J. Lorenz et al. / arXiv:2602.10839 | full_text | confirmed |
| C-008 | J.-H. Tyan et al. / doi:10.1063/1.355853 | metadata | unverified |
| C-009 | A. Darlinski et al. / doi:10.1002/sia.740100502 | metadata | unverified |
| C-010 | A. Ermolieff et al. / doi:10.1016/0169-4332(85)90008-x | metadata | unverified |
| C-011 | S. Linzen et al. / doi:10.1088/1361-6668/aa572a | abstract | confirmed |
| C-013 | E. M. Knehr et al. / URL: publikationen.bibliothek.kit.edu (not reached) | none | unverified |
| C-014 | M. Teke et al. (2026) et al. / none | none | unverified |

## Appendix C: Limits of this review

- Ref. [23] (XRR, ellipsometry) is unpublished; Refs. [11], [21], [37], [40] and most background references were not read.
- No raw data; values from figures are pixel readings.
- The molar-volume estimate in A-01 uses recalled densities.
- Field-practice checklist items on XPS and XRR are unverified judgement.
