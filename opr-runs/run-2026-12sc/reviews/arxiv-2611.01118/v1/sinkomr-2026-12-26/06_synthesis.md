# Review of "Direct imaging of the Ni eg hole orbitals in the bilayer nickelate La2SmNi2O7"

| | |
|---|---|
| Paper | arXiv:2611.01118v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all (published versions of most sources not opened) |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper uses s-core-level non-resonant inelastic x-ray scattering on one La2SmNi2O7 crystal at ambient pressure and room temperature. It reports a Ni 3d hole ratio hz2/hx2−y2 = 0.94 ± 0.06 (stat) +0.08/−0.01 (syst) and concludes that this is well above the filled-bonding-band value 2/3, points to Hund-coupled d8, and supports two-orbital pairing. The measurement, the two-lobed angular pattern and the La-edge reference are solid, and the quoted numbers follow from the stated analysis. The main weakness is that the Ni peak position and width are fixed from spectra near z and imposed on all directions. In this review's refit of data digitised from Fig. S2, the spectra near x prefer a broader peak, and allowing that lowers the ratio to about 0.80–0.85 (lower, but poorly constrained, if a baseline is added). The difference in width is suggestive (about 3% by a permutation test), not proven. Separately, the measurement does not give the strong support it claims for two pairing theories: one assumes fillings corresponding to a ratio of 0.67–0.77, the other leaves the ratio open.

**In plain language.** The experiment maps which of two electron orbitals on nickel holds the "holes". The answer depends on how one signal is fitted, and the paper assumes it has the same shape from every direction. If that is not so, the two orbitals may be less equal than reported. The link to how superconductivity works goes further than this measurement can.

## 2. What the paper establishes

- A clear angular dependence of the Ni M1 intensity with a deep minimum near 45° (C-01): both eg orbitals carry holes.
- The La N4,5 edge is a well-argued internal reference, checked on a Ni-free compound at the same momentum transfer (B-01, B-02).
- Under one common line shape for all directions, hz2/hx2−y2 = 0.94 ± 0.06 (C-04), stable against the listed analysis variants (B-04), with no sign of dxz holes (C-03) and an angular offset consistent with diffraction (C-06).
- The result is compatible with the DMFT ratio 0.87 computed at high pressure (D-03); this also holds with direction-dependent widths when no baseline is added.
- Geometry and arithmetic check out (A-02, A-03, D-07).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The ratio assumes the same Ni line shape for every direction (B-03, C-02, C-04, C-05, D-06, D-11, E-03)

Position (110.76 eV) and FWHM (5.57 eV) come from the sum of spectra at nominal −20° to 30°, almost purely dz2, and are imposed on all 23 spectra (SM 3). The ratio depends strongly on the imposed width (Table S2: 1.33 at 3 eV, 0.83 at 7 eV), and no tested variant lets it differ between directions. A study the paper cites finds the Ni M1 dz2 and dx2−y2 components of La2NiO4 0.9 eV apart [C-002].

Calculation by this review on digitised Fig. S2 data: with a common shape the paper's ratio is reproduced (0.94 ± 0.06). Summed spectra give FWHM 6.15 eV near z and 7.50 eV near x (difference 1.35 ± 0.40 eV). Direction-dependent widths then give 0.84 ± 0.05, and 0.80–0.85 across other groupings, windows and a global fit. With an added baseline the ratio is poorly constrained: a common width gives 1.0 or more, direction-dependent widths 0.8 or less (methods, Topic 2). The data had already been background-subtracted with the fixed shape, so this is not a substitute for a refit of raw spectra. No shift in peak position was seen.

![Summed Ni M1 spectra near z and near x](figures/lineshape_z_vs_x.png)

*What to look at: near x (right) the fixed Gaussian (black) is too tall and too narrow. Redrawn from data digitised from Fig. S2 of Saïman et al., arXiv:2611.01118v1; spectra summed by this review.*

Resolution: refit the raw spectra with position and width free per direction group, or integrate the La- and background-subtracted intensity over a fixed window.

#### I-2: A hole ratio does not fix the Ni d count or the role of Hund coupling (D-04, D-05)

The total number of eg holes is not measured (p. 4), and the paper notes that equal occupation at d7.5 also gives a ratio of 1 "independently of h" (p. 5). So "close to d8 with ligand holes" and "Hund's coupling ... governs the eg occupations" do not follow from the ratio. Both may be true; DMFT and EELS give separate support for charge transfer. An absolute intensity against a Ni2+ reference would test them.

#### I-3: The link to pairing goes beyond the measurement (E-01, E-02)

A normal-state ratio at ambient pressure does not test which orbitals pair. Holes exist in both orbitals also in the filled-bonding case. Of the theories said to be strongly supported, [15] assumes half-filled dz2 and x²−y² near quarter filling, a ratio of 0.67–0.77 [C-005]; [14] adds an unquantified self-doping of dz2, so its ratio is open [C-004]. Both treat the pressurised phase, so the measurement neither supports them strongly nor refutes them. Resolution: state what the ratio does and does not constrain, and compare with each theory's fillings.

## 4. Minor and cosmetic points

- A-04: a tetragonal indexing does not measure twin fractions, on which the omission of the dz2–dx2−y2 cross term rests.
- A-05: "The complete data set" is not in the supplement; 23 of 36 spectra are shown, processed.
- B-02: Fig. S1c shows a largest deviation about three times the drawn 1σ band, not 1.2 times.
- D-02: ref. [11] mentions equal occupation as a supposition, not as an "equal-occupation model".
- D-08: in-plane ligand-hole symmetry is inferred from d occupations only.
- D-09: the preprint of [16] reports a charge-spin stripe; the published text was not opened.
- D-10: the premise about vacancy filling of planar and apical holes was not found in the preprint of [22].
- E-04: the analysis is not "model-free"; "no multiplet calculation needed" would be accurate.
- Cosmetic, not registered as claims: a doubled "can" on p. 2; blank "Sec." cross-references in the supplement; "url will be inserted by publisher" in ref. [30].

## 6. References

[27], [28], [17], [18] and [25] support their use. [11] supports only a weaker statement. [14] and [15] are fairly described as both-orbital scenarios, but their fillings do not make the measurement strong support for them. [16] and the quantitative part of [22] could not be judged from the preprints. [7] supports the structural statements; its Tc values differ between preprint and published title. Record checks matched; [8] and [23] carry published corrections, neither bearing on a claim judged here.

## 7. Methods

Sound: geometry, internal La reference, Ni-free control, disclosure of exclusions, listed robustness variants, the dxz test. Gaps: direction-independent line shape (the main one), unmeasured twin fractions, one crystal, data only on request.

## 8. What would settle the open questions

1. **(Resolves I-1.)** Refit of the raw spectra with direction-dependent position and width, or window integration.
2. Deposit the 36 raw spectra and the fit code.
3. Absolute Ni M1 intensity against a Ni2+ reference, to fix h (I-2).
4. Theory with fillings computed for La2SmNi2O7 at ambient and high pressure (I-3).
5. Twin refinement and oxygen content of the crystal.
6. A second crystal.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-01: angular pattern of Ni holes imaged | established |
| C-04: ratio 0.94 ± 0.06 | established in part |
| C-05: significantly above 2/3 | established in part |
| D-06: close to the Hund's-coupling value | established in part |
| E-01: supports two-orbital pairing scenarios | established in part |
| E-03: theory should start from nearly equal occupations | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Crystal and structure | 1 | Supported |  | Medium |
| A-02 | Azimuthal alignment | 1 | Supported |  | High |
| A-03 | Acceptance | 1 | Supported |  | High |
| A-04 | Twin cancellation | 2 | Partially Supported | Minor | Medium |
| A-05 | Complete data set | 1 | Contradicted | Minor | High |
| B-01 | La edge as isotropic reference | 2 | Supported |  | Medium |
| B-02 | La shape on a Ni-free compound | 1 | Partially Supported | Minor | Medium |
| B-03 | Width fixed by the data, same for all directions | 2 | Partially Supported | Major | Medium |
| B-04 | Variants stay above 2/3 | 1 | Supported |  | High |
| C-01 | Angular dependence imaged | 2 | Supported |  | Medium |
| C-02 | Equality of z and x intensities | 2 | Partially Supported | Major | Medium |
| C-03 | No t2g holes | 1 | Supported |  | Medium |
| C-04 | Hole ratio | 2 | Partially Supported | Major | Medium |
| C-05 | Above the filled-bonding value | 2 | Partially Supported | Major | Medium |
| C-06 | Offset agrees with diffraction | 1 | Supported |  | High |
| D-01 | Correlated calculations favour d8 | 1 | Supported |  | Medium |
| D-02 | Ref. [11] equal occupation | 2 | Partially Supported | Minor | High |
| D-03 | Agreement with DMFT | 2 | Supported |  | Medium |
| D-04 | d8 with ligand holes | 2 | Unsupported | Major | High |
| D-05 | Hund coupling governs occupations | 3 | Unsupported | Major | Medium |
| D-06 | Close to the Hund value | 2 | Partially Supported | Major | Medium |
| D-07 | Reference ratios | 1 | Supported |  | High |
| D-08 | Ligand holes of in-plane symmetry | 2 | Partially Supported | Minor | Low |
| D-09 | DFT+U charge on Ni | 1 | Cannot Evaluate | Minor | Low |
| D-10 | Vacancies do not bias the ratio | 2 | Cannot Evaluate | Minor | Low |
| D-11 | Electron-occupation ratio | 2 | Partially Supported | Major | Medium |
| E-01 | Support for two-orbital pairing | 3 | Partially Supported | Major | High |
| E-02 | Support for refs [14, 15] | 3 | Unsupported | Major | Medium |
| E-03 | Starting point for theory | 2 | Partially Supported | Major | Medium |
| E-04 | Model-free description | 1 | Contradicted | Minor | High |
| E-05 | What s-NIXS offers | 1 | Supported |  | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Yavaş et al. 2019 | full_text | confirmed |
| C-002 | Abarca Morales et al. 2026 | full_text | confirmed |
| C-003 | Luo et al. 2023 | full_text | confirmed |
| C-004 | Yang, Zhang, Zhang 2023 | full_text | confirmed |
| C-005 | Lu et al. 2024 | full_text | confirmed |
| C-006 | Shilenko and Leonov 2023 | full_text | confirmed |
| C-007 | Zhou, Song, Lu 2026 | full_text | confirmed |
| C-008 | Dong et al. 2024 | full_text | confirmed |
| C-009 | LaBollita et al. 2024 | full_text | confirmed |
| C-010 | He et al. 2026 | full_text | confirmed |
| C-011 | Li et al. 2026 | full_text | confirmed |
| C-012 | Ren et al. 2025 | full_text | confirmed |

## Appendix C: Limits of this review

- Published versions were not opened for the sources read as preprints (all except [18], [25] and [28], which are preprints themselves). E-02 rests on the preprints of [14] and [15].
- Phase 7 was run by a separate agent; no human has checked the review.
- Published text of [16] and [22] not reached; D-09 and D-10 are therefore Cannot Evaluate.
- References not listed in Appendix B were checked for their record only.
- Checklist card sources were not used as evidence.
- The line-shape refit uses data digitised from a raster figure after the authors' background subtraction; raw data were not available.
- One claim (D-08) is judged with low confidence and is a flag for an expert.
