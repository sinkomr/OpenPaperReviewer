# Review of "Quantum geometry induced anomalous chiral transport and hidden symmetry breaking in centrosymmetric 2M-WS2"

| | |
|---|---|
| Paper | arXiv:2605.18277v1 (published as doi:10.1103/43cm-lhrk; published version not opened) |
| Notices on the paper | none found on the arXiv listing or the Crossref record |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. The Supplemental Material was not available, so the exclusion of extrinsic origins, four of the five devices and all theory could not be examined.

## 1. Summary

The paper reports a second-harmonic longitudinal voltage in thin 2M-WS2 flakes under an out-of-plane field, calls it intrinsic electrical magnetochiral anisotropy (eMChA), links it to the Fermi-liquid to strange-metal crossover and to a large Nernst effect, and attributes both to quantum geometry. The voltage itself is clearly measured and has a clean symmetry. That it is intrinsic, and so reveals broken inversion symmetry, is not established by what the main text shows: a Joule-heating Nernst voltage would pass the same parity, angle and current tests, and under the paper's own axes it would use the large Nernst channel reported for this material. This is the most important finding. Separately, the 200 µA data in Fig. 4a do not scale as I², the hump near 25 K is in the voltage at fixed current and not in the coefficient γ, and the comparison with polar conductors is wrong. The theory is proposed but could not be checked.

**In plain language.** The authors passed an alternating current through very thin crystals and saw a small extra voltage that should not appear if the crystal is as symmetric as it looks. Heating by the current can make a similar voltage, and the main text does not show that this was ruled out. Several numbers and comparisons also do not agree with the paper's own figures or sources.

## 2. What the paper establishes

- A second-harmonic voltage of 0.43 µV at 9 T, 500 µA and 20 K in device #1, odd and linear in B, reversing with the leads (B-01, B-02), varying as the cosine of the polar field angle with only a small in-plane residue (B-06). This is careful, low-noise transport, including angle sweeps in three planes.
- V2ω ∝ I² for the data of Fig. 2i (the narrower form of B-03).
- The ratio γ = 2V2ω/(V1ω B I) reaches about 0.41-0.47 T⁻¹A⁻¹ near 10 K (C-01).
- The crystals follow the known synthesis and centrosymmetric structure (A-01, A-02); the Nernst result cited from ref. [9] is reported as that work states it (D-07); the field summary on eMChA is sound (F-01).
- V2ω and the bulk Nernst coefficient are both large between about 15 and 40 K (the narrower form of D-03).

## 3. Main problems

### 3.1 Critical

#### I-1: A heating-induced Nernst voltage is not excluded (B-05, B-04, B-07, C-04)

*Fact.* The paper puts the current along c (x) and finds a signal of the form (ŷ×B)·I with ŷ = b (p. 4-5). Ref. [9] reports for 2M-WS2 a Nernst coefficient up to 3.7 µV K⁻¹ T⁻¹ at 25 K for a temperature gradient along b and B out of plane, and about 0.05 for a gradient along c [C-001]. *Derivation.* A lateral gradient ∂T/∂y ∝ I² gives E_x = ν B_z ∂T/∂y: second harmonic, ∝ I², odd and linear in B_z, zero for in-plane field, reversed when leads are exchanged. *Estimate.* 0.43 µV needs about 16 mK across a probe spacing equal to the width. *Speculation.* A rise of 2-24 mK of the whole flake follows from the assumed geometry in B-05; only its unbalanced part counts, contact heating raises it, and a smaller ν in flakes lowers the voltage. The estimate therefore leaves the question open. The conclusion is sensitive to the flake size, the heat path into the substrate, the asymmetry and the flake's own ν, none of which the main text gives.

One point favours the authors: V2ω falls about twentyfold from 20 to 80 K, faster than a Nernst origin would give unless the heat path's conductance rose about as much; that cannot be judged without knowing the path and the flake's own ν.

The main text refers a Joule-heating test to Supplementary Fig. S10(b) (C-04), which was not available, so this finding is provisional on it. Until it is seen, the evidence shown establishes a B-odd second-harmonic voltage, not intrinsic chiral transport (B-04), a hidden symmetry breaking (B-05) or a polar axis along b (B-07). A polar vector along b would also have to break the mirror Mb of Fig. 2a.

*What would falsify the thermal explanation:* a signal whose size per I²R is unchanged when the thermal conductance to the substrate, or the asymmetry of the heat sinking, is changed.

### 3.2 Major

#### I-2: The temperature story is narrower than written (D-01, D-02, D-03, D-04)

The second-harmonic signal does become significant around 25 K (γ reaches half its maximum near 23 K); calling it eMChA rests on I-1. The "hump" is in V2ω at 500 µA and 200 µA, peaking at 20 K; γ in Fig. 3f has none. The Nernst coefficient peaks at 25 K, and Fig. 4b (apparently a different device) at about 27-35 K. Both being nearly linear in B does not identify a common mechanism. The narrower statement is that both signals are large in an overlapping temperature range.

#### I-3: Fig. 4a does not show I² scaling (B-03)

![Fig. 4a crop](figures/fig4a_current_scaling.png)

*What to look at: the two red traces, 500 µA (upper, about 0.87 µV) and 200 µA (lower, about 0.39 µV); I² predicts 0.14 µV. From Fig. 4a of Cui et al., arXiv:2605.18277v1; cropped.*

The ratio is 0.445 ± 0.02 against 0.16. The paper's Fig. 2i at 200 µA agrees with I², so the 200 µA trace in Fig. 4a needs its provenance.

#### I-4: The comparison of γ with other materials is wrong (C-03)

LaAlO3/SrTiO3 has γ about 10² and BiTeBr about 1 T⁻¹A⁻¹ [C-006]. Bi helices and the organic salt are chiral, not polar [C-005]. Ref. [35] is an optical experiment [C-003]. γ depends on cross-section; for an assumed width of 1-10 µm, γ' is 4×10⁻¹⁴ to 4×10⁻¹³ m² T⁻¹A⁻¹, many orders below ZrTe5 [C-009].

#### I-5: Replication is not visible (A-04)

Only device #1 is shown in detail; the other four are in the unavailable supplement.

#### I-6: The quantum-geometry explanation is not shown (E-01, E-02, E-03, E-05, E-07)

All calculations are in the supplement (E-02, E-03, E-05, E-07: Cannot Evaluate). The main-text support for the Nernst mechanism cites a theory of ferromagnets [C-008] for a non-magnetic metal (E-01). These claims also presume that the signal is intrinsic.

## 4. Minor and cosmetic points

- Fig. 3f does not follow from Figs. 2h and 3d by the stated formula: computed/plotted γ is 0.91, 1.4, 1.8 and 2.1 at 10, 20, 30 and 40 K (C-02). The low-temperature maximum and the steep fall above 20 K are unaffected.
- V2ω is not odd in B at 10 K: +0.34 and -0.19 µV at ±9 T (D-05). The even part deserves a plot.
- The bad-metal boundary is 120 K, 180 K and above 200 K in different places (D-06).
- "Highest Tc among all TMDs" should carry the source's restrictions (A-03).
- The barrier calculations are not available and their energy unit is not given (E-04).
- Ref. [41] concerns 1T-TaSe2 (E-06).
- "Only monotonic" temperature dependence is contradicted by the paper's ref. [21] [C-012] (F-03).
- Priority and outlook statements are unverified or not testable (F-02, F-04, F-05).
- The paper's ref. [39] has a published correction whose content could not be opened.

## 6. References

Refs. 1, 9, 11, 14, 16, 22, 29 support their use. Ref. 34 supports its use but its numbers undercut the p. 6 comparison. Refs. 23 and 53 support in part. Refs. 35 and 41 do not support their use. Ref. 21 contradicts the p. 7 novelty statement. The γ value attributed to ref. 52 could not be confirmed from its abstract.

## 7. Methods

Lock-in harmonic transport with lead reversal and three-plane rotation is sound. Missing from the main text: lock-in phase, flake dimensions, a heating estimate or thermometry, per-device results, uncertainties on γ and T, cross-section-normalised γ, and a data statement.

## 8. What would settle the open questions

Smallest set for the Critical finding: (1) the content of S10(b) with a bound on the Nernst voltage; (2) one flake measured with changed thermal sinking or asymmetry, together with its own Nernst coefficient, or on-chip thermometry of the lateral gradient.

Then: V2ω for current along b and intermediate angles; V2ω/I² against I and the origin of the 200 µA trace; the arrays behind Fig. 3f; device table with dimensions and γ'; SHG or STEM evidence for inversion breaking; the supplement's calculations with a predicted γ(T) and ν(T).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-04: chiral transport observed by second harmonic | established in part |
| B-05: reveals hidden symmetry breaking | not established |
| D-01: eMChA significant around T_FL | established in part (the signal is; its eMChA origin is not) |
| D-03: correspondence with Nernst and FL-SM | established in part |
| E-02: quantum geometry behind both | not established (cannot be evaluated) |
| E-03: orbital moment grows at the transition | not established (cannot be evaluated) |
| E-05: thick-layer sliding as one possibility | not established (cannot be evaluated) |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | synthesis | 1 | Supported | none | Medium |
| A-02 | centrosymmetry | 1 | Supported | none | Medium |
| A-03 | highest Tc | 1 | Partially Supported | Minor | High |
| A-04 | five devices | 2 | Cannot Evaluate | Major | High |
| B-01 | parity in B | 1 | Supported | none | High |
| B-02 | reversal with leads | 1 | Supported | none | High |
| B-03 | current scaling | 2 | Partially Supported | Major | High |
| B-04 | the headline observation | 3 | Partially Supported | Major | High |
| B-05 | hidden symmetry breaking | 3 | Unsupported | Critical | Medium |
| B-06 | angle dependence | 1 | Supported | none | High |
| B-07 | polar axis | 2 | Unsupported | Major | Medium |
| C-01 | size of γ | 2 | Supported | none | Medium |
| C-02 | γ against temperature | 2 | Contradicted | Minor | Medium |
| C-03 | comparison of γ | 2 | Contradicted | Major | High |
| C-04 | extrinsic origins | 2 | Cannot Evaluate | Major | High |
| D-01 | significance near 25 K | 2 | Partially Supported | Major | High |
| D-02 | hump | 2 | Partially Supported | Major | Medium |
| D-03 | correspondence | 3 | Partially Supported | Major | Medium |
| D-04 | same dependence | 2 | Partially Supported | Major | High |
| D-05 | parity against T | 1 | Partially Supported | Minor | High |
| D-06 | phase regions | 1 | Partially Supported | Minor | High |
| D-07 | Nernst in ref. [9] | 1 | Supported | none | High |
| E-01 | Nernst mechanism | 2 | Unsupported | Major | Medium |
| E-02 | quantum geometry | 3 | Cannot Evaluate | Major | High |
| E-03 | orbital moment | 3 | Cannot Evaluate | Major | High |
| E-04 | excluded routes | 1 | Cannot Evaluate | Minor | High |
| E-05 | sliding mechanism | 2 | Cannot Evaluate | Major | High |
| E-06 | Fermi-surface reconstruction | 3 | Unsupported | Minor | High |
| E-07 | calculated size | 2 | Cannot Evaluate | Major | High |
| F-01 | state of the field | 1 | Supported | none | Medium |
| F-02 | first report | 2 | Cannot Evaluate | Minor | Low |
| F-03 | only monotonic before | 1 | Contradicted | Minor | High |
| F-04 | first in a strange metal | 3 | Cannot Evaluate | Minor | Low |
| F-05 | outlook | 3 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Y. Yang et al., Nat. Phys. 19, 379 (2023) | full_text | confirmed |
| C-002 | Y. Fang et al., Adv. Mater. 31, e1901942 (2019) | full_text | confirmed |
| C-003 | G. L. Rikken, C. Strohm and P. Wyder, Phys. Rev. Lett. 89, 133005 (2002) | abstract | confirmed |
| C-004 | G. L. Rikken, J. Folling and P. Wyder, Phys. Rev. Lett. 87, 236602 (2001) | abstract | corrected |
| C-005 | F. Pop et al., Nat. Commun. 5, 3757 (2014) | full_text | confirmed |
| C-006 | D. Choe et al., Nat. Commun. 10, 4510 (2019) | full_text | confirmed |
| C-007 | L. Perfetti et al., Phys. Rev. Lett. 90, 166401 (2003) | full_text | confirmed |
| C-008 | D. Xiao et al., Phys. Rev. Lett. 97, 026603 (2006) | full_text | confirmed |
| C-009 | Y. Wang et al., Phys. Rev. Lett. 128, 176602 (2022) | full_text | confirmed |
| C-010 | T. Yokouchi et al., Phys. Rev. Lett. 130, 136301 (2023) | full_text | confirmed |
| C-011 | C. Guo et al., Nature 611, 461 (2022) | full_text | confirmed |
| C-012 | Y. Li et al., Nat. Commun. 12, 540 (2021) | full_text | confirmed |
| C-013 | K. Xiao et al., Proc. Natl. Acad. Sci. USA 122, e2513493122 (2025) | full_text | confirmed |
| C-014 | T. Terashima et al., Apparent nonreciprocal transport in FeSe bulk crystals (2025) | full_text | confirmed |
| C-015 | G. L. Rikken and P. Wyder, Phys. Rev. Lett. 94, 016601 (2005) | abstract | confirmed |

## Appendix C: Limits of this review

- Supplementary Material not obtained: arXiv v1 has no ancillary files; the APS page returned HTTP 403.
- The published version was not opened.
- Refs. 22, 35, 52 read as abstracts only; refs. 1, 9, 11, 14, 16, 29, 41, 53 as preprints. Findings B-05 and E-01 rest partly on preprints of refs. 9 and 53.
- Ref. 39's correction and a 2025 thesis record (host not reachable) were not read. References without printed identifiers were mostly not checked.
- Plot values were read from rendered figures; no source data are available.
- The heating estimate uses assumed flake dimensions and SiO2 conductivity that were not checked against a source.
