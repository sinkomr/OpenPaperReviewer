# Review of "Resonantly-enhanced Raman response in graphene-capped bismuthene on SiC"

| | |
|---|---|
| Paper | arXiv:2608.01961v2 |
| Notices on the paper | none found |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports ex situ Raman spectroscopy of graphene-capped bismuthene on SiC. Its central identification holds: a narrow line at 122 cm−1 that is absent from bare SiC, follows the intercalated areas, is independent of analyzer angle and matches the computed bismuthene E mode. The resonance and assignment claims are weaker than written. Most important: the text says the bismuthene mode grows relative to the SiC lines near the excitonic transition, but the paper's own spectra show the 122 cm−1/SiC ratio lower at 1.58 eV than at 2.33 eV (by about 10–50%, depending on the fit). What is enhanced at 1.58 eV is a set of weak additional features, whose interlayer, interface and higher-order assignments are tentative.

**In plain language.** The authors show that a laser-based, non-contact measurement can detect a one-atom-thick bismuth layer hidden under graphene. That part is convincing. They also say a particular laser colour makes the bismuth signal much stronger; their own plot shows it is stronger with a different colour, while only some faint extra signals grow.

## 2. What the paper establishes

- The 122 cm−1 line as the bismuthene E mode, with control, map correlation, polarisation and calculation (B-01, B-02, B-06). This is a well-constructed identification.
- Raman mapping of the B peak locates intercalated bismuthene under graphene, ex situ (C-03, C-04, F-02).
- New features appear on the sample at 1.58 eV and not on bare SiC, and they depend strongly on excitation energy (E-03, E-15, E-12).
- The structural and electronic background from the cited work (A-01, D-01, D-02), the symmetry argument for the silent 81 cm−1 mode (B-04), and the narrower 2D line than reported for graphene on SiC (C-02).
- Normalising to the SiC line is a good choice of internal reference.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The stated enhancement is not what Fig. 3a shows (E-01, E-02, E-13)

Lorentzian fits to the digitised Fig. 3a give B/SiC(203 cm−1) integrated-area ratios of about 0.82 (1.58 eV), 1.47 (2.33 eV) and 0.21 (2.71 eV), and peak-height ratios of 1.00, 1.61 and 0.19; at 1.16 eV the ratio is about 0.1. Other line shapes and baselines change the values, but in all of them the main line is stronger relative to SiC at 2.33 than at 1.58 eV (E-01). The weak features are enhanced at 1.58 eV (S1/SiC from roughly 0.1 to 0.57), so "strong enhancement" holds for them only (E-02). The further conclusion that the enhancement is "governed by resonant optical absorption" rests on comparing 1.58 with 2.71 eV, against a calculated spectrum of uncapped, undoped bismuthene with no measured absorption (E-13). A table of fitted ratios and a finer excitation profile would settle it.

![Fig. 3a: compare the height of the 122 cm-1 line with the SiC line at 203 cm-1 in the 1.58 eV (pink) and 2.33 eV (green) spectra](figures/fig3a.png)

*What to look at: the B peak against the SiC peak at 1.58 and 2.33 eV. From Fig. 3a of Gehrig et al., arXiv:2608.01961v2; CC BY 4.0; cropped and downscaled.*

#### I-2: Interlayer and interface assignments are not established (E-07, E-10, F-03)

The graphene–bismuthene breathing mode is computed at 84 cm−1 and said to match a feature at 82 cm−1. The 1.58 eV peak labelled S1 sits near 78 cm−1, and the 2.33 eV feature is a broad hump from about 70 to 86 cm−1. The model keeps graphene unstrained in a 2×2 on √3×√3 cell; with the measured 13:6 registry [C-001] this compresses Bi/SiC by about 7.7% (E-07). The only Bi–SiC interface assignment (S3, 103 cm−1) is a suggestion based on frequency proximity to a mostly SiC-character mode (E-10). The claim of access to interlayer coupling depends on both (F-03). Crossed and parallel polarisation at 1.58 eV, and a low-strain, slab-converged calculation, would test them.

#### I-3: Higher-order origin is not shown (E-08, E-09)

S4–S6 lie above the bismuthene one-phonon range, so extra peaks there are real, but no overtone or combination is matched and the two-phonon comparison is in material that was not available (E-08). The statement that S2 and S4–S7 "cannot be attributed to single-phonon scattering" is not demonstrated; S2 (83 cm−1) lies next to one-phonon energies the paper itself computes (81 and 84 cm−1) (E-09). Temperature dependence, which the paper names as needed, and the full calculated Γ spectrum would settle it.

## 4. Minor and cosmetic points

- B-07: absence on graphene/SiC rests on a source that could not be read beyond its abstract; no own spectrum.
- B-03: "negligible influence" of graphene holds for the E mode, not interlayer modes.
- B-05: few-layer Ga has shear modes of its own according to the abstract of [20] [C-003].
- C-01: the D-peak region is not shown; 26 cm−1 is good, not exceptional [C-006].
- C-02: narrower than graphene on SiC [C-007]; the comparison with other intercalation systems rests on [34], [35] [C-008, C-009], which could not be checked.
- C-05, C-06, C-07, C-08, E-11: evidence is in Supporting Information that is not with the preprint.
- C-06: the quoted 5 cm−1 width differs from 2.4–3.3 cm−1 in the single spectra; no resolution is stated.
- D-03: 1.23 eV is a calculated and 1.63 eV a measured value [C-005]; the plotted peaks are at 1.18 and 1.59 eV.
- E-04, E-06: the explanations for the missing B mode at 1.16 eV are untested; ω^4 applies to SiC too.
- E-05: a weak excess at 122.5 cm−1 over the reference suggests the B mode is very weak rather than absent.
- E-14: exciton mediation is one candidate, as the paper says.
- F-01: ex situ Raman confirmation of intercalation already exists for indenene [C-002].
- F-04: scalability is asserted without throughput data.
- Wording: SiC line "around 210 cm−1" (203 plotted); STEM/STM described as carried out, caption says reproduced from [7]; the arXiv listing abstract still says "E2g" and "unambiguous assignment".

## 6. References

[7] and [33] support their use; [10], [20], [24], [32] support it in part; [22] could not be read beyond the abstract. [10] and [20] were read as abstracts only; [7], [24], [32], [33] as arXiv preprints. No retraction or correction notices were found on the checked records.

## 7. Methods

There is no methods section, so laser power, spot, resolution and integration time are unknown (Topic 1). The SiC normalisation and bare-SiC control are sound (Topics 2, 3). The E-mode calculation agrees with experiment; the graphene-capped model carries a large imposed strain (Topic 4). One mapped area is shown and no sample count is given (Topic 5). Data are on request and the Supporting Information is missing (Topic 6).

## 8. What would settle the open questions

1. Fitted B/SiC and S/SiC ratios at all energies from the same spot, plus points between 1.4 and 2.4 eV. This resolves I-1.
2. Crossed/parallel polarisation of S1–S3 at 1.58 eV. This and item 3 address I-2.
3. Phonons of a low-strain graphene/Bi/SiC cell, with Raman tensors and slab convergence.
4. Temperature dependence of S4–S6, and all calculated Γ modes to 220 cm−1 (I-3).
5. The Supporting Information, methods details and data.

No finding is Critical, so no set is needed to resolve Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: 122 cm−1 is the bismuthene E mode | established |
| C-04: maps give a test of intercalation | established |
| E-02: strong enhancement near the excitonic transition | established in part |
| E-03: additional peaks emerge | established |
| E-08: higher-order features visible | established in part |
| E-10: Bi–SiC interfacial modes visible | established in part |
| E-15: suggests resonant processes | established |
| F-02: ex situ, spatially resolved Raman characterisation | established |
| F-03: access to lattice dynamics and interlayer coupling | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Bi monolayer on T1 sites | 1 | Supported |  | Medium |
| B-01 | 122 cm−1 peak is the bismuthene E mode | 2 | Supported |  | High |
| B-02 | Absent on bare SiC | 1 | Supported |  | High |
| B-07 | Absent on graphene on SiC, per [22] | 1 | Cannot Evaluate | Minor | Medium |
| B-03 | Graphene has negligible influence on phonons | 1 | Partially Supported | Minor | Medium |
| B-04 | 81 cm−1 out-of-plane mode is Raman inactive | 1 | Supported |  | Medium |
| B-05 | In and Ga have no distinct intrinsic optical modes | 1 | Partially Supported | Minor | Medium |
| B-06 | B peak is independent of analyzer angle | 1 | Supported |  | High |
| C-01 | No D peak and 26 cm−1 2D width show excellent quality | 1 | Partially Supported | Minor | Medium |
| C-02 | Narrower than graphene on SiC and other intercalation systems | 1 | Partially Supported | Minor | Medium |
| C-03 | G, 2D and B maps correlate | 1 | Supported |  | High |
| C-04 | Maps give a robust test of intercalation and uniformity | 2 | Supported |  | Medium |
| C-05 | B frequency shows no spatial variation | 1 | Cannot Evaluate | Minor | High |
| C-06 | B FWHM about 5 cm−1, constant | 1 | Cannot Evaluate | Minor | Medium |
| C-07 | Small residual strain and electron doping | 1 | Cannot Evaluate | Minor | High |
| C-08 | B mode persists after months | 1 | Cannot Evaluate | Minor | High |
| D-01 | Massive Dirac cone and Rashba splitting at K | 1 | Supported |  | Medium |
| D-02 | Hole doping of the bismuthene | 1 | Supported |  | High |
| D-03 | Exciton energies 1.23 and 1.63 eV | 1 | Partially Supported | Minor | High |
| E-01 | B mode grows relative to SiC under resonance | 2 | Contradicted | Major | High |
| E-02 | Strong enhancement near the excitonic transition | 2 | Partially Supported | Major | High |
| E-03 | Additional peaks emerge | 2 | Supported |  | High |
| E-04 | Hole doping suppresses the A-exciton resonance | 2 | Unsupported | Minor | Medium |
| E-05 | B mode absent at 1.16 eV | 1 | Partially Supported | Minor | Medium |
| E-06 | ω^4 makes intrinsic modes undetectable in the infrared | 1 | Unsupported | Minor | High |
| E-07 | Computed 84 cm−1 breathing mode explains the 82 cm−1 feature | 2 | Unsupported | Major | Medium |
| E-08 | Higher-order phonon features become visible | 2 | Partially Supported | Major | Medium |
| E-09 | S2 and S4–S7 cannot be single-phonon | 2 | Unsupported | Major | Medium |
| E-10 | Bi–SiC interfacial modes become visible | 2 | Partially Supported | Major | Medium |
| E-11 | Double resonance near K and M dominates | 2 | Cannot Evaluate | Minor | High |
| E-12 | No higher-order modes at 2.71 eV | 1 | Supported |  | Medium |
| E-13 | Enhancement follows absorption, not the joint density of states | 2 | Unsupported | Major | High |
| E-14 | Tentative exciton-mediated scattering | 2 | Unsupported | Minor | Medium |
| E-15 | Extra peaks suggest resonant processes | 1 | Supported |  | Medium |
| F-01 | Confirming encapsulation still needs UHV | 1 | Partially Supported | Minor | Medium |
| F-02 | Ex situ, rapid, non-destructive, spatially resolved Raman | 1 | Supported |  | Medium |
| F-03 | Raman gives lattice dynamics and interlayer coupling | 2 | Partially Supported | Major | Medium |
| F-04 | Powerful and scalable approach | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Gehrig et al. 2025 [7] (arXiv preprint) | full_text | confirmed |
| C-002 | Schmitt et al. 2024 [10] | abstract | confirmed |
| C-003 | He et al. 2022 [20] | abstract | confirmed |
| C-004 | Wetherington et al. 2021 [22] | abstract | confirmed |
| C-005 | Syperek et al. 2022 [24] (arXiv preprint) | full_text | confirmed |
| C-006 | Neumann et al. 2015 [32] (arXiv preprint) | full_text | confirmed |
| C-007 | Lee et al. 2008 [33] (arXiv preprint) | full_text | confirmed |
| C-008 | Mamiyev et al. 2025 [34] | abstract | unverified |
| C-009 | Shtepliuk et al. 2019 [35] | metadata | unverified |
| C-010 | Loudon 1964 [44] | metadata | unverified |
| C-011 | Guo et al. 2015 [46] | metadata | unverified |
| C-012 | Sotgiu et al. 2026 [47] | metadata | unverified |
| C-013 | Raja et al. 2017 [48] | metadata | unverified |
| C-014 | Tebbe et al. 2023 [49] | metadata | unverified |
| C-015 | Hill et al. 2017 [50] | metadata | unverified |

## Appendix C: Limits of this review

- The Supporting Information was not available (not in the PDF, no ancillary files, no published version known).
- [10], [20], [22] were read as abstracts only; [22]'s full text is paywalled. [7], [24], [32], [33] were read as preprints. [34] was read as an abstract only and [35], [44], [46]–[50] were not opened; they are listed as unverified (C-008 to C-015), and what the paper takes from them is not confirmed here.
- Raman ratios and positions come from the reviewer's digitisation of the published raster of Fig. 3a (positions about ±0.5–1 cm−1; ratios depend on line shape and baseline, by up to a factor of two at 1.58 eV, though their order between 1.58 and 2.33 eV does not change); the authors' data were not available.
- Background statements on Bi metal modes, graphite-like force constants and Raman selection rules are the reviewer's judgement, not checked against sources.
