# Review of "Temperature–Composition Mapping and Growth-History Dependence of rBN-Related Raman Responses in BN Grown on Fe–B under Flowing N2"

| | |
|---|---|
| Paper | arXiv:2610.02693, v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper grows BN on Fe–B sources under N2 over 44 temperature–composition conditions and maps two Raman signals it associates with rhombohedral (rBN) stacking. The Raman descriptors are clearly defined, and their mutual correlation holds up: digitizing the figures reproduces r = 0.90 and R² = 0.81, and the association survives control for total BN signal. What is weaker is the step from there to structure and process. The powder XRD confirmation rests on one weak reflection close to an iron-boride line that is not considered; the SHG measurement has no controls; and the processing window, its shift with temperature and the dwell-time effect rest on single growth runs. The most important single issue is that the independent structural confirmation is not yet secure.

**In plain language.** The authors grew a layered material in many ways and measured a light-scattering fingerprint that points to a particular stacking of its layers. The two fingerprints they use do move together. The other two tests meant to confirm the stacking could have other explanations, and most conditions were tried only once.

## 2. What the paper establishes

- Surface appearance of the sources changes in an ordered way with B content (A-01, A-02), and a longer dwell visibly increases white coverage at 8 and 8.8 wt% (D-01).
- In these 44 runs, strong low-frequency signal clusters at 3–5 wt% B and 1300–1400 °C and coincides with strong total BN signal (C-01, C-02, C-03).
- In these runs the strongest signal moves to higher B with temperature, and B content alone does not fix the response (D-04).
- The low-frequency-to-total ratio is far from constant across conditions (C-04).
- The low-frequency band and the far high-wavenumber residual correlate strongly (C-05, C-07, B-04), and the band window matches a feature reported on rBN crystals (B-03).
- Methods done well: many spatial samples per specimen with heterogeneity reported (B-06); explicit integral definitions; a window-sensitivity test; repeated statements that Raman, XRD and SHG magnitudes are not phase fractions.
- Also supported: the representative spectrum (B-01), the composition conversion (D-05), the absence of a simple XRD–Raman ordering (E-02), the angular dependence of the SHG signal (E-03) and, within a brief search, novelty (F-01).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The XRD confirmation of rBN is not separated from iron boride (E-01)

Only rBN(012) is used; the 42.6° line is set aside for Fe–B overlap. The fitted maxima lie at about 45.1–45.3°, below the stated 45.6°. A boride of the Fe2B structure type shows its (211) line at 45.08° [C-004], computing to about 45.3° from that source's lattice constants, and Fe2B is expected in these sources. A zero shift of about −0.2°, suggested by the other peaks, would bring rBN(012) to about 45.3–45.4° and move the boride line down too, so the data do not decide between them. The patterns are consistent with rBN but do not confirm it. A full-pattern refinement with a 2θ standard, or XRD of etched BN, would resolve this.

#### I-2: The SHG result has no controls (E-04)

One product, a peak at half the pump wavelength, and no power dependence, null sample or polarization calibration. Parallel and cross patterns are both two-lobed along the same direction, which a single flat rBN domain would not give. A narrow line at half the pump wavelength does indicate second-harmonic emission, and the paper allows other symmetry-broken BN; the signal does not show that BN stacking, rather than a surface or residue, is the source.

#### I-3: The dwell-time dependence of the ratio rests on one pair (D-03)

Read from Fig. 6(g), the ratio goes from 0.009 to 0.029 at 8 wt%, from 0.030 to 0.024 at 8.8 wt% (a small change, with no error bar), and is undefined at 60 min for 10 wt%. The absolute signals do rise strongly. Repeats and an intermediate time would test the ratio effect.

#### I-4: The processing window rests on single runs (F-02)

Each condition is one growth and intensities have no stated reference. Neighbouring conditions jump sharply (for example 1350 °C/5 wt% against 4.3 wt%), and run-to-run scatter is unknown. Five adjacent high values make the map a useful screen; calling it a processing window needs repeats.

## 4. Minor and cosmetic points

- No hBN reference for the claim that hBN contributes little to the low-frequency integral (B-02).
- Mean–median agreement does not show precision; no error bars are plotted (B-05).
- "Broader spread" against total signal holds for Pearson r (0.82 against 0.90) but not rank correlation (0.89 for both) (C-06).
- The shift of the optimum to higher B with temperature rests on single runs (D-04).
- The 10 wt% dwell shift is smaller in the low-frequency signal only (D-02).
- Ref. 10 used N2 with H2 and did not measure the low-frequency region; ref. 11 grew on sapphire under the melt (D-06).
- The role of the evolving source is a hypothesis (F-03).
- The Fig. 1 caption says dashed curves; they are solid. Main-peak heights differ between Fig. 2(a) and 2(c) without explanation.
- The baseline-subtraction algorithm and a data statement are missing.

## 6. References

Ref. 9 supports the Raman features and growth conditions attributed to it (preprint read). Refs. 10 and 11 report hBN as stated, with the differences above. Ref. 15's statement about a weak hBN feature near 800 cm−1 is unverified (abstract only) [C-005], as is the mode assignment attributed to ref. 16 [C-008]. Refs. 3–8 and 12–14 were not checked for content.

## 7. Methods

Sampling and descriptor definitions are sound. Gaps: replication, intensity referencing, error bars, baseline description, XRD overlap and calibration, SHG controls, data availability.

## 8. What would settle the open questions

No finding is Critical. In order of weight:
1. Full-pattern XRD refinement including iron and boride phases, with a 2θ standard, preferably on etched BN.
2. SHG power law, hBN and residue nulls, and a polarization calibration.
3. Triplicate growths at a few nodes inside and at the edge of the window, and at both dwell times.
4. Release of spectra, per-map values and code, with the baseline method and error bars.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-03: A750−835 as rBN-related measure | established |
| B-04: two complementary observables | established |
| C-01: restricted region of strong signal | established |
| C-04: ratio varies with conditions | established |
| C-05: strong correspondence | established |
| D-03: ratio depends on dwell time | established in part |
| D-04: optimum shifts with temperature | established |
| E-01: XRD confirms rBN | established in part |
| E-04: SHG evidence | established in part |
| F-02: processing window and framework | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | surface classes vary with condition | 1 | Supported | none | High |
| A-02 | classes mirror Raman magnitudes | 1 | Supported | none | Medium |
| B-01 | representative spectrum features | 1 | Supported | none | High |
| B-02 | hBN contribution is minor | 2 | Partially Supported | Minor | Medium |
| B-03 | A750-835 as rBN-related measure | 2 | Supported | none | Medium |
| B-04 | tail and band as complementary observables | 2 | Supported | none | Medium |
| B-05 | aggregation gives robust values | 2 | Partially Supported | Minor | High |
| B-06 | large spatial heterogeneity | 1 | Supported | none | Medium |
| C-01 | restricted region of strong A750-835 | 2 | Supported | none | Medium |
| C-02 | maximum at 1400 C and 4.3 wt% | 1 | Supported | none | High |
| C-03 | overlap with total response | 2 | Supported | none | High |
| C-04 | ratio varies among conditions | 2 | Supported | none | Medium |
| C-05 | strong A-T correspondence | 2 | Supported | none | High |
| C-06 | contrast with total-signal spread | 2 | Partially Supported | Minor | Medium |
| C-07 | robust to window limits | 1 | Supported | none | Medium |
| D-01 | appearance changes with dwell | 1 | Supported | none | High |
| D-02 | 10 wt% shift smaller | 1 | Partially Supported | Minor | Medium |
| D-03 | ratio depends on dwell time | 2 | Partially Supported | Major | Medium |
| D-04 | optimum B shifts with temperature | 2 | Supported | none | Medium |
| D-05 | eutectic overlap | 1 | Supported | none | High |
| D-06 | prior Fe-B studies differ | 1 | Partially Supported | Minor | High |
| E-01 | XRD confirms rBN stacking | 2 | Partially Supported | Major | Medium |
| E-02 | Q_XRD has no simple ordering | 1 | Supported | none | Medium |
| E-03 | SHG varies with polarization | 1 | Supported | none | High |
| E-04 | SHG shows non-centrosymmetric BN | 2 | Partially Supported | Major | Medium |
| F-01 | not systematically established before | 2 | Supported | none | Low |
| F-02 | processing window and framework | 2 | Partially Supported | Major | Medium |
| F-03 | source evolution is important | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Desrat et al., Growth of rhombohedral boron nitride crystals using an iron flux, arXiv:2509.17026v1 (2025); published as Phys. Rev. Materials 9, 124001 | full_text | confirmed |
| C-002 | Shi et al., Vapor–liquid–solid growth of large-area multilayer hexagonal boron nitride on dielectric substrates, Nat. Commun. 11, 849 (2020) | full_text | confirmed |
| C-003 | Shi et al., Controlled synthesis of uniform multilayer hexagonal boron nitride films on Fe2B alloy, RSC Adv. 9, 10155 (2019) | full_text | confirmed |
| C-004 | Shvets et al., Structure and Magnetic Properties of Vacuum-Annealed CoFeB Thin Films, arXiv:2512.17501 (2025) | full_text | confirmed |
| C-005 | Laleyan et al., Effect of growth temperature on the structural and optical properties of few-layer hexagonal boron nitride by molecular beam epitaxy, Opt. Express 26, 23031 (2018) | abstract | unverified |
| C-006 | Wang et al., Bevel-edge epitaxy of ferroelectric rhombohedral boron nitride single crystal, Nature 629, 74 (2024) | abstract | confirmed |
| C-007 | Moret et al., Rhombohedral and turbostratic boron nitride: X-ray diffraction and photoluminescence signatures, Appl. Phys. Lett. 119, 262102 (2021) | abstract | corrected |
| C-008 | Serrano et al., Vibrational properties of hexagonal boron nitride: inelastic X-ray scattering and ab initio calculations, Phys. Rev. Lett. 98, 095503 (2007) | abstract | unverified |

## Appendix C: Limits of this review

- Raw spectra, per-map values and XRD files were not available. Values were digitized from vector figures (label positions, about ±5 %) or read by eye (about ±10 %).
- The XRD overlap argument uses a mixed (Co,Fe)2B reference; no pure Fe2B reference pattern was opened.
- Several publisher sites were unreachable; refs. 2, 15, 16 and 1 were judged from abstracts, ref. 9 from its preprint, and refs. 3–8 and 12–14 were not checked for content.
- The literature search for earlier work was brief.
