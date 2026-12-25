# Review of "Evidence for topological flat band magnetism in Co3Sn2S2"

| | |
|---|---|
| Paper | arXiv:2611.00310v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports ARPES on Co3Sn2S2 and argues that a topological flat band sits at the Fermi level, moves across it on warming on the same temperature scale as magnetic anomalies, and so gives evidence for topological flat-band magnetism. The data do show a sharp, weakly dispersing feature just below E_F in a limited momentum window on the Sn-terminated surface at 7 K (Fig. 3b,c). They do not show that this feature is topological, that it is bulk, or that it crosses E_F. No band position is tracked against temperature, the temperature series was taken at a different momentum from the flat-band characterization, and the quoted 100 meV shift is not in Fig. 4: the paper's own gap markers move by about 26 meV. The calculated band the paper matches to the data lies 70-200 meV above E_F (Fig. 3a). The most important single reason the conclusion fails is that the temperature evolution it depends on is not measured.

**In plain language.** The authors shine light on a crystal and see which energies its electrons have. They find a feature where the electron energy barely changes with direction of motion, which is interesting because such electrons can drive magnetism. The measurements shown do not establish that this feature is of the special "topological" kind, or that it moves in step with the magnetism when the crystal warms.

## 2. What the paper establishes

- A narrow spectral peak pinned just below E_F over kx of about 0.57-0.82 1/Å at 7 K, shown as raw EDCs (narrower form of C-01).
- An intensity depletion near -0.3 eV on the Sn surface that is absent on the S surface (narrower form of B-05).
- Spectra that change with temperature: a sharp E_F peak at one momentum fades, and the depletion moves up by roughly 30 meV (narrower form of E-01).
- Agreement with earlier work on the disagreement over SOC (A-04), STM and optical indications of flat bands (C-09), a calculated Co moment close to experiment (D-07), and correct reporting of recent neutron work (F-01) and of magnetic anomalies (F-02).
- Sound practice: XPS mapping of terminations before measurement, raw EDC stacks, a ten-point temperature series, and an explicit statement that causality between flat band and magnetism is not established.

## 3. Main problems

### 3.1 Critical

#### I-1: The flat band is not followed across E_F (E-01, E-02, E-03, E-04)

Fig. 4 is taken at kx = -1.7 to -1.2 1/Å (cut 2, ky ≈ 0.24 1/Å), not where the flat band was characterised (ky = 0, |kx| < 1.05). No EDC is divided by the Fermi function, so states above E_F are not accessible, and no position versus temperature is fitted. In Fig. 4e the sharp peak at 0.000 eV fades while the remaining maximum stays near -0.03 eV: not a peak moving above E_F. The "total shift of about 100 meV" conflicts with the paper's gap markers (26 ± 7 meV between 21 and 245 K) and gap minimum (35 ± 15 meV). No image between 61 and 149 K supports a crossing "above 100 K". The strongest reply, a rigid 35 meV shift that would carry a band at E_F above it, would still be an inference and would not give 100 meV. Thermal broadening (3.5 kT from 6 to 74 meV), surface aging and spot drift are not excluded; no re-cooling is shown. Resolution: Fermi-divided EDCs at the flat-band momentum on warming and cooling.

#### I-2: There is no electronic temperature scale to compare with the magnetism (E-07)

No electronic quantity is plotted against temperature. The magnetization in Fig. 4h is a field-cooled, zero-field-warming curve whose source attributes the 125 K step to a sudden reduction in ferromagnetic domain size, absent after zero-field cooling [C-009]; the ARPES field history is not given. Earlier temperature-dependent ARPES ties band changes to T_C of about 177 K [C-007, C-008], which the paper does not discuss. Resolution: band position with error bars beside M(T) under the same field history.

#### I-3: Nothing shows the observed band is topological (D-04, D-03)

No Berry curvature, invariant, edge state or band-inversion test is applied to the measured feature. A kz-plane Chern number belongs to all occupied bands on the plane, not to one band. The values -6 and -9 rest on ref. [24], of which only the abstract could be read; it ties a high-Chern-number phase to applied tension [C-010]. As a consistency flag only: one Chern unit per 4.39 Å layer gives 882 S/cm, against a measured 1130 S/cm [C-011], so large values over a wide kz range would need strong cancellation. Resolution: a calculation that reproduces the band at E_F and computes its topology, and the conditions behind C = -6, -9.

#### I-4: The combined conclusion does not stand (F-03)

Flat-band magnetism needs a topological flat band that moves across E_F in step with the magnetism, with correlations supporting it. Of these, only a local flat feature is shown; the correlation and spin results are in figures that were not supplied. Exchange-split bands of ordinary dispersive character moving through T_C would give much of the same phenomenology [C-007, C-008]. The text itself says that whether the flat band drives the anomalies is open.

### 3.2 Major

#### I-5: Extent and origin of the flat band are overstated or unshown (C-01, C-03, C-06, C-07)

A clear peak spans about 0.25 1/Å per side. The paper states at least 0.6 1/Å, about 75% of the zone; the percentage recomputes per side of Γ (0.6/0.790 = 76%), but the range does not show in the EDCs. The hexagon drawn in Fig. 2 (vertex near 1.18 1/Å) also does not match K-bar at about 0.8 1/Å in Fig. 3e. Bulk origin rests on Figs. S2 and S3, not supplied, while the paper's own ref. [27] attributes an E_F flat band in this compound to an S-surface state [C-001]. Fermi-edge truncation is a likely source of the weak steps outside the clear window.

#### I-6: The calculations offered in support do not show the measured band (C-08, D-05)

The band shaded in Fig. 3a as the observed one lies about +0.07 to +0.20 eV, above E_F and some seven times wider than 18 meV; Fig. 3e has no flat feature at E_F. The renormalisation by DMFT is only in Fig. S7, not supplied.

#### I-7: Earlier results on the same question are not set out (A-02, A-03)

Ref. [27], cited for magnetic anomalies, reports a sharp ARPES flat band at E_F in Co3Sn2S2 [C-001], so "a flat band at E_F" was not elusive (A-02, itself Minor: no result depends on it). ARPES also reports a flat band at E_F in CuV2S4 [C-018]. The "topological" form (A-03, a headline claim) survives only if topology means a measured invariant, which this paper does not supply either. Temperature-dependent ARPES of this compound through T_C is published [C-008] and posted [C-007]; the latter, on the same Sn surface with Fermi-function division, is not cited.

#### I-8: A Fermi-surface reconstruction is asserted from two maps (E-05)

Figs. 2d and 4g differ, but no contours or momentum distribution curves are extracted, thermal width grows from 6 to 46 meV, and no re-cooled map is shown.

#### I-9: The SOC gap assignment rests on one EDC (B-03)

Two maxima at one momentum on the Sn surface and one broad maximum on the S surface (Fig. 2f) do not identify an SOC gap or its absence; no dispersion through the node or SOC-on/off comparison is shown.

## 4. Minor and cosmetic points

- "Flat bands reported to date lie well below E_F" is too general (A-01).
- The 18 meV bandwidth has no fit, resolution or uncertainty, and is not shown "across the Brillouin zone" (C-02).
- Ref. [28] does not make the general statement about non-magnetic flat bands (A-05).
- Characterization data are not shown (B-01); the XPS assignment criterion is missing and the S marker sits in a near-zero map region (B-02).
- Termination as the explanation of earlier conflicts is untested (B-04).
- Gap width is 150 meV in the text and 90-100 meV between the dashed lines (B-05). Fig. S2 for its 3D extent is missing (B-06).
- ky extent is barely visible (C-04); the 50% coverage has no analysis (C-05).
- The calculation shows essentially no flat band at E_F (D-01); the explanation of the patchy intensity is untested (D-02). Fig. S8 is missing (D-06).
- The high-T and -90 meV surfaces resemble each other only coarsely (E-06); FM to NM calculations predict a shift several times the measured one (E-08).
- Ref. [46] lists an author twice. Fig. S5 is never cited.

## 6. References

All 50 records match and none is retracted; ref. [14] has an affiliation-only correction. Ref. [28] does not support its use. Ref. [27] is used only for anomalies although its flat-band result bears directly on the paper. Ref. [26] supplies the magnetization but its domain explanation is omitted. Ref. [18] is used for SOC only although it reports the temperature-driven shift. Ref. [24] could be read only as an abstract. Ref. [9] could not settle the energy of its flat band from the abstract. Ref. [8] supports its background use. Not cited: a temperature-dependent ARPES study of the Sn termination [C-007] and an ARPES report of a flat band at E_F in CuV2S4 [C-018].

## 7. Methods

- ARPES identification: real narrow peak in raw EDCs; no resolution, E_F reference, polarization or fitted dispersion.
- Temperature series: many points; no Fermi division, reversibility or extracted position; different momentum.
- Terminations: mapped by XPS; criterion not stated.
- Calculations: settings described; no quantitative agreement or invariant; supplement missing.
- Samples and availability: no counts of crystals, cleaves or cycles; data on request only.

## 8. What would settle the open questions

The first two would resolve the Critical findings.

1. Fermi-divided EDCs and fitted positions at the Fig. 3 flat-band momentum from 7 K to above 180 K, then back down, with E_F from a metal reference at each step.
2. A calculation that reproduces the measured band at E_F with its surface or bulk character and Berry curvature.
3. hν and polarization dependence (kz, bulk against surface), with Figs. S1-S8.
4. Band position and M(T) on one temperature axis under the same field history.
5. A tuning experiment (doping, strain) linking the band's position to magnetization.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-03: topological flat band at E_F had not been observed | established in part |
| C-01: flat band at E_F observed | established in part |
| D-04: the observed band is topological | not established |
| E-01: flat band shifts through E_F | not established |
| E-05: Fermi surface reconstructs | established in part |
| E-07: same temperature scale as magnetic anomalies | not established |
| F-03: evidence for topological flat band magnetism | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Flat bands to date lie well below E_F | 1 | Partially Supported | Minor | Medium |
| A-02 | No momentum-resolved flat band at E_F before | 2 | Contradicted | Minor | High |
| A-03 | No topological flat band at E_F observed before | 2 | Partially Supported | Major | Medium |
| A-04 | SOC reports differ | 1 | Supported |  | High |
| A-05 | Non-magnetic flat bands barely shift | 2 | Unsupported | Minor | High |
| B-01 | Single phase, stoichiometric | 1 | Cannot Evaluate | Minor | High |
| B-02 | Two terminations seen by XPS | 1 | Partially Supported | Minor | Medium |
| B-03 | SOC gap on Sn, not S | 2 | Unsupported | Major | Medium |
| B-04 | Termination explains conflicts | 2 | Unsupported | Minor | Medium |
| B-05 | 150 meV gap on Sn surface | 1 | Partially Supported | Minor | High |
| B-06 | Gap throughout 3D momentum | 2 | Cannot Evaluate | Minor | High |
| C-01 | Flat band at E_F observed | 2 | Partially Supported | Major | Medium |
| C-02 | 18 meV bandwidth | 2 | Unsupported | Minor | High |
| C-03 | Flat over 0.6 1/Å, 75% of zone | 2 | Partially Supported | Major | Medium |
| C-04 | Extends along ky | 2 | Partially Supported | Minor | Low |
| C-05 | Covers 50% of zone | 2 | Unsupported | Minor | High |
| C-06 | Seen on S surface, bulk-derived | 2 | Cannot Evaluate | Major | High |
| C-07 | Persists over kz | 2 | Cannot Evaluate | Major | High |
| C-08 | Agrees with DFT | 2 | Contradicted | Major | High |
| C-09 | Consistent with STM and optics | 1 | Supported |  | High |
| D-01 | DFT underestimates flat band | 1 | Partially Supported | Minor | High |
| D-02 | Dispersion explains patches | 2 | Unsupported | Minor | Medium |
| D-03 | Chern numbers -6, -9 | 3 | Cannot Evaluate | Major | Low |
| D-04 | Observed band is topological | 3 | Unsupported | Critical | High |
| D-05 | DMFT renormalises flat band | 2 | Cannot Evaluate | Major | High |
| D-06 | Spin-polarised Co-d at E_F | 1 | Cannot Evaluate | Minor | High |
| D-07 | Co moment 0.34 µB | 1 | Supported |  | High |
| E-01 | Flat band shifts through E_F | 2 | Unsupported | Critical | High |
| E-02 | Total shift about 100 meV | 2 | Contradicted | Major | Medium |
| E-03 | Crossing above 100 K | 2 | Unsupported | Major | High |
| E-04 | Rigid shift, not coherence loss | 2 | Contradicted | Major | Medium |
| E-05 | Fermi-surface reconstruction | 2 | Partially Supported | Major | Medium |
| E-06 | High-T and -90 meV surfaces similar | 2 | Partially Supported | Minor | Medium |
| E-07 | Same temperature scale as magnetic anomalies | 3 | Unsupported | Critical | High |
| E-08 | Consistent with FM/NM DFT | 2 | Partially Supported | Minor | Medium |
| F-01 | Canted state at all T below TC | 1 | Supported |  | High |
| F-02 | Anomalies at 90-120 K | 1 | Supported |  | Medium |
| F-03 | Evidence for topological flat band magnetism | 3 | Unsupported | Critical | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | S. A. Ekahana et al., Inhomogeneity in electronic phase and flat band in magnetic kagome metal Co3Sn2S2, Communications Materials 6, 235 (2025) | full_text | confirmed |
| C-002 | Z. Lin et al., Flatbands and Emergent Ferromagnetic Ordering in Fe3Sn2 Kagome Lattices, Physical Review Letters 121, 096401 (2018) | abstract | confirmed |
| C-003 | L. Ye et al., Hopping frustration-induced flat band and strange metallicity in a kagome metal, Nature Physics 20, 610 (2024) | full_text | confirmed |
| C-004 | J.-X. Yin et al., Negative flat band magnetism in a spin-orbit-coupled correlated kagome magnet, Nature Physics 15, 443 (2019) | full_text | confirmed |
| C-005 | D. Sutter et al., Orbitally selective breakdown of Fermi liquid quasiparticles in Ca1.8Sr0.2RuO4, Physical Review B 99, 121115 (2019) | full_text | confirmed |
| C-006 | D. F. Liu et al., Direct observation of the spin-orbit coupling effect in magnetic Weyl semimetal Co3Sn2S2, npj Quantum Materials 7, 11 (2022) | full_text | confirmed |
| C-007 | A. Rossi et al., Electronic structure and topology across Tc in magnetic Weyl semimetal Co3Sn2S2, arXiv:2105.08265 (2021) | full_text | confirmed |
| C-008 | I. Belopolski et al., Signatures of Weyl Fermion Annihilation in a Correlated Kagome Magnet, Physical Review Letters 127, 256403 (2021) | full_text | confirmed |
| C-009 | J.-R. Soh et al., Magnetic structure of the topological semimetal Co3Sn2S2, Physical Review B 105, 094435 (2022) | full_text | confirmed |
| C-010 | H. Sun and Q. Liu, Boosting the intrinsic anomalous Hall effect through a topological phase transition in the magnetic Weyl semimetal Co3Sn2S2, Physical Review B 107, 205138 (2023) | abstract | confirmed |
| C-011 | E. Liu et al., Giant anomalous Hall effect in a ferromagnetic kagome-lattice semimetal, Nature Physics 14, 1125 (2018) | abstract | confirmed |
| C-012 | J. A. Sobota, Y. He and Z.-X. Shen, Angle-resolved photoemission studies of quantum materials, Reviews of Modern Physics 93, 025006 (2021) | full_text | confirmed |
| C-013 | D. W. Tam et al., Noncollinear kagome magnet driven by giant antisymmetric exchange, Nature Communications (2026) | full_text | confirmed |
| C-014 | Z. Guguchia et al., Tunable anomalous Hall conductivity through volume-wise magnetic competition in a topological kagome magnet, Nature Communications 11, 559 (2020) | full_text | confirmed |
| C-015 | S. A. Sreedhar et al., Mesoscale variations of the chemical and electronic landscape on the surface of the Weyl semimetal Co3Sn2S2 visualized by ARPES and XPS, Physical Review B 112, 245154 (2025) | full_text | confirmed |
| C-016 | Y. Xu et al., Electronic correlations and flattened band in magnetic Weyl semimetal candidate Co3Sn2S2, Nature Communications 11, 3985 (2020) | full_text | confirmed |
| C-017 | M. Kang et al., Topological flat bands in frustrated kagome lattice CoSn, Nature Communications 11, 4004 (2020) | abstract | confirmed |
| C-018 | J. Huang et al., Non-Fermi liquid behavior in a correlated flatband pyrochlore lattice, arXiv:2311.01269 (2023) | abstract | confirmed |

## Appendix C: Limits of this review

- Supplementary Figs. S1-S8 were not supplied with the preprint; five claims are Cannot Evaluate for that reason (B-06, C-06, C-07, D-05, D-06), one because its data are not shown (B-01) and one because its source could not be read in full (D-03).
- Refs. [9], [10], [24] and [25] and the CuV2S4 study [C-018] were read as abstracts only; ref. [8] in full only as its preprint. Citation verification counts an abstract as opened.
- Values read from figures carry the stated reading uncertainties; no raw data were available.
- References not on the reading list were checked for record only.
- The authors could not be asked for material.
