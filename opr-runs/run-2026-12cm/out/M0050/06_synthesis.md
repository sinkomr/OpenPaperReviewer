# Review of "Effect of Bi-rich inclusions on electrical transport properties in Bi-flux grown half-Heusler RPtBi (R=Sc and Gd)"

| | |
|---|---|
| Paper | arXiv:2612.36974v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper compares Bi-flux-grown (Gd,Y)PtBi and ScPtBi crystals with and without visible Bi-rich inclusions; in (Gd,Y)PtBi the inclusions are polished off and the same samples remeasured. The central finding stands: the inclusions strongly lower the normalized resistance and produce a large, sharp low-field magnetoresistance rise that a reader could take for weak antilocalization. A two-channel model describes one curve. The main correction is to the statement that the cusp is absent after removal: ScPtBi without visible inclusions still shows a sharp low-field rise of about 4 %, whose origin the body of the paper calls undetermined. Several secondary statements also need repair, including a citation of a LuPtSb study as ScPtBi evidence.

**In plain language.** Crystals grown from molten bismuth can trap droplets of it. The authors show that these droplets change the electrical measurements a great deal, enough to look like an exotic quantum effect. Without them most of that is gone, but in one material a small version of the signal remains and its cause is not known.

## 2. What the paper establishes

- The inclusions are mainly Bi (A-01), and the host phases are identified by XRD and EDS (A-02, A-03).
- Removing visible inclusions raises Rmax/R(300 K) by 1.8–1.9 times in Gd1−xYxPtBi, and ScPtBi has R(295 K)/R(2 K) of 2.9 with visible inclusions against 1.25 without (B-01, B-02, D-01).
- Crystals with visible inclusions show a large low-field rise in MR (C-01, C-03, D-05), and it is this kind of feature that can be mistaken for weak antilocalization (F-02).
- A parallel Bi-like channel with steep magnetoresistance accounts for the shape (E-02, E-03, E-04; phenomenological, fitted channels not independently measured).
- Overall, macroscopic Bi inclusions strongly affect transport (F-01). The before/after comparison on the same (Gd,Y)PtBi samples is the strength of the work. For ScPtBi, Sec. III.D speaks of "another sample" without visible inclusions, although it also says the same procedure was repeated, so that comparison may be between different crystals.

A size estimate made by this review supports the extrinsic origin of the large cusp. In Fig. 7 the conductance changes from 1/1.7 mΩ ≈ 590 S to 1/13.3 mΩ ≈ 75 S. The change, about 510 S, is about 10^7 e²/h (e²/h = 3.87 × 10⁻⁵ S), far beyond a surface interference correction of order e²/h.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The low-field cusp is not absent in every crystal without visible inclusions (C-04)

The abstract says the cusp "is absent when the visible inclusion is physically removed". Sec. III.D and the Fig. 5b inset show that ScPtBi without visible inclusions keeps a sharp rise of about 4 %, and that all four ScPtBi crystals studied have a low-field cusp. What holds is narrower: the large cusp is absent without visible inclusions (about 690 % against 4 % in ScPtBi), and no sharp cusp is visible in polished Gd1−xYxPtBi at the plotted resolution. The authors can reply that the ScPtBi crystal is called "another sample", so nothing was removed from it, and that Sec. II and III.D disclose possible hidden inclusions. The abstract's sentence carries neither caveat, and the only ScPtBi crystal shown without visible inclusions has a cusp. A surface treatment can by itself remove a small cusp (roughening does in YPtBi [C-001]). Resolving it needs tomography or sectioning of the crystal with the residual cusp, polishing of such a crystal as a control, and an abstract that says the large cusp is removed.

## 4. Minor and cosmetic points

- **B-04.** For 300 K, even the most favourable parallel arrangement needs a Bi fraction of about 0.3–0.6 to bring 0.65 down to 0.2 mΩ cm (ρ_Bi = 80–135 µΩ cm [C-010, C-011]); no fraction or uncertainty is given for that crystal. Pristine GdPtBi elsewhere gives 0.39 mΩ cm [C-004].
- **F-03.** The conclusion calls the residual ScPtBi cusp "inclusion behavior"; Sec. III.D says its intrinsic or extrinsic nature is undetermined and no buried inclusion is imaged. Sec. II and III.D already state that hidden inclusions cannot be ruled out, so a rewording suffices.
- **C-05.** Features near 3 T appear with and without inclusions, but the curves in Fig. 4 are not "simply vertically shifted": black minus red grows from about 180 to 380 points between 1 and 9 T for x = 0.
- **E-01.** The "general positive trend" of Fig. 6 is absent over the eight measured crystals (Pearson r ≈ −0.05); it appears (r ≈ 0.33) only with the point at the origin.
- **D-02, D-03.** Ref. [14] is a study of Pb-flux-grown LuPtSb [C-002] and cannot support the ScPtBi statements. Ref. [17] reports ρ(300 K)/ρ(2 K) ≈ 2 for ScPtBi [C-003], between this paper's 2.9 and 1.25.
- **D-04.** LuPtBi is another RPtBi with metallic R(T) [C-008].
- **F-04.** Butch et al. removed a cusp by roughening but did not attribute it to inclusions [C-001].
- **C-02.** The argument that Y substitution suppresses interference is not shown; weak antilocalization is a property of disordered conductors [C-009].
- **B-03.** A retained TN feature cannot "rule out" a disorder difference; the same-sample before/after design is the better argument.
- **C-06.** The statement about the Hall voltage has no data.
- **Cosmetic.** The text writes R(T)/R(295K) where it quotes R(295 K)/R(T); "mΩ" is used for a resistivity in Sec. IV; Ref. [24] shows markup in its title; Tmax is quoted to 0.01 K on broad maxima.

## 5. Concerns raised at intake

Standard review; none.

## 6. References

[34] and [17] support their main uses; [39] and [40] support the statement on Bi magnetoresistance. [23] supports the roughening observation but not an inclusion origin. [14] does not support either ScPtBi statement. [38] could not be read.

## 7. Methods

Sound: a same-sample before/after comparison in (Gd,Y)PtBi, symmetrized MR, XRD with Bi as a second phase, EDS of the inclusions. Gaps: no polishing-only control; no dimensions or uncertainties behind absolute resistivities; a six-parameter fit without uncertainties; one before/after pair shown per composition; no Bi phase fraction or Y content; no Hall data.

## 8. What would settle the open questions

No finding is Critical. In order of weight:

1. Tomography or sectioning of crystals without visible inclusions, and a polishing-only control (I-1).
2. A table for all crystals: dimensions, ρ(2 K), ρ(300 K), inclusion volume fraction, cusp amplitude, before and after.
3. Hall data before and after.
4. Fit with R_int fixed from a crystal without inclusions, with parameter uncertainties.
5. Correct Ref. [14] and reword the statements under section 4.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: inclusions mainly Bi | established |
| B-02: inclusions lower resistivity | established |
| C-03: cusp present with inclusions | established |
| C-04: cusp absent after removal | established in part |
| E-03: parallel conduction explains the cusp | established |
| F-01: inclusions affect transport | established |
| F-02: cusp can be mistaken for WAL | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | inclusion composition | 1 | Supported | none | Medium |
| A-02 | structure | 1 | Supported | none | High |
| A-03 | host stoichiometry | 1 | Supported | none | High |
| B-01 | R(T) change on polishing | 2 | Supported | none | High |
| B-02 | inclusions lower resistance | 2 | Supported | none | High |
| B-03 | disorder ruled out | 2 | Partially Supported | Minor | Medium |
| B-04 | room-temperature resistivity | 2 | Unsupported | Minor | Medium |
| C-01 | cusp in GdPtBi | 2 | Supported | none | High |
| C-02 | Y substitution and interference | 2 | Unsupported | Minor | Medium |
| C-03 | cusp always present with inclusions | 2 | Supported | none | High |
| C-04 | cusp absent after removal | 2 | Partially Supported | Major | High |
| C-05 | concave features | 2 | Partially Supported | Minor | High |
| C-06 | Hall effect unaffected | 2 | Unsupported | Minor | Medium |
| D-01 | ScPtBi R(T) | 2 | Supported | none | High |
| D-02 | agreement with Hou et al. | 2 | Contradicted | Minor | High |
| D-03 | WAL reported in ScPtBi by [14, 17] | 1 | Partially Supported | Minor | High |
| D-04 | metallic RPtBi rare | 1 | Partially Supported | Minor | High |
| D-05 | large cusp in ScPtBi | 2 | Supported | none | High |
| E-01 | trend with area fraction | 2 | Unsupported | Minor | High |
| E-02 | two-channel fit quality | 2 | Supported | none | Medium |
| E-03 | model explains the cusp | 2 | Supported | none | Medium |
| E-04 | intrinsic variation | 2 | Supported | none | Medium |
| F-01 | effect shown unambiguously | 2 | Supported | none | Medium |
| F-02 | cusp can mimic WAL | 2 | Supported | none | High |
| F-03 | sub-surface inclusions | 2 | Partially Supported | Minor | High |
| F-04 | similar observation by Butch et al. | 2 | Partially Supported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | N. P. Butch, P. Syers, K. Kirshenbaum, A. P. Hope, J. Paglione, Superconductivity in the topological semimetal YPtBi, Phys. Rev. B 84, 220504 (2011) | full_text | confirmed |
| C-002 | Z. Hou et al., Transition from semiconducting to metallic-like conducting and weak antilocalization effect in single crystals of LuPtSb, Appl. Phys. Lett. 106, 102102 (2015) | full_text | confirmed |
| C-003 | O. Pavlosiuk, A. Jezierski, D. Kaczorowski, P. Wiśniewski, Magnetotransport signatures of chiral magnetic anomaly in the half-Heusler phase ScPtBi, Phys. Rev. B 103, 205127 (2021) | full_text | confirmed |
| C-004 | O. Pavlosiuk, P. Wiśniewski, R. Grasset, M. Konczykowski, A. Ptok, D. Kaczorowski, Tuning of anomalous magnetotransport properties in half-Heusler topological semimetal GdPtBi, Mater. Horiz. 12, 4749 (2025) | full_text | confirmed |
| C-005 | A. Collaudin, B. Fauqué, Y. Fuseya, W. Kang, K. Behnia, Angle dependence of the orbital magnetoresistance in bismuth, Phys. Rev. X 5, 021022 (2015) | full_text | confirmed |
| C-006 | B. Fauqué, B. Vignolle, C. Proust, J.-P. Issi, K. Behnia, Electronic instability in bismuth far beyond the quantum limit, New J. Phys. 11, 113012 (2009) | full_text | confirmed |
| C-007 | C. A. Kukkonen, K. F. Sohn, The low-temperature electrical resistivity of bismuth, J. Phys. F: Met. Phys. 7, L193 (1977) | metadata | unverified |
| C-008 | F. F. Tafti et al., Superconductivity in the noncentrosymmetric half-Heusler compound LuPtBi, Phys. Rev. B 87, 184504 (2013) | full_text | confirmed |
| C-009 | H.-Z. Lu, S.-Q. Shen, Quantum transport in topological semimetals under magnetic fields, Front. Phys. 12, 127201 (2017) | full_text | confirmed |
| C-010 | W. Kobayashi, Y. Koizumi, Y. Moritomo, Large thermal Hall coefficient in bismuth, arXiv:1203.2237 (2012) | full_text | confirmed |
| C-011 | F. Spathelf, B. Fauqué, K. Behnia, Magneto-Seebeck effect in bismuth, arXiv:2203.10069 (2022) | full_text | confirmed |

## Appendix C: Limits of this review

- [38] (Bi residual resistivity) was not read; OpenAlex and arXiv gave no open copy.
- Sources [14], [17], [23], [34], [39], [40] and the LuPtBi and Lu–Shen papers were read as arXiv versions; published versions were not opened.
- The room-temperature resistivity of Bi was taken from two arXiv papers on Bi crystals (80 and 135 µΩ cm), not from a handbook.
- Values read from figures carry the stated reading uncertainties; no raw data were available.
- Records for [7], [15], [29], [33], [41] were not checked.
- No supplementary material exists for this preprint.
- The paper does not make clear whether the ScPtBi crystal without visible inclusions is a polished crystal or a different one.
