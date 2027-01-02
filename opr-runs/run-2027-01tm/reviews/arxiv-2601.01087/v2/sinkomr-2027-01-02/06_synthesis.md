# Review of "Family of High-Chern-Number Orbital Magnets in Twisted Rhombohedral Graphene"

| | |
|---|---|
| Paper | arXiv:2601.01087, v2 |
| Notices on the paper | none found (arXiv listing; journal record of doi:10.1038/s41563-026-02659-7 checked for notices only) |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports anomalous Hall states in a monolayer graphene twisted on n-layer rhombohedral graphene, n = 3, 4, 5, and concludes that the Chern number equals n. At one electron per moiré cell this holds up: Středa slopes and Hall resistances near h/ne² agree for each n. The main weakness is quantization: the (1+5) state reaches 99% of h/5e² but keeps a large longitudinal resistance, so a quantum anomalous Hall state with vanishing dissipation is not shown for n = 5, and (1+4) is at 95%. Less central, the quoted activation gaps of about 19 K and 18 K are fitted over temperatures at which the Hall signal itself disappears, so they are not established as gaps. The priority wording and one comparison with hBN-aligned graphene also need correction.

**In plain language.** The researchers stacked graphene sheets with a slight twist and found magnetic states that should carry electric current along several edge lanes at once: three, four or five, matching the number of layers. The counting is well supported. The five-lane case still loses noticeable energy, so it is not yet the ideal loss-free state. One reported energy scale is not reliable as derived.

## 2. What the paper establishes

- Rhombohedral devices with a monolayer twisted on top, with stacking identified optically (A-01), and a density calibration that does not bias the slope-based Chern numbers (A-03, A-04).
- Hysteretic anomalous Hall states near one and three electrons per cell at negative displacement field for n = 3, 4, 5 (B-05, C-01, G-04), with a dispersing branch in (1+5) (C-07).
- C = n at one electron per cell from two kinds of measurement (D-08, D-01, D-02, D-05), C = −4 near three electrons in (1+4) (D-06), and Rxx near 0.2 kΩ in the best (1+4) device (C-03).
- A layer-number hierarchy of orbital magnets, tunable by field and density (G-01, G-02).
- Reversal of the Hall sign by field and by doping (F-01, F-03), consistent with a first-order change of valley polarization (F-06).
- Single-particle bands with C = 3, 4, 5 that agree with the measurements (B-01, B-02, E-02), and maps consistent with correlated states (B-03, B-04).

Several devices for n = 3 and 4, Středa fits with stated slopes in the Extended Data, and plotted reference lines at h/ne² make the central result easy to check.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Quantization, and the (1+5) state in particular, is stated too strongly (C-02)

h/4e² = 6.453 kΩ and h/5e² = 5.163 kΩ. The (1+4) device shows 6.1 kΩ (95%) with Rxx ≈ 0.2 kΩ: close, not exact. The (1+5) device shows 5.1 kΩ (99%), but Fig. 3f gives Rxx ≈ 6 kΩ at the same ν and D, larger than the Hall value. Extended Data Fig. 8i plots the same sweep as ρxx ≈ 1 kΩ, so ρxx/ρyx ≈ 0.2 if the unstated geometry factor of about 6 is right; the other (1+5) configuration has ρxx ≈ 4.4 kΩ against 4.8 kΩ (Fig. 8e). The text quotes a minimum Rxx of 3.5 kΩ from a supplementary figure that was not available. A quantum anomalous Hall state pairs quantized Hall resistance with vanishing longitudinal resistance, as in the twisted-bilayer benchmark [C-013].

![Crop of Fig. 3f, top panel](figures/fig3f_1plus5.png)

*Compare the blue longitudinal trace (right axis, kΩ) near 6 with the black Hall trace (left axis, kΩ) near 5. Field runs from −0.1 to 0.1 T. From Fig. 3f of Wang et al., arXiv:2601.01087v2; cropped to one panel.*

The Chern number assignment survives (D-08). What needs narrowing is "quantized" and "quantum anomalous Hall state": near-quantized for (1+4), Hall value near h/5e² with residual dissipation for (1+5). Temperature dependence of Rxx, channel geometry and reciprocal or nonlocal measurements would resolve it.

## 4. Minor and cosmetic points

- D-09 (Unsupported): the activation fit δRyx = exp(−Δ/kBT) uses points between about 5 and 9 K in (1+4). At 9 K, δRyx = exp(1.86) = 6.4 kΩ, which is the whole of h/4e²; at 7 K in (1+5), δRyx = 4.5 of 5.16 kΩ. The fit follows the loss of magnetization, so 19.4 K and 18.3 K are not established as gaps. The benchmark study took activation below its ordering temperature of about 9 K [C-013]. No abstract or conclusion statement uses the values (see the crop below).
- G-03: "propose and observe, for the first time" is broader than the record. A chiral-limit model already gave layer-number-set Chern numbers that cover (1+n) [C-007], as the introduction indicates; the n = 2 member showed C = 2 with electrical switching in 2020 [C-002], cited by the paper only for the mechanism; a (1+5) C = 5 state was posted in 2025 [C-003], which the paper notes. Within the sources opened, the n = 3, 4, 5 series is the new element.
- A-02: lattice imaging is shown for one device; Methods say only some hBN flakes were imaged.
- C-04, C-05: the (1+5) field range and thermal-cycle repeatability rest on unavailable supplementary material. Table 1 gives D = −0.65 to −0.57 V/nm where the text gives −0.63 to −0.57.
- C-06: 9.7 kΩ matches neither h/3e² (8.60) nor h/2e² (12.9); it does not indicate a Chern number.
- C-08 (cosmetic): the resemblance to hBN-aligned results could not be confirmed from the preprint of [22].
- D-03: 94% of h/3e² at ν = 2.68 is near-quantized.
- D-04: the C = 2 branch has only a guide line.
- D-07: the (1+5) slope rests on a guide line (I read C = 4.7 ± 0.4) and a higher-field Rxx fit (5.0 ± 0.1) that the low-field points leave.
- E-01: Hartree-Fock bands are shown for n = 4 and 5 only, with no method in the available material.
- F-02: switched values reach about 85-95% of h/5e² at different densities.
- F-04: the bulk-edge mechanism is plausible and hedged, not tested.
- F-05: sources say bulk and edge magnetization are generally, not always, opposite [C-004, C-005].
- F-07: the coercive peak indicates a small total moment [C-006], not a small zero-field valley splitting (which is zero by time reversal).
- G-05: C = n at ν = 3 is not shown for n = 5.
- G-06: the three (1+5) entries are one stack; across all devices zero-field quantization spans 29-99%.
- G-07 (Contradicted): ABC trilayer graphene on hBN shows a C = 2 Chern insulator on its hole side [C-001], so alignment does not give C = 1 for every layer number.
- G-08: the paper's own 0.90° and 0.94° devices show no anomalous Hall effect.
- Labelling: Extended Data Fig. 5b colour bar reads Rxx for a Ryx map; the Fig. 8 caption cites "Fig. 4b,c" for (1+5) data where 4b is (1+4).

![Crop of Extended Data Fig. 9c,d](figures/ed9cd_gapfit.png)

*D-09: the 9 K loop (dark red, left) has almost no remanent Hall signal, yet 9 K is the leftmost point of the fit (right). From Extended Data Fig. 9 of Wang et al., arXiv:2601.01087v2; cropped to panels c and d.*

## 5. Concerns raised at intake

None; standard review.

## 6. References

The identifiers of 42 of the 43 references matched their records. Of those read: the theory and platform citations [16] and [18]-[20] support their use [C-007, C-009 to C-011]; [17] supports it in part, because its high-Chern models are built from Bernal-stacked, not rhombohedral, multilayers [C-008]; [26] supports the switching mechanism [C-002]; [27] and [29] support it in part, since they state the opposite-sign property as usual rather than universal [C-004, C-005]; [28] supports a narrower statement than the valley-splitting one [C-006]; [30] reports the earlier (1+5) result [C-003]; the resemblance claimed with [22] could not be judged [C-012]. Two sources were added by the review: a C = 2 state on hBN [C-001] and an activation benchmark [C-013].

## 7. Methods

Dual-gate transport, Landau-level density calibration and field symmetrization are standard and adequately described. Středa analysis is convincing for n = 3 and 4 and thinner for n = 5. Quantization is graded by Hall resistance alone. The temperature analysis does not isolate an activated regime. Only one (1+5) stack was measured. No data statement appears in v2, and theory parameters are absent.

## 8. What would settle the open questions

1. (1+5): Rxx(T) and Ryx(T) to 50 mK, with geometry, reciprocal contacts and nonlocal voltages (I-1).
2. Activation analysis below about 4 K, or a differential-resistance gap (D-09).
3. A second (1+5) stack and Ryx Středa fits (D-07, G-06).
4. The Supplementary Information, including theory parameters (C-04, C-05, E-01).
5. Rewording of priority, the hBN comparison and the valley-splitting sentence (G-03, G-07, F-07).

There are no Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| G-01: family of high-Chern orbital magnets, n = 3, 4, 5 | established |
| C-01: anomalous Hall effect at one and three electrons per cell | established |
| C-02: quantized plateaus C = 4, 5, quantum anomalous Hall state | established in part |
| D-08: hierarchy C = n | established (at one electron per cell) |
| F-01: electrical and magnetic switching | established |
| G-02: tunable hierarchy through layer engineering | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Rhombohedral stacking confirmed | 1 | Supported | none | High |
| A-02 | hBN misaligned on purpose | 1 | Partially Supported | Minor | Medium |
| A-03 | Density calibration affects only twist angle | 1 | Supported | none | Medium |
| A-04 | Field symmetrization | 1 | Supported | none | High |
| B-01 | Flat C≠0 band at Δ=−20 meV | 1 | Supported | none | Medium |
| B-02 | C = 3, 4, 5 predicted | 2 | Supported | none | Medium |
| B-03 | Gap at neutrality, metallic hole side | 1 | Supported | none | Medium |
| B-04 | Correlated peaks at integer filling | 2 | Supported | none | Medium |
| B-05 | ν = 1 hot spot reproducible | 2 | Supported | none | High |
| C-01 | Anomalous Hall at ν = 1 and 3 | 2 | Supported | none | High |
| C-02 | Quantized plateaus C = 4, 5 | 3 | Partially Supported | Major | High |
| C-03 | Minimum Rxx 0.2 kΩ | 2 | Supported | none | High |
| C-04 | (1+5) quantization D range | 2 | Cannot Evaluate | Minor | High |
| C-05 | Repeatable across thermal cycles | 2 | Cannot Evaluate | Minor | High |
| C-06 | 9.7 kΩ at ν = 2.73 | 2 | Unsupported | Minor | High |
| C-07 | Dispersing hot spots in (1+5) | 1 | Supported | none | High |
| C-08 | Resemblance to hBN-aligned RhG | 1 | Cannot Evaluate | Cosmetic | Medium |
| D-01 | (1+3) slope C = 3 | 2 | Supported | none | High |
| D-02 | Saturation near h/3e² | 2 | Supported | none | High |
| D-03 | Second (1+3) quantized at ν = 3 | 2 | Partially Supported | Minor | High |
| D-04 | C = 2 near ν = 1.5 | 2 | Partially Supported | Minor | Medium |
| D-05 | (1+4) slope C = 4 | 2 | Supported | none | High |
| D-06 | (1+4) ν = 3 has C = −4 | 2 | Supported | none | Medium |
| D-07 | (1+5) slope C = 5 | 3 | Partially Supported | Minor | Medium |
| D-08 | Hierarchy C = n | 3 | Supported | none | Medium |
| D-09 | Activation gaps 19.4 and 18.3 K | 2 | Unsupported | Minor | High |
| E-01 | Mean-field support | 2 | Partially Supported | Minor | Medium |
| E-02 | Agreement with single-particle model | 2 | Supported | none | Medium |
| F-01 | Electrical and magnetic switching | 2 | Supported | none | Medium |
| F-02 | Switchable high-Chern quantization | 2 | Partially Supported | Minor | Medium |
| F-03 | Doping reverses Ryx sign | 1 | Supported | none | High |
| F-04 | Bulk-edge competition mechanism | 2 | Partially Supported | Minor | Medium |
| F-05 | Bulk and edge opposite | 1 | Partially Supported | Minor | High |
| F-06 | First-order valley switching | 1 | Supported | none | Medium |
| F-07 | Coercive divergence and valley splitting | 2 | Partially Supported | Minor | High |
| G-01 | A family of high-C orbital magnets | 3 | Supported | none | Medium |
| G-02 | Tunable hierarchy by layer engineering | 2 | Supported | none | Medium |
| G-03 | First proposed and observed | 3 | Partially Supported | Minor | Medium |
| G-04 | Similar behaviour for all n | 2 | Supported | none | Medium |
| G-05 | C = n at ν = 1 and 3 | 2 | Partially Supported | Minor | Medium |
| G-06 | Reproducibility across devices | 2 | Partially Supported | Minor | High |
| G-07 | hBN alignment gives C = 1 | 2 | Contradicted | Minor | High |
| G-08 | Smaller angles for fractional states | 1 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | G. Chen, A. L. Sharpe, E. J. Fox et al., Tunable correlated Chern insulator and ferromagnetism in a moiré superlattice, Nature 579, 56 (2020) | full_text | confirmed |
| C-002 | H. Polshyn, J. Zhu, M. A. Kumar et al., Electrical switching of magnetic order in an orbital Chern insulator, Nature 588, 66 (2020) | full_text | confirmed |
| C-003 | N. Liu, Z. Chen, J. Ding et al., Diverse high-Chern-number quantum anomalous Hall insulators in twisted rhombohedral graphene, arXiv:2507.11347 (2025) | full_text | confirmed |
| C-004 | J. Zhu, J.-J. Su, A. H. MacDonald, Voltage-controlled magnetic reversal in orbital Chern insulators, Phys. Rev. Lett. 125, 227702 (2020) | full_text | confirmed |
| C-005 | S. Grover, M. Bocarsly, A. Uri et al., Chern mosaic and Berry-curvature magnetism in magic-angle graphene, Nat. Phys. 18, 885 (2022) | full_text | confirmed |
| C-006 | C. L. Tschirhart, M. Serlin, H. Polshyn et al., Imaging orbital ferromagnetism in a moiré Chern insulator, Science 372, 1323 (2021) | full_text | confirmed |
| C-007 | P. J. Ledwith, A. Vishwanath, E. Khalaf, Family of ideal Chern flatbands with arbitrary Chern number in chiral twisted graphene multilayers, Phys. Rev. Lett. 128, 176404 (2022) | full_text | confirmed |
| C-008 | J. Wang, Z. Liu, Hierarchy of ideal flatbands in chiral twisted multilayer graphene models, Phys. Rev. Lett. 128, 176403 (2022) | full_text | corrected |
| C-009 | J. Dong, L. Liu, J. Zhu et al., Observation of integer and fractional Chern insulators in high Chern number flatbands, arXiv:2507.09908 (2025) | full_text | confirmed |
| C-010 | W. Wang, Y. Wang, Z. Zhang et al., Programmable quantum anomalous Hall insulator in twisted crystalline flatbands, arXiv:2507.10875 (2025) | full_text | confirmed |
| C-011 | V. T. Phong, C. Lewandowski, Coulomb interaction-stabilized isolated narrow bands with Chern numbers C > 1 in twisted rhombohedral trilayer-bilayer graphene, arXiv:2505.07981 (2025) | full_text | confirmed |
| C-012 | J. Zheng, S. Wu, K. Liu et al., Switchable Chern insulator, isospin competitions and charge density waves in rhombohedral graphene moiré superlattices, arXiv:2412.09985 (2024) | full_text | confirmed |
| C-013 | M. Serlin, C. L. Tschirhart, H. Polshyn et al., Intrinsic quantized anomalous Hall effect in a moiré heterostructure, Science 367, 900 (2020) | full_text | confirmed |

## Appendix C: Limits of this review

- The Supplementary Information was not available: no arXiv ancillary files, not in v1, and the journal host is blocked by this session's network settings. C-04, C-05 and theory details rest on it.
- The journal version (Nature Materials, 2026) was not reviewed; it may differ from v2. Its data deposit was not opened.
- All outside sources were read as arXiv copies, not published versions; abstracts and passages located by search were read, not every page.
- Priority statements were checked only against the sources listed.
- Values read from plots carry the uncertainties given; no raw data were used. Band-structure calculations were not reproduced.
- [2] was not checked.
