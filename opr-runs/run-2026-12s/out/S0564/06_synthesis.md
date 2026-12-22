# Review of "High-Temperature ferromagnetism from site-selective filling in (Fe,Ni)6−δGeTe2"

| | |
|---|---|
| Paper | arXiv:2609.11862v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper studies Ni-substituted Fe5GeTe2 at x = 0.36, which separates into Fe-rich and Ni-rich domains, and argues that the record Curie temperature (478 K, from earlier work) comes from a strain-stabilized Fe6GeTe2 precipitate, that interior Fe sites carry local moments while outer Fe sites supply spin-polarized carriers crossing the van der Waals gap, and that Ni energetics drive the precipitation. The structural contrast between the domains (STEM, XRD, STM, QPI) is well shown, and the data contain real spin polarization and a consistent DFT picture of ideal Fe6GeTe2. The main gap is that no measurement tests which phase carries the high TC: magnetic imaging is at 109 K, and the authors' cited source [48] shows TC already near 400 K in single-phase crystals below x = 0.36. The strain, energetics and site-resolved statements are argued or calculated rather than measured, and one statement about moment and volume fraction conflicts with [48].

**In plain language.** The crystals split into two kinds of tiny regions. The paper says one kind explains why the magnetism survives to very high temperature. Its pictures of the regions are convincing, but it never heats the sample to check which region stays magnetic, and some calculations cover too little to show why the regions form.

## 2. What the paper establishes

- Two domain types with different c lattice constants (A-03) and very different Fe(1) filling (A-02), one with much broader in-plane peaks (A-04).
- Fe and Ni maps are anticorrelated (B-01), and one surface type gives dispersing QPI while the other does not (C-02).
- Fermi-surface pockets are resolved (C-04).
- A DFT description of ideal Fe6GeTe2: site moments and Fe(1) dominance near EF (E-01, E-03).
- The record TC is correctly taken from [48] (G-01).
- Methods done well: spin-resolved curves at several photon energies, a stated Sherman-function range, an integrated Fe dichroism that reverses between L3 and L2, and a substrate null.

## 3. Main problems

### 3.1 Critical

None. Each headline claim survives in a narrower form.

### 3.2 Major

#### I-1: The high-TC attribution and strain stabilization are not tested (B-05, A-07)
No temperature-dependent or phase-resolved magnetic measurement is shown; XPEEM is at 109 K. [48] (Fig. 4) reports TC ≈ 395 K at x = 0.19 and ≈ 410 K near 0.3 in single-phase crystals, so much of the enhancement occurs without precipitates [C-001]. Strain stabilization is inferred from coexisting lattices and peak broadening, with no energy estimate or strain-free comparison. Temperature-dependent XPEEM or MFM to about 500 K, and a calculation with and without coherency strain, would resolve it.

#### I-2: The magnetization–composition link rests on a weak, partly uncontrolled signal (B-03)
The signed correlation is about 0.07, and the supplement shows stripes and circular dichroism already below the Fe edge. The supplement's answers (pre-edge division removes the Ni but not the Fe stripes; the substrate shows none; integrated dichroism reverses at L2) support a magnetic Fe signal but do not test the spatial correlation. Maps at L2 or after reversed magnetization would separate magnetic from intensity-dependent contrast.

#### I-3: The site-resolved and interlayer picture is mainly calculation (E-04, E-05, C-07)
All site resolution is DFT on ideal Fe6GeTe2. The δ band, offered as experimental support for interlayer states, does not show the predicted dispersion (read ≈630 meV in Fig. 6d; text 720 meV; supplement about 800 meV). Wording as a prediction, or site-resolved moments (Mössbauer, neutrons) and kz-resolved spin data, would settle it.

#### I-4: Spin polarization lacks a magnetization-reversal control (D-03)
Signals are a few percent, every run used the same magnetization direction, and majority/minority labels were set by net spin balance together with agreement with DFT. Repeating after reversed and zero training is the direct test.

#### I-5: The energetic argument does not establish precipitation (F-03, F-04)
Only a few unrelaxed bilayer arrangements were compared; no homogeneous-versus-two-phase energy or entropy. At 30% the lowest entry in Fig. S20 has Ni in both layers, unlike the supplement's statement. The clustering preference appears at 20–30%, where [48] sees one phase. Under an ideal-mixing assumption at about 1000 K (growth temperature not stated), T·S ≈ 0.30 eV/f.u. exceeds the 0.08–0.14 eV differences. A convex-hull and free-energy calculation is needed.

## 4. Minor and cosmetic points

- A-01: full Fe(1) occupancy and the Fe/Ni ratio are not measured. HAADF does not separate Fe from Ni. The paper states that Ni enters the Fe-rich domains (Sec. II, p. 3). Estimate (assumption: Ni-rich regions hold 4–4.5 cations): the Fe-rich phase holds at least about 0.1–1.0 Ni per formula unit. Domain compositions are needed.
- B-06: the text says the saturation moment reflects an Fe-rich volume fraction that peaks at x = 0.36 (Contradicted). [48] Fig. 3e shows the moment falling from about 10 µB/f.u. at x = 0 with no peak [C-001]. The paper states the falling trend elsewhere (Sec. I), so correcting the sentence leaves the conclusions standing.
- C-01: the Fig. 4c match to DFT does not say whether the 380 meV shift applies. The domain assignment also rests on roughness and disorder (Figs. 2b, 4b).
- F-05: the calculations do not single out 36–38% Ni; the coincidence is offered as a suggestion.
- A-05: linear-in-Q broadening is asserted, not plotted. A-06: the 60° offset argument is weak. A-08: the cited epitaxial work could not be checked.
- B-02: domain length quoted as 200 nm (zero crossing) while the supplement compares a 75 nm FWHM. B-04: Ni non-detection is a sensitivity limit. B-07: independence from volume fraction is untested.
- C-03, C-05, C-06, C-08: ARPES selectivity, rigid-shift exclusion, bandwidth and DFT agreement lack quantification.
- D-01 (near Γ the polarization is not negative), D-02, D-04, D-05.
- E-02: Fe6GeTe2 at 8.33 µB/f.u. is below, not above, the roughly 10 µB of Fe5GeTe2. E-06, E-07.
- F-01, F-02: a 3 meV ranking from unrelaxed cells; the quoted 1.55 µB drop differs from the figure's 1.62.
- G-02 to G-06: TC rise baseline, a supplement-only statement, a 200-fold coercivity factor not readable from [48] (about 10–160-fold), the maraging-steel analogy, and the robustness explanation.
- Wording: Fig. 4b height scale labelled ±0.3 pm looks like a unit error; supplement cites Fig. 5(f) for Γ–K dichroism (Fig. 5b); Ni5GeTe2 called tetragonal and trigonal; reference [31] duplicates [12]; supplement title differs; [84] spells a coauthor's name differently.

## 6. References

[48] supports the record TC, domain structure and samples, but not the volume-fraction statement or a "3D mean-field" demonstration. [44] supports the Ni site ordering in kind only. [34] and [35] support related statements in related compounds. [39] supports the self-intercalation statement. [51] could not be read, and the abstract of [28] does not address the convex-hull statement.

## 7. Methods

STEM and XRD are sound for showing two structures; absolute occupancy, composition and strain attribution are not quantified. XPEEM shows dichroic stripes below the Fe edge and lacks spatial reversal controls. SR-ARPES is reproduced over photon energies and directions but lacks magnetization reversal. DFT is sound for ideal Fe6GeTe2 and insufficient for phase stability. Moment budget and domain length are not closed across techniques. The Zenodo deposit was not reachable.

## 8. What would settle the open questions

Smallest set for the Major findings, in order:

1. Temperature-dependent element-resolved imaging to about 500 K on x = 0.36.
2. Magnetization-reversed repeats of the SR-ARPES cuts and L2 or reversed XPEEM maps.
3. A convex-hull and free-energy DFT study with relaxed cells.

Then: domain compositions and volume fractions against x; a stated energy shift for Fig. 4c; site-resolved moments; kz-resolved spin data.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-07: Precipitate is strain-stabilized | established in part |
| B-05: High-TC phase is the precipitate | established in part |
| D-03: Mixed-spin Fermi surface | established in part |
| E-04: Interior local, outer itinerant Fe | established in part |
| E-05: Spin-polarized carriers cross the gap | established in part |
| F-04: Ni energetics favour precipitation | established in part |
| G-01: Record TC of 478 K | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Fe-rich domains are Fe6GeTe2-like | 2 | Partially Supported | Minor | Medium |
| A-02 | Fe(1) depleted in Ni-rich regions | 1 | Supported | none | Medium |
| A-03 | Two c-axis lattice constants | 1 | Supported | none | High |
| A-04 | Broader in-plane peaks at the Ni-rich L | 2 | Supported | none | High |
| A-05 | Broadening linear in Q | 2 | Unsupported | Minor | Medium |
| A-06 | Mutual strain from the 60° offset | 2 | Partially Supported | Minor | Low |
| A-07 | Strain stabilization of the precipitate | 3 | Partially Supported | Major | Medium |
| A-08 | Prior epitaxial Fe6GeTe2 | 2 | Cannot Evaluate | Minor | Low |
| B-01 | Fe and Ni maps anticorrelate | 1 | Supported | none | High |
| B-02 | Fe-domain length of 200 nm | 2 | Partially Supported | Minor | Medium |
| B-03 | Magnetization follows Fe-rich regions | 2 | Partially Supported | Major | Medium |
| B-04 | No Ni magnetization | 2 | Partially Supported | Minor | Medium |
| B-05 | The precipitate as the high-TC phase | 3 | Partially Supported | Major | High |
| B-06 | Volume fraction peaking at x=0.36 | 2 | Contradicted | Minor | High |
| B-07 | TC independent of volume fraction | 2 | Unsupported | Minor | Medium |
| C-01 | STM domain assignment | 2 | Partially Supported | Minor | Medium |
| C-02 | QPI contrast between domains | 2 | Supported | none | Medium |
| C-03 | ARPES selects the Fe-rich phase | 2 | Partially Supported | Minor | Medium |
| C-04 | Five Fermi-surface sheets | 2 | Supported | none | Medium |
| C-05 | Not a shifted Fe5GeTe2 | 2 | Unsupported | Minor | Medium |
| C-06 | Larger bandwidths than Fe5GeTe2 | 2 | Unsupported | Minor | Medium |
| C-07 | Assignment of the δ band | 2 | Partially Supported | Major | Medium |
| C-08 | DFT matches ARPES | 2 | Partially Supported | Minor | Medium |
| D-01 | β-band minority polarization | 2 | Partially Supported | Minor | Medium |
| D-02 | α-band majority polarization | 2 | Partially Supported | Minor | Low |
| D-03 | Mixed-spin Fermi surface | 2 | Partially Supported | Major | Medium |
| D-04 | Narrow deep-valence majority states | 2 | Partially Supported | Minor | Medium |
| D-05 | Spin agreement with DFT | 2 | Partially Supported | Minor | Medium |
| E-01 | Site moments | 2 | Supported | none | Medium |
| E-02 | Moment versus Fe5GeTe2 | 1 | Contradicted | Minor | Medium |
| E-03 | Fe(1) dominates near-EF DOS | 2 | Supported | none | Medium |
| E-04 | Site-selective local and itinerant magnetism | 2 | Partially Supported | Major | High |
| E-05 | Spin-polarized carriers across the vdW gap | 2 | Partially Supported | Major | High |
| E-06 | Neighbour moments bias Fe(1) states | 2 | Partially Supported | Minor | Medium |
| E-07 | 3D mean-field model in [48] | 2 | Unsupported | Minor | High |
| F-01 | Ni site preference | 2 | Partially Supported | Minor | Medium |
| F-02 | Moment insensitive to Ni on Fe(1)/(2) | 2 | Partially Supported | Minor | High |
| F-03 | Clustering explains the domains | 2 | Unsupported | Major | High |
| F-04 | Energetic drive for precipitation | 2 | Partially Supported | Major | High |
| F-05 | Coincidence with the 36% onset | 2 | Unsupported | Minor | Medium |
| F-06 | Ni5GeTe2 is nonmagnetic | 1 | Supported | none | Low |
| G-01 | Record TC from [48] | 1 | Supported | none | Medium |
| G-02 | Rise of more than 170 K | 1 | Partially Supported | Cosmetic | Medium |
| G-03 | Fe(1) filling in Ni-rich domains above 36% | 2 | Cannot Evaluate | Minor | Low |
| G-04 | 200-fold coercivity increase | 2 | Partially Supported | Minor | Low |
| G-05 | Precipitate-strengthening analogy | 2 | Unsupported | Minor | Medium |
| G-06 | Explanation of robustness above 36% | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | X. Chen, Y.-T. Shao, R. Chen, et al., Pervasive beyond Room-Temperature Ferromagnetism in a Doped van der Waals Magnet, Phys. Rev. Lett. 128, 217203 (2022) | full_text | confirmed |
| C-002 | A. F. May, M.-H. Du, V. R. Cooper, M. A. McGuire, Tuning magnetic order in the van der Waals metal Fe5GeTe2 by cobalt substitution, Phys. Rev. Materials 4, 074008 (2020) | full_text | confirmed |
| C-003 | V. K. Bhartiya et al., Magnetic excitations and absence of charge order in the van der Waals ferromagnet Fe4.75GeTe2, npj Quantum Materials 10, 80 (2025) | full_text | confirmed |
| C-004 | K. Yamagami et al., Itinerant ferromagnetism mediated by giant spin polarization of the metallic ligand band in the van der Waals magnet Fe5GeTe2, Phys. Rev. B 103, L060403 (2021) | full_text | confirmed |
| C-005 | M. Silinskas et al., Self-Intercalation as Origin of High-Temperature Ferromagnetism in Epitaxially Grown Fe5GeTe2 Thin Films, Phys. Rev. Lett. 133, 256702 (2024) | full_text | confirmed |
| C-006 | Z. Li et al., Low-pass filters based on van der Waals ferromagnets, Nature Electronics 6, 273 (2023) | metadata | unverified |
| C-007 | J. Seo et al., Nearly room temperature ferromagnetism in a magnetic metal-rich van der Waals metal, Science Advances 6, eaay8912 (2020) | abstract | unverified |
| C-008 | A. F. May et al., Ferromagnetism Near Room Temperature in the Cleavable van der Waals Crystal Fe5GeTe2, ACS Nano 13, 4436 (2019) | full_text | confirmed |

## Appendix C: Limits of this review

- Supplementary material was included in the PDF. The Zenodo data (host blocked) and the supplement of [48] were not opened.
- [51] was not read; [28] only at abstract level; [23], [47], [57]–[59] and other background references were not read. Ad hoc checklist items rest on unverified judgement.
- Values read from plots are by eye from 300 dpi crops. No DFT was rerun.
- Whether 478 K is still the record among bulk van der Waals ferromagnets was not searched.
