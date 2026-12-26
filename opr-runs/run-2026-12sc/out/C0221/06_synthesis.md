# Review of "Low-Temperature Stabilization of δ-NbN Superconducting Thin Films through Energy-Selective Ion Beam Sputtering"

| | |
|---|---|
| Paper | arXiv:2609.35091v1 |
| Notices on the paper | none found (arXiv abstract page, opened in this run) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports NbN films sputtered without heating, with and without an ion source, and characterized by transport, XRD, XPS and TEM. It establishes that films grown with the source at 8 and 10% N2 are superconducting near 14.8 K, and that at 8% N2 the ion-assisted film shows clear cubic δ-NbN reflections where the unassisted film does not. It does not establish that the energy selectivity of the source matters (no broad-source film, one energy and flux setting) or that ion assistance narrows the transition: at the only matched N2 setting, 17%, the ion source lowers Tc from 12.4 to 8.2 K and broadens ΔT from 0.09 to 0.42 K. Several internal inconsistencies (XRD indexing, gas flows, the film in the field sweep) need correction.

**In plain language.** The authors added a beam of charged particles while making a superconducting film, without heating it. Some films made this way became superconducting at a higher temperature than the one comparison film. But the comparison is not like-for-like, and nothing shows that the special property of their beam source is the reason. Some labels and numbers in the paper disagree with each other.

## 2. What the paper establishes

- Superconducting films are obtained without intentional heating (A-01), with Tc of about 14.8 K at the 8 and 10% N2 settings (C-01) and much lower Tc at 5 and 17% (C-04).
- The 8% ion-assisted film shows cubic reflections at low and high angle (B-02).
- XPS components shift between the two films, with the oxide components fixed (D-01, D-02).
- The source's ion-energy width at about 120 eV is about 4% of the comparison source's (A-04), and independent control of energy and flux is supported by the earlier source paper (A-02).
- Ion-assisted room-temperature δ-NbN has been reported before (F-01).
- Sound practice: five films with full R(T) curves and Hc2(T) data, high-angle XRD, and an illustrated image-processing workflow.

## 3. Main problems

### 3.1 Critical

#### I-1: Energy selectivity is credited without a test (A-06, A-05, A-03)

All ion-assisted films used one setting (20 W RF, 60 V, 200 mA; Table 1), and none was grown with a broad-energy source. So neither "energy control shifts phase boundaries" nor "narrow energy distribution is more efficient" is measured; the data compare source off with source on. A broad End-Hall source gave δ-NbN on unheated Si with Tc up to 14.5 K (Polakovic et al., [arXiv:1803.02417](https://arxiv.org/abs/1803.02417)), close to the 14.8 K here. The source model, its 5.8 eV width and its energy–flux control were described earlier for AlN ([doi:10.1021/acsami.5c13449](https://doi.org/10.1021/acsami.5c13449)); that width was measured at 120 V and 60 W, not at the NbN growth setting. A same-chamber broad-versus-narrow comparison and an energy series would resolve this.

#### I-2: The claimed narrowing of the transition is not shown (C-11, C-10)

Table 1 gives ΔT = 0.092 K for the conventional film and 0.418, 0.065, 0.091 and 0.133 K for the ion-assisted films at 17, 10, 8 and 5% N2. At matched 17% N2 the ion source broadens the transition 4.5 times. The one narrower value is not resolved by the plotted data: points in Fig. 2a are 0.10–0.16 K apart, interpolated widths of the 10% ion-assisted and conventional films are 0.16 and 0.14 K (10–90%) or 0.07 and 0.09 K (25–75%), and ΔT is not defined. Fine-step transitions, a stated criterion and repeat films would settle it.

### 3.2 Major

#### I-3: The comparison with conventional sputtering is not matched (C-02, B-03, B-07, D-04)

The 12.4 K conventional film was grown at 17% N2 and is compared with the 8% ion-assisted film. Only two conventional films appear (8%, 17%), so neither the conventional optimum nor its δ-phase threshold is located. The ion source helps at 8% and harms at 17%. The source may also change the nitrogen supply and rate. A matched N2 series with and without the source, with N/Nb measured, is needed.

#### I-4: XRD reflections are misindexed (B-01, B-04)

The broad peak at about 35.65° in the 5% and 8% (no ions) films is labelled Nb(110). Bulk Nb(110) with Cu Kα lies near 38.55° (a = 3.30 Å, [arXiv:1708.03380](https://arxiv.org/abs/1708.03380)); 35.65° would need a = 3.56 Å. The "metallic Nb" regime, and the statement that the unassisted 8% film is metallic, do not follow. Separately (minor, B-05), the 41.0° reflection labelled (220) is (200): d(220)/d(111) = 0.612 for a cubic cell, the observed ratio is 0.867.

#### I-5: Hc2(0) is model-dependent (C-07)

The quoted 47 T is reproduced by fitting the measured points with the stated formula (47.4 T, from the Fig. 3b points of the 10% film). The data stop at T/Tc ≈ 0.83. The dirty-limit WHH estimate, 0.69·Tc·|dHc2/dT|, gives about 35 T (31–42 T over fit ranges). "High Hc2" stands; the value and the derived ξ do not have the implied precision.

#### I-6: Microstructure and chemistry metrics do not carry the conclusions (E-01, E-02, E-03, E-04, D-03)

The TEM images show columnar contrast but no datum locating an onset of crystallinity. "Vertical column sharpness" is undefined and is as large or larger in the column-free Si substrate as in the film. Higher band-passed variance is contrast, not demonstrated order. XPS shifts are given without N/Nb or sample identity, so they do not measure nitridation. Diffraction-based crystallinity and composition on identified films would resolve this.

#### I-7: Generality and simultaneous optimization are overstated (F-03, C-13)

One material and one ion setting do not show a general route. Ion-assisted films at 8–10% N2 raise Tc, but the conventional film has the highest Hc2(0) in Table 1 (51 T against 47 and 45 T, as p. 5 acknowledges) and the width gain is unresolved, so a joint gain in Tc, Hc2 and ΔT is not shown.

## 4. Minor and cosmetic points

- The field sweep of Fig. 3a, stated to be the 10% N2 film, carries the data plotted in Fig. 3b as the 8% film (equal within 0.01 K at all ten fields); its normal state also matches the 8% film. The two films differ by at most 0.1 K in field, so conclusions stand once relabelled (C-06).

![Fig. 2a beside Fig. 3a](figures/fig2a_vs_fig3a.png)

*Left: Fig. 2a; the 10% N2 ion-assisted film (olive) reads R/R(300 K) ≈ 1.5 above Tc and the 8% film (blue) ≈ 1.06. Right: Fig. 3a, stated to be the 10% film, reads ≈ 1.05. From Figs. 2a and 3a of Liu et al., arXiv:2609.35091v1; cropped and placed side by side.*

- Methods give 9 sccm Ar and 3 sccm N2 (25% N2), which matches no film labelled 5, 8, 10 or 17%. Per-film flows are needed to reproduce any result (A-07).
- Methods give 400 nm or 1 µm films; captions give 250 nm (A-08).
- The 5% curve differs between Fig. 2a (1.16) and 2b (1.08), and does not equal 1 at 300 K (C-03).
- Broadening in Region III is seen, but not tied to N content (B-06).
- The extra reflection beside (422) sits at the Cu Kα2 position (split 0.46° calculated, 0.47° read); its height ratio is about 0.3 rather than 0.5, and the other film lacks a clear second component (B-08).
- Ion energy was not varied, so no sensitivity to it is measured (C-05).
- ξ(0) inherits the Hc2 model dependence (C-08) and says nothing about homogeneity (C-09).
- "Narrower than typically reported" has no comparison values (C-12).
- The cited sources support limited control with broad sources, not limited NbN properties (F-02).
- Scalability is not tested (F-04).
- References 1 and 34 are the same paper. The Fig. 1a legend reads "Convolutional ion source". The "Si (531)" peak sits 0.9° from its calculated angle and the wafer orientation is not stated.

## 6. References

Ref. 13 supports room-temperature ion-assisted δ-NbN but not the stated limitation of broad sources. Ref. 14 supports the limitation of conventional sources for AlN and describes this source model. Refs. 31 and 32 support ambient-temperature NbN (abstracts). Ref. 33 could not be read. Refs. 38 (abstract) and 39 (preprint) do not clearly support the stated broadening mechanism.

## 7. Methods

The ion-energy measurement is not given at the growth condition. Gas flows and thickness conflict. XRD coverage is good but indexing is wrong in places. Transport data are full but lack criteria, repeats and consistent identity. XPS has a useful internal oxide reference but no composition. The TEM metrics are undefined or unvalidated. No data or code statement is given.

## 8. What would settle the open questions

Smallest set for the Critical findings: the first two.

1. NbN series with the narrow and a broad source in the same chamber, matched energy, current and N2.
2. Replicated fine-step R(T) with a stated ΔT criterion for matched N2 series with and without ions.
3. Raw transport files with sample labels (Figs. 2, 3).
4. Per-film flows, rate, thickness and N/Nb.
5. Re-indexed wide-range XRD with lattice parameters.
6. High-field Hc2 data.
7. Diffraction-based TEM analysis and the image code.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: room-temperature synthesis | established |
| A-03: introduces the source | established in part |
| A-05: energy and flux control shifts boundaries | established in part |
| A-06: narrow energy beats broad | not established |
| B-03: lower N2 threshold | established in part |
| C-01: Tc up to about 14.8 K | established |
| C-02: exceeds conventional film | established in part |
| C-07: Hc2(0) about 47 T | established in part |
| C-11: narrower transition | contradicted |
| D-04: improved nitridation, crystallinity, performance | established in part |
| E-04: ordering enables superconductivity | established in part |
| F-03: general route | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | room-temperature synthesis | 2 | Supported | none | High |
| A-02 | independent control of energy and flux | 1 | Supported | none | Medium |
| A-03 | novelty of the source | 2 | Partially Supported | Major | High |
| A-04 | ion energy width | 1 | Supported | none | Medium |
| A-05 | energy and flux control shifts phase boundaries | 2 | Partially Supported | Major | High |
| A-06 | advantage over broad-energy ion methods | 2 | Unsupported | Critical | High |
| A-07 | gas flows in Methods | 1 | Contradicted | Minor | High |
| A-08 | film thickness | 1 | Contradicted | Minor | High |
| B-01 | 8% film without ions is metallic Nb | 1 | Contradicted | Major | High |
| B-02 | 8% film with ions shows delta-NbN | 2 | Supported | none | High |
| B-03 | lower nitrogen threshold | 2 | Partially Supported | Major | High |
| B-04 | three structural regimes | 1 | Contradicted | Major | High |
| B-05 | (220) indexing | 1 | Contradicted | Minor | High |
| B-06 | nitrogen-rich disorder | 1 | Partially Supported | Minor | Medium |
| B-07 | both processes follow the same evolution | 2 | Unsupported | Major | High |
| B-08 | extra reflection near (422) | 2 | Unsupported | Minor | Medium |
| C-01 | Tc up to about 14.8 K | 2 | Supported | none | High |
| C-02 | gain over the conventional film | 2 | Partially Supported | Major | High |
| C-03 | normal-state behaviour and sharp drop | 1 | Partially Supported | Minor | High |
| C-04 | Regions I and III have low Tc | 1 | Supported | none | High |
| C-05 | sensitivity to ion energy and nitrogen | 1 | Partially Supported | Minor | High |
| C-06 | 10% film in field | 2 | Contradicted | Minor | High |
| C-07 | Hc2(0) about 47 T | 2 | Partially Supported | Major | High |
| C-08 | coherence length | 1 | Partially Supported | Minor | High |
| C-09 | homogeneity from coherence length | 2 | Unsupported | Minor | High |
| C-10 | 0.065 K width against S1 | 2 | Unsupported | Major | High |
| C-11 | narrowing relative to conventional sputtering | 2 | Contradicted | Critical | High |
| C-12 | narrower than literature | 2 | Unsupported | Minor | Medium |
| C-13 | simultaneous optimization of Tc, Hc2 and width | 2 | Partially Supported | Major | High |
| D-01 | Nb 3d assignment without ions | 1 | Supported | none | Medium |
| D-02 | Nb 3d shift with ions | 1 | Supported | none | Medium |
| D-03 | bonding and nitridation from shifts | 2 | Unsupported | Major | Medium |
| D-04 | ion control improves nitridation | 2 | Partially Supported | Major | High |
| E-01 | earlier onset of crystallinity | 2 | Unsupported | Major | Medium |
| E-02 | filtered variance and ordering | 2 | Partially Supported | Major | Medium |
| E-03 | column sharpness | 2 | Unsupported | Major | High |
| E-04 | ordering enables better superconductivity | 2 | Partially Supported | Major | Medium |
| F-01 | prior work on ion assistance | 1 | Supported | none | High |
| F-02 | limits of broad distributions | 2 | Partially Supported | Minor | High |
| F-03 | general route to metastable phases | 3 | Partially Supported | Major | High |
| F-04 | scalable CMOS pathway | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Polakovic et al., Room temperature deposition of superconducting niobium nitride films by ion beam assisted sputtering, APL Materials 6, 076107 (2018) | full_text | confirmed |
| C-002 | Liu et al., Broad Beam Plasma Enhanced Low-Temperature Growth of Oriented Aluminum Nitride Thin Films, ACS Appl. Mater. Interfaces 17, 62277 (2025) | full_text | confirmed |
| C-003 | Kittiwatanakul et al., Surface morphology and superconductivity of Nb thin films by biased target ion beam deposition, arXiv:1708.03380 (2017) | full_text | corrected |
| C-004 | Bacon et al., Properties of NbN thin films deposited on ambient temperature substrates, J. Appl. Phys. 54, 6509 (1983) | abstract | confirmed |
| C-005 | Wang et al., Superconducting properties and crystal structures of single-crystal niobium nitride thin films deposited at ambient substrate temperature, J. Appl. Phys. 79, 7837 (1996) | abstract | corrected |
| C-006 | Thakoor et al., High Tc superconducting NbN films deposited at room temperature, J. Appl. Phys. 58, 4643 (1985) | metadata | unverified |
| C-007 | Chockalingam et al., Superconducting properties and Hall effect of epitaxial NbN thin films, Phys. Rev. B 77, 214503 (2008) | full_text | confirmed |
| C-008 | Kern et al., Optical and transport properties of NbN thin films revisited, Phys. Rev. B 110, 245131 (2024) | full_text | confirmed |
| C-009 | Semenov et al., Optical and transport properties of ultrathin NbN films and nanostructures, Phys. Rev. B 80, 054510 (2009) | abstract | confirmed |
| C-010 | Yang et al., CMOS-Compatible Ultrathin Superconducting NbN Thin Films Deposited by Reactive Ion Sputtering on 300 mm Si Wafer, Materials 16, 7468 (2023) | full_text | confirmed |

## Appendix C: Limits of this review

- Refs. 31, 32, 38 were read as abstracts only; ref. 33 not read; refs. 13 and 39 were read as arXiv preprints, and the Critical finding on A-06 uses the preprint of ref. 13.
- Most background references were not checked (no identifier in the list).
- Values from figures were taken from vector path data (Figs. 2, 3) or read from rendered images (Figs. 1, 4, 5, S2); the XRD reading uncertainty is about ±0.1°.
- Ref. 33 has no open copy in OpenAlex or arXiv; the NASA report server could not be reached from this session.
- No raw data or code were available.
- XPS and TEM standard-practice items rest on unverified judgement.
