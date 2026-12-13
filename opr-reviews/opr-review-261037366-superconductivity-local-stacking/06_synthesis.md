# Review of "Superconductivity and local stacking polymorphism in LaNiGa2 thin films"

| | |
|---|---|
| Paper | arXiv:2610.37366, v1 (27 Oct 2026) |
| Notices on the paper | none found (arXiv abstract page checked 2026-12-13) |
| Review | standard; 2026-12-13 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports sputtered LaNiGa2 films on MgO(001), shows by XRD and STEM that they are b-axis oriented with 90° rotational twins, shows one resistivity curve with a complete transition at 0.96 K, and identifies in one STEM image a few-nanometre region it assigns to the symmorphic Cmmm structure inside the bulk nonsymmorphic Cmcm structure. The structural characterization of texture and twinning, and the existence of a superconducting path near 1 K, are established. Two headline steps are established only in part. First, the zero-resistance state is not shown to belong to the LaNiGa2 phase: there is no field dependence, no composition and no second film, and Tc is half the bulk value (C-03). Second, the Cmmm assignment rests on visual matching of about 1.5 unit cells in one image, compared only with a different projection of Cmcm and not with the Cmcm [001] rotational variant, which the paper itself shows is common (E-01, E-02). The most important single reason for caution is that second point, because it carries the "stacking polymorphism" of the title.

**In plain language.** The authors made thin layers of a metal called LaNiGa2, which is studied because its crystal symmetry may give it unusual electrons and an unusual kind of superconductivity. The layers are well ordered and do become superconducting near 1 degree above absolute zero, but the paper has not yet shown that the superconductivity comes from LaNiGa2 itself rather than from a small amount of something else. The authors also report a tiny region where the atomic layers are stacked in a different, more symmetric way; the electron-microscope evidence for that is suggestive, but the paper has not ruled out that the region is just the normal structure seen from another direction.

## 2. What the paper establishes

- **Texture, alignment and twinning (B-02, B-03, B-05, B-06, B-09; D-02, D-03).** The θ–2θ scan shows only (0k0) reflections whose positions give b = 17.43–17.46 Å, matching bulk; the φ scan shows four peaks aligned with MgO, which for a C-centred cell requires two 90° variants; cross-sectional STEM independently shows both projections, stacked at different depths. Two independent techniques agree.
- **Thickness and smoothness (B-08).** XRR gives 53.5 nm, which the Kiessig fringe period (~0.165° in 2θ) reproduces, and AFM gives 1.24 nm rms.
- **A superconducting path near 1 K (C-01, C-02, C-04).** ρ(T) falls from ≈ 70 µΩ cm to the plotted zero, with midpoint ≈ 0.95 K and onset-to-zero width ≈ 0.2–0.25 K, and stays at zero down to ≈ 0.05 K.
- **Reduced Tc relative to bulk (C-06)** and an appropriate caveat that one resistive transition can hide lower-Tc regions (C-07).
- **A local change of layer registry within a continuous crystalline column (narrower form of E-01, E-03, E-05).** Fig. 3(b) shows the motif changing over a few nanometres.
- **Background citations are used correctly (A-01 to A-05, F-01, F-05),** and the argument that (0k0)-only XRD cannot distinguish Cmcm from Cmmm is sound (E-06).

## 3. Main problems

### 3.1 Critical

None. No headline claim fails outright; both main problems leave a narrower form standing.

### 3.2 Major

**M1. The Cmmm identification is not shown to be unique (E-01, E-02, E-04, E-05, E-07, F-07).** The evidence is one image (Fig. 3b) in which a region ≈ 2.6 nm thick (about six layer blocks, 1.5 b periods) is matched by eye to a Cmmm [001] model, above a region matched to Cmcm [100]. The two regions are in different projections, so the image shows a 90° rotation as well as the claimed change of space group. The paper's own Fig. 2(b) shows that Cmcm [001] variants are common in these films, and Fig. 3(a) shows that Cmcm [001] and Cmmm [001] have different motifs; yet the upper region is compared only with Cmcm [100], not with Cmcm [001] (Fig. 3c). The transition region contains motifs that Fig. 3(a) assigns to the other viewing direction (blue arrows), which also fits overlap of variants through the lamella. No image simulation, intensity profile, imaging condition, lamella thickness, dose or count of regions is given. "Predominant Cmcm with minority Cmmm" (E-04) is therefore not quantified, and the minority Cmmm fraction could be zero if the region is a Cmcm [001] variant. **Would resolve it:** multislice HAADF simulations of all four candidate projections at measured thickness compared quantitatively with the region, a second zone axis or nanobeam diffraction, and a count of such regions over stated fields of view.

**M2. Superconductivity is not tied to the LaNiGa2 phase (C-03, F-07).** The paper infers "superconducting LaNiGa2 thin films" from crystalline LaNiGa2 (XRD, TEM) plus one zero-resistance curve. Tc is half the bulk value, with no measured explanation. No magnetic-field dependence is shown, although bulk Hc2 of a few tenths of a tesla ([5] [C-004]) would make the comparison easy and diagnostic; no composition is reported (B-01); the number of films is not stated. A minority phase that superconducts near 1 K and percolates is not excluded; segregated Ga is one candidate given 700 °C growth from a Ga-rich target (reviewer's field knowledge that α-Ga superconducts near 1 K; not verified in this run). **Would resolve it:** ρ(T, H) with Hc2(T) compared with bulk, and an EDS/WDS or RBS composition of the measured film; a second film.

## 4. Minor and cosmetic points

- B-01: the stoichiometry is asserted; no composition measurement is reported.
- B-04: the MgO φ FWHM is not given, so "comparable" cannot be checked; "MgO{220}" (caption) versus "MgO (220)" (panel) leaves the reflection set unclear.
- B-07: the Cmcm lattice parameters quoted (4.273, 17.412, 4.268 Å) are not those refined in [5] (4.2818, 17.468, 4.2582 Å at 100 K); [9] and [10] could not be read in full.
- C-05: [11] reports a bulk resistive width of about 0.04 K; the 0.025 K quoted is [11]'s irradiation-induced Tc shift, and 0.15 K was not found.
- E-03: per-layer motif assignments are not supported by intensity profiles.
- F-02, F-04: implications for electronic structure and for bulk are reasonable possibilities, correctly hedged, with no data behind them.
- F-03: the 12.7 meV/atom figure from [6] could not be checked.
- F-06: ref. [12] has no title or DOI and could not be found.
- No uncertainties are given for any quantity; no Tc criterion is stated; measurement details for transport and STEM are absent.
- Text says "TEM", captions "STEM"/"HR-STEM".

## 5. Concerns raised at intake

Not applicable (standard review).

## 6. References

- [5] Badger et al. 2022 (full text, C-004): supports the Cmcm assignment, the nonsymmorphic band degeneracies, the shift relation between Cmcm and Cmmm, the PXRD difficulty, and bulk Tc; does not give the Cmcm lattice parameters quoted. Supports in part.
- [6] Quan, Taufour, Pickett 2022 (abstract, C-005): supports the band-sticking statements; the 12.7 meV/atom value could not be checked.
- [11] Ghimire et al. 2024 (full text, C-010): supports the pairing statement; the transition-width range is not as quoted. Supports in part.
- [2], [3] (full text) and [1], [7], [10] (abstracts) support their uses. [4] (abstract) is background. [8] and [9] were reached only as records or abstracts that do not contain the cited content. [12] could not be found.

## 7. Methods

- Growth and composition (Topic 1): partially described; composition unmeasured.
- XRD and XRR (Topic 2): sound for texture and twinning; instrument details, MgO FWHM and rocking curve missing.
- Transport (Topic 3): one clean curve; no measurement details, no field dependence. The largest gap for the superconductivity headline.
- STEM (Topic 4): orientation variants convincing; space-group assignment lacks simulation and alternatives.
- Sampling (Topic 5): number of films and images not stated.
- Uncertainties (Topic 6): none given; values internally consistent and recompute correctly.
- Availability (Topic 7): no data statement.

## 8. What would settle the open questions

1. **(Resolves M1.)** HAADF simulations of Cmcm and Cmmm along both [100] and [001] at the measured lamella thickness, compared quantitatively with the "Cmmm [001]" region, together with imaging conditions; ideally a second zone axis or nanobeam diffraction on that region.
2. **(Resolves M2.)** ρ(T) in magnetic field up to ~0.5 T, giving Hc2(T) for comparison with bulk LaNiGa2.
3. **(Resolves M2.)** Composition of the measured film by EDS/WDS or RBS.
4. Number of films grown and measured; Tc and XRD of a second film; count of Cmmm-like regions over stated fields of view.
5. Measurement details: four-terminal geometry, Tc criterion, thermometry; XRD instrument and MgO FWHM.
6. Correct sources for the lattice parameters and the [11] width values; a DOI for [12].

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-09: XRD shows highly crystalline, (010)-oriented, aligned, twinned films | established |
| C-02: transport establishes superconductivity near 1 K | established |
| C-03: the films are superconducting LaNiGa2 | established in part |
| D-02: [100] and [001] variants coexist, rotated 90° about b | established |
| E-01: lower region Cmcm [100], upper region consistent with Cmmm [001] | established in part |
| E-04: Cmcm predominant, Cmmm-like in minority regions | established in part |
| E-05: coexistence reveals local stacking polymorphism | established in part |
| E-06: polymorphism hard to distinguish by conventional XRD | established |
| F-07: superconducting thin-film platform and new insight into local structure | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | TRSB from µSR [1] | 1 | Supported | none | Medium |
| A-02 | Two-gap SC [2,3] | 1 | Supported | none | High |
| A-03 | Cmmm → Cmcm by SCXRD [5] | 1 | Supported | none | High |
| A-04 | Dirac lines/loop; ARPES, dHvA [5–8] | 1 | Supported | none | Medium |
| A-05 | Structures differ by layer displacement | 1 | Supported | none | High |
| B-01 | Stoichiometry by adjusting powers | 1 | Unsupported | Minor | High |
| B-02 | Only (0k0) and MgO (002) peaks | 1 | Supported | none | High |
| B-03 | b axis normal to substrate | 1 | Supported | none | High |
| B-04 | Fourfold φ, FWHM 1.46°, comparable to MgO | 1 | Partially Supported | Minor | Medium |
| B-05 | Fourfold means two 90° variants | 1 | Supported | none | High |
| B-06 | Orientation relationships with MgO | 1 | Supported | none | Medium |
| B-07 | Quoted lattice parameters [5,9,10] | 1 | Partially Supported | Minor | Medium |
| B-08 | XRR 53.5 nm, σ 2.55 nm; AFM 1.24 nm | 1 | Supported | none | Medium |
| B-09 | XRD: crystalline, oriented, twinned | 1 | Supported | none | Medium |
| C-01 | Tc ≈ 0.96 K, zero resistance | 1 | Supported | none | Medium |
| C-02 | Transport establishes SC ~1 K | 2 | Supported | none | Medium |
| C-03 | Superconducting LaNiGa2 films | 2 | Partially Supported | Major | Medium |
| C-04 | Single transition, ΔTc ≈ 0.25 K | 1 | Supported | none | Medium |
| C-05 | Bulk widths 0.025–0.15 K [11] | 1 | Partially Supported | Minor | High |
| C-06 | Tc reduced from bulk ~2 K | 1 | Supported | none | High |
| C-07 | Single transition need not mean equal Tc | 1 | Supported | none | High |
| D-01 | Ordered lattice, distinct interface | 1 | Supported | none | Medium |
| D-02 | [100] and [001] variants coexist | 1 | Supported | none | Medium |
| D-03 | Variants at different depths | 1 | Supported | none | Medium |
| D-04 | Near-equal a, c favour variants | 1 | Supported | none | Medium |
| E-01 | Cmcm [100] below, Cmmm [001] above | 2 | Partially Supported | Major | Medium |
| E-02 | Octahedral vs split motifs distinguish | 2 | Partially Supported | Major | Medium |
| E-03 | Variations on single-layer scale | 2 | Partially Supported | Minor | Medium |
| E-04 | Cmcm predominant, Cmmm minority | 2 | Partially Supported | Major | Medium |
| E-05 | Local stacking polymorphism | 2 | Partially Supported | Major | Medium |
| E-06 | Hard to distinguish by XRD | 1 | Supported | none | Medium |
| E-07 | Average vs local structure | 2 | Partially Supported | Minor | Medium |
| F-01 | Cmcm nonsymmorphic symmetry protects bands [5,6] | 1 | Supported | none | High |
| F-02 | Local Cmmm may affect electronic structure | 2 | Partially Supported | Minor | Medium |
| F-03 | Cmmm 12.7 meV/atom lower [6] | 1 | Cannot Evaluate | Minor | Low |
| F-04 | Similar variations may occur in bulk | 2 | Partially Supported | Minor | Medium |
| F-05 | Pairing debate [3], [11] | 1 | Supported | none | High |
| F-06 | NQR Hebel–Slichter peak [12] | 1 | Cannot Evaluate | Minor | Low |
| F-07 | SC thin-film platform, new insight | 2 | Partially Supported | Major | Medium |

Counts: 23 Supported, 13 Partially Supported, 1 Unsupported, 0 Contradicted, 2 Cannot Evaluate (39 claims).

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Hillier et al., PRL 109, 097001 (2012) [1] | abstract | confirmed |
| C-002 | Weng et al., PRL 117, 027001 (2016) [2] | full_text | confirmed |
| C-003 | Sundar et al., PRB 109, 104517 (2024) [3] | full_text | confirmed |
| C-004 | Badger et al., Commun. Phys. 5, 22 (2022) [5] | full_text | confirmed |
| C-005 | Quan, Taufour, Pickett, PRB 105, 064517 (2022) [6] | abstract | confirmed |
| C-006 | Li et al., PRB 113, 104505 (2026) [9] | abstract | unverified |
| C-007 | Staab et al., PRB 110, 165115 (2024) [7] | abstract | confirmed |
| C-008 | Li et al., Sci. China PMA 68, 247414 (2025) [8] | metadata | unverified |
| C-009 | Zeng and Lee, PRB 66, 092503 (2002) [10] | abstract | confirmed |
| C-010 | Ghimire et al., PRB 109, 024515 (2024) [11] | full_text | confirmed |
| C-011 | Sherpa et al., PRL 136, 186001 (2026) [12] | none | unverified |
| C-012 | Ghosh et al., PRB 101, 100506 (2020) [4] | abstract | confirmed |

## Appendix C: Limits of this review

- No supplementary material exists for the paper; no raw data were available.
- APS full texts were blocked by a browser check; [1], [4], [6], [7], [9], [10] were read at abstract level only (arXiv versions were used for [2], [3], [5], [11]). The 12.7 meV/atom value of [6] and the lattice parameters attributed to [9] and [10] could not be checked. [8] was confirmed only as a record. [12] could not be identified.
- The publisher's SI for [5] was unreachable; its arXiv version supplied the structural tables.
- The STEM assessment is from the published figure at print resolution, not from original image files.
- The statement that elemental Ga superconducts near 1 K is the reviewer's field knowledge, not verified in this run, and is used only to name an alternative, not as the basis of any verdict.
- Phase 7 was done in the same context as the review (no sub-agent tool was available), so the verification is not independent.
