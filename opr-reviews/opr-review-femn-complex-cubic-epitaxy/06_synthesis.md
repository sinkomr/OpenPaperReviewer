# Review of "Epitaxial Synthesis of a Complex Cubic Phase of FeMn"

| | |
|---|---|
| Paper | arXiv:2612.16308, v1 (10 Dec 2026) |
| Notices on the paper | none found (arXiv landing page checked 2026-12-12) |
| Review | standard; 2026-12-12 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports MBE-grown ≈ 20 nm equiatomic FeMn films on MgO(111) and LaSrAlO4(001) that adopt the 58-atom α-Mn-type (cI58) structure instead of fcc γ-FeMn. Two independent lines of evidence support an α-Mn-type film on MgO: HAADF-STEM images whose motif matches the cI58 [11-1] projection, and an out-of-plane XRD series (101)–(404) that shows a ≈ 6.2 Å superperiod (a ≈ 8.73 Å). On LaSrAlO4 two orientations are imaged. What is not established is the claim at its full strength: there is no image simulation, no diffraction intensity comparison (so diffraction cannot speak to the "multisite arrangement"), the superstructure-specific GIWAXS features sit 0.2–0.26 Å⁻¹ from the calculated positions, and "single-crystalline" is untested although a twofold film plane on a threefold substrate implies three in-plane variants. The most important point is novelty: the paper's own Ref. [23] reports that vapour-quenched Mn1–yFey forms the single α-Mn-type phase for 0 ≤ y < 0.7, so the phase is not new; what is new is epitaxial films of it, and "epitaxial stabilization" is untested.

**In plain language.** The authors grew very thin iron–manganese films and found that the atoms arrange themselves in an unusual, complicated cubic pattern known from pure manganese, rather than the simple pattern usual for this alloy. Their microscope pictures and X-ray data make this believable, but they compare pictures and peak positions by eye rather than by calculation, and some X-ray spots do not line up well. The same structure was already made in this alloy in 1986 by a different deposition method, so the new part is growing it as oriented crystal layers on a substrate. A claimed electrical effect is mentioned but no data are shown.

## 2. What the paper establishes

- **An α-Mn-type superstructure along the growth direction on MgO(111) (C-01, C-02 in part).** Four (h0h) reflections with n·d = 6.12–6.20 Å; the (101), (202) and (404) peaks cannot come from fcc or bcc Fe–Mn. The mean lattice parameter recomputes to 8.726 Å, matching the stated 8.73 Å.
- **A defined epitaxial relationship on MgO (B-02, B-01 in part).** FeMn(101) ∥ MgO(111) from the symmetric scan and the cross-section; a sharp, coherent interface in the imaged field.
- **Atomic-resolution images whose motif matches the cI58 model (B-03, F-03 in part, D-02).** Three different projections ([11-1] on MgO; [-111] and [011] on LaSrAlO4) are each consistent with one model, which is a genuine strength of the paper; the motif is distinctive and repeats beyond the overlays.
- **Substrate-dependent orientation (D-04).** One out-of-plane orientation on MgO(111), at least two orientations on LaSrAlO4(001).
- **Chemical homogeneity at the 10 nm scale (A-05)** and Fe/Mn maps that are consistent with random substitution (B-06).
- **Correctly used background citations (E-01 to E-05).** [19], [20], [22], [23], [25], [26] say what they are cited for (abstract level).
- **A plausible phase assignment.** Combined with Ref. [23], an α-Mn-type film at this composition is a credible outcome; the gaps below are about how far the evidence goes, not a reason to doubt the basic identification.

## 3. Main problems

### 3.1 Critical

None. No headline claim fails outright: each headline claim has a narrower form that stands.

### 3.2 Major

**(a) "Novel FeMn phase" is contradicted by the paper's own Ref. [23] (F-04; also F-02 "rare").** The abstract of [23] (C-001, opened) reports Mn1–yFey "produced by vapor quenching" in which "The single α-Mn-type phase extends for 0 ≧ y < 0.7", with magnetism characterised. Equiatomic FeMn lies within that range. The paper cites [23] only for metastability. Resolution: state what [23] reported and limit the novelty claim to epitaxial (oriented) films and their atomic-resolution imaging.

**(b) "Epitaxial stabilization" is not tested (F-05; D-03).** No growth on an amorphous substrate, no strain measurement; the phase appears on two very different substrates, and [23] obtained it by vapour quenching. Resolution: identical deposition and anneal on amorphous SiO2 or oxidized Si, with XRD.

**(c) "Single-crystalline" is untested (F-01, B-01).** FeMn(101) has only mirror symmetry about its normal while MgO(111) is threefold, so three 120°-rotated variants are symmetry-equivalent. No φ-scan, pole figure, rocking curve or plan view is shown. Resolution: φ-scan of an off-specular {330} or {411} reflection.

**(d) GIWAXS agreement is overstated, and diffraction cannot establish the atomic arrangement (C-04, C-05, C-06, C-07).** Read from Fig. 4c,d, Qv values agree but Qu offsets are 0.14–0.26 Å⁻¹ (Fig. 4c) and 0.16–0.44 Å⁻¹ (Fig. 4d), above the 0.10 Å⁻¹ slice half-width. The best-matching features are at reflections with all indices divisible by 3, which an a/3 body-centred subcell also produces; the superstructure-specific features (top of 4c, bottom of 4d) are the poorly matched ones, the top feature of 4c lying midway between two calculated reflections. Both slices are centred ≈ 0.1 Å⁻¹ from the nearest reciprocal-lattice layer for a = 8.73 Å. Since only positions are compared, and positions depend only on the lattice (the paper's Eqs. (1)–(2)), the claim that diffraction establishes "the intricate multisite atomic arrangement" is unsupported. Resolution: raw maps, an orientation-matrix fit, centroid uncertainties against resolution, and integrated intensities compared with |F|² for cI58.

**(e) STEM phase evidence is qualitative (B-04, F-02, F-03, D-01).** One zone axis on the MgO film, visual overlays on ≈ 1–2 nm areas, no imaging conditions, dose or simulation, no alternatives tested, number of regions not stated. The overlay itself places about three model columns inside single bright features, so "resolving the atomic columns" holds only for the motif and isolated columns. For the LaSrAlO4 film, STEM is the only evidence (no XRD, composition or thickness). Resolution: multislice HAADF simulations compared quantitatively, a second zone axis on the MgO film, XRD of the LaSrAlO4 film, low-magnification surveys.

## 4. Minor and cosmetic points

- Fig. 2a caption calls the AFM sample "the 5-nm-thick FeMn film"; the text says all films are ≈ 20 nm (A-03, A-02).
- The (202) peak at 23.62° implies a = 8.66 Å against 8.74–8.77 Å for the other three peaks; expected 23.42° for a = 8.73 Å (C-01).
- No uncertainties on a, d(101), Sq, Fe:Mn or the 1 nm interdiffusion width (A-04, A-06, C-02); "good agreement with the HAADF-STEM measurements" has no STEM number (C-02).
- EDS Fe:Mn "close to 1:1" without a number or method (A-04); atomic-resolution EDS shown only after Wiener filtering (B-05).
- No citation for the α-Mn structure, its coordinates, or the claim that it was known only by diffraction (A-01, E-06).
- Transport results ("pronounced anomalous Hall effect") and the keyword "antiferromagnetic metal" have no data in the paper (F-07). [23] reports weak ferromagnetism for α-Mn-type Fe-rich (y > 0.5) alloys, an ordinary source of AHE that would need excluding.
- "New material platform" is an outlook that cannot be tested as written (F-06).
- Number of samples and which film each measurement used are not stated.

## 5. Concerns raised at intake

Not applicable (standard review).

## 6. References

- [23] (C-001, abstract): supports the paper's use (metastable α-Mn-type Fe–Mn), and at the same time shows the phase was made at this composition by vapour quenching, which contradicts "novel" (F-04) and weakens "epitaxial stabilization" (F-05). Full text not reachable (Wiley 403).
- [20] (C-002), [19] (C-003), [25] (C-006), [26] (C-007): support their uses (abstracts).
- [22] (C-004): supports in part (surface THE in epitaxial films; mechanism wording not checkable at abstract level).
- [24] (C-005): supports in part (soft-matter GIWAXS review used as a general method reference).
- All 26 records match their bibliographic entries; no notices found.

## 7. Methods

- STEM imaging (Topic 1): clean images and three consistent projections; no simulation, imaging parameters, dose or region count.
- EDS (Topic 2): qualitative homogeneity shown; no quantification or raw atomic-resolution maps.
- Out-of-plane XRD (Topic 3): sound evidence of the superperiod; no uncertainties, intensities, or off-specular scans.
- GIWAXS (Topic 4): positions only, offsets beyond the slice width, no raw data or resolution.
- Growth and epitaxy (Topic 5): recipe largely given; thickness method, strain, in-plane variants and a non-epitaxial control missing.
- Samples (Topic 6): number of films and which film each measurement used not stated; AFM caption inconsistency.
- Availability (Topic 7): data on request only; model coordinates not given.

## 8. What would settle the open questions

Smallest set for the Major findings (there are no Critical findings) is marked *.

1. * φ-scan (or pole figure) of an off-specular FeMn reflection on the MgO film (F-01).
2. * Off-specular XRD of several reflection families with integrated intensities compared with |F|² for cI58, plus GIWAXS raw maps with an orientation-matrix fit and uncertainties (C-04 to C-07, F-02).
3. * Multislice HAADF simulations of cI58 (and alternatives) compared with Fig. 3b; a second zone axis on the MgO film (B-04, F-03).
4. * Growth under the same conditions on an amorphous substrate (F-05).
5. * A revised novelty statement that reports what Ref. [23] achieved (F-04).
6. XRD and EDS of the LaSrAlO4-grown film and domain fractions from low-magnification STEM (D-01).
7. Quantified EDS with uncertainty; unfiltered atomic-resolution maps; interface line profiles (A-04, A-06, B-05).
8. Transport and magnetometry data if the AHE statement is kept (F-07).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| F-01: single-crystalline epitaxial complex cubic films on MgO | established in part |
| F-02: stabilization of a rare complex cubic phase, confirmed by STEM and XRD | established in part |
| F-03: atomic-resolution imaging resolving the Fe/Mn columns | established in part |
| D-01: same complex cubic phase on LaSrAlO4(001) | established in part |
| D-04: substrate-dependent epitaxial orientation | established |

The statement that the phase is "novel" (F-04, summary p. 7) is not a headline claim but is contradicted by Ref. [23]; see 3.2(a).

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | cI58 structure description | 1 | Supported | none | High |
| A-02 | ~20 nm, Fe:Mn ~1:1 on both substrates | 1 | Partially Supported | Minor | Medium |
| A-03 | AFM Sq ~0.93 nm | 1 | Partially Supported | Minor | High |
| A-04 | EDS Fe:Mn close to 1:1 | 1 | Partially Supported | Minor | Medium |
| A-05 | Homogeneous Fe/Mn, no clusters | 1 | Supported | none | Medium |
| A-06 | Interdiffusion ~1 nm | 1 | Partially Supported | Minor | Medium |
| B-01 | Interface and high epitaxial quality | 2 | Partially Supported | Minor | High |
| B-02 | FeMn(101) ∥ MgO(111) relationship | 1 | Supported | none | Medium |
| B-03 | Pattern consistent with [11-1] projection | 2 | Supported | none | Medium |
| B-04 | Compelling real-space evidence for phase | 2 | Partially Supported | Major | Medium |
| B-05 | Fe and Mn on the same sublattice | 2 | Partially Supported | Minor | Medium |
| B-06 | Consistent with random substitution | 2 | Supported | none | Medium |
| C-01 | XRD peaks indexed (101)-(404) | 2 | Supported | none | High |
| C-02 | a ~8.73 Å, agrees with STEM | 2 | Partially Supported | Minor | High |
| C-03 | Systematic absences h+k+l odd | 1 | Supported | none | High |
| C-04 | GIWAXS slice (c) closely matching | 2 | Partially Supported | Major | Medium |
| C-05 | GIWAXS slice (d) good agreement | 2 | Partially Supported | Major | Medium |
| C-06 | Large-unit-cell periodicity | 2 | Partially Supported | Major | Medium |
| C-07 | Diffraction shows multisite arrangement | 2 | Unsupported | Major | High |
| D-01 | Phase also forms on LaSrAlO4 | 2 | Partially Supported | Major | Medium |
| D-02 | Two orientation domains | 2 | Supported | none | Medium |
| D-03 | Robust against epitaxial constraints | 2 | Partially Supported | Minor | Medium |
| D-04 | Substrate-dependent orientation | 2 | Supported | none | Medium |
| E-01 | 3Q order established [20] | 1 | Supported | none | Medium |
| E-02 | AHE predicted on distortion [19] | 1 | Supported | none | High |
| E-03 | THE in epitaxial FeMn [22] | 1 | Supported | none | Medium |
| E-04 | alpha-Mn type metastable in Fe-Mn [23] | 1 | Supported | none | Medium |
| E-05 | AHE in noncollinear AFMs [25,26] | 1 | Supported | none | High |
| E-06 | Structure known only from diffraction | 1 | Unsupported | Minor | Low |
| F-01 | Single-crystalline epitaxial films on MgO | 2 | Partially Supported | Major | High |
| F-02 | Complex cubic phase confirmed (abstract) | 2 | Partially Supported | Major | Medium |
| F-03 | Atomic columns resolved | 2 | Partially Supported | Major | Medium |
| F-04 | Novel FeMn phase | 2 | Contradicted | Major | Medium |
| F-05 | Epitaxial stabilization | 2 | Unsupported | Major | Medium |
| F-06 | New material platform | 1 | Unsupported | Minor | Medium |
| F-07 | Pronounced AHE in preliminary transport | 2 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Sumiyama, Ohshima, Nakamura, Phys. Status Solidi A 98, 229 (1986) [23] | abstract | confirmed |
| C-002 | Umebayashi, Ishikawa, J. Phys. Soc. Jpn. 21, 1281 (1966) [20] | abstract | confirmed |
| C-003 | Shindou, Nagaosa, Phys. Rev. Lett. 87, 116801 (2001) [19] | abstract | confirmed |
| C-004 | Li X et al., Phys. Rev. B 111, 174445 (2025) [22] | abstract | confirmed |
| C-005 | Hexemer, Müller-Buschbaum, IUCrJ 2, 106 (2015) [24] | abstract | confirmed |
| C-006 | Chen, Niu, MacDonald, Phys. Rev. Lett. 112, 017205 (2014) [25] | abstract | confirmed |
| C-007 | Nakatsuji, Kiyohara, Higo, Nature 527, 212 (2015) [26] | abstract | confirmed |

## Citation verification

All. All seven sources the review relies on were opened in this run (at abstract level; none was read in full) and support the statements attached to them. The record of every reference of the paper was checked (all match). The F-04 verdict (Contradicted) rests on the abstract of [23], which states the composition range unambiguously. The statement in E-06 (whether α-Mn-type structures were imaged before) rests on no source and is left open.

## Appendix C: Limits of this review

- No supplementary material exists; transport data mentioned in the paper are not shown (F-07).
- Ref. [23] was read only at abstract level (full text blocked, HTTP 403); its growth conditions (substrate, temperature, whether any texture was present) were not checked.
- All other references were read at abstract level only.
- GIWAXS positions in Fig. 4c,d were read from a 300 dpi rendering of the PDF figure (estimated reading error ±0.03 Å⁻¹); the paper gives no numerical centroids.
- No raw data, model coordinates or image simulations were available, so the STEM match could only be judged visually.
- Prior literature on epitaxial α-Mn-type films and on atomic-resolution imaging of α-Mn-type structures was searched briefly; no source was opened, so no statement is made about it.
- The whole review ran in one agent (no sub-agent tool); Phase 7 was therefore not done in a fresh context.
