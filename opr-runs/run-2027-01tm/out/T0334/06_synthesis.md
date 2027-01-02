# Review of "Observation of spin-valley locked nodal lines in a quasi-2D altermagnet"

| | |
|---|---|
| Paper | arXiv:2601.02883v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports ARPES, spin-ARPES and side-cleave measurements on RbV2Te2O and reads them, with DFT, as showing two kinds of nodal lines, one of them spin-valley locked, in a quasi-two-dimensional altermagnet. The data show band crossings near the calculated momenta, a spin-sign pattern that reverses between symmetry-related cuts, and weak out-of-plane dispersion. The central interpretation is narrower than written: the spin character of the crossings is not measured at their energies, their gaplessness is not resolved, and later neutron data on Rb1-δV2Te2O report G-type stacking, in which the spin texture belongs to single layers and the bulk bands are spin degenerate. The direct kz comparison in Fig. 13 uses a plane equivalent to kz = 0.

**In plain language.** The experiment sees electron bands crossing where theory predicts special lines of crossings. It does not directly measure the electrons' spin at those crossings. Other measurements suggest neighbouring layers of the material have opposite magnetic patterns, so the effect may exist layer by layer and cancel in a whole crystal.

## 2. What the paper establishes

- The layered structure and in-plane two-sublattice order (A-01, A-02).
- Main Fermi contours that agree with the calculation, and the calculated layer spin texture (B-01, B-02).
- Alternating spin-polarization signs on two symmetry-related cuts near EF (B-03). The reversal is a useful internal control against a fixed instrumental asymmetry, and it agrees with an earlier report on the same compound [C-003].
- Orbital characters in the model and protection of same-spin crossings by Mz under spin-orbit coupling (C-02, C-03), consistent with earlier theory [C-004] and a later calculation that cites this paper [C-009].
- A side-surface cleave that gives dispersive spectra, no resolvable kz dispersion of the Y-valley Fermi crossings over more than one period, and a quasi-2D electronic structure (D-01, D-03, D-06).
- Mirror-protected loops survive spin-orbit coupling in the calculation (E-01).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Bulk magnetic stacking is assumed, and reported neutron data point the other way (B-05)

The paper's DFT takes identical order in adjacent layers (Fig. 2a). Its susceptibility and surface spectroscopy do not test this. Neutron powder diffraction on Rb1-δV2Te2O reports G-type order with TN = 337 K [C-001] (preprint, polycrystals, Rb occupancy 0.88), and single-crystal neutrons report the same in the Cs analogue [C-002] (preprint; its December 2026 version words the conclusion as "evidence for" and "suggest"). Then bulk bands are spin degenerate and each layer carries an alternating local texture. What survives: a d-wave valley-alternating texture in the probed layer. The Rb study (April 2026) post-dates the paper; the Cs study was first posted on 30 November 2025, about five weeks before it, and is not cited. Resolution: neutron diffraction on crystals from this growth.

#### I-2: The nodal lines are seen as crossings; that they are gapless and spin-locked is taken from theory (C-04, C-05)

Crossings appear on the cuts of Fig. 5b,c, at about -0.14 to -0.17 eV and -0.35 to -0.47 eV once the oblique drawing is removed. No fits or gap bounds are shown, and the quoted resolution (10-60 meV) exceeds the calculated spinless gap of about 7 meV. Spin-ARPES covers two cuts near EF, well above the spin-valley-locked crossings. Resolution: fitted high-resolution cuts and spin-resolved spectra at the crossing energies in both valleys.

#### I-3: Novelty and exclusivity are broader than shown (C-09, C-11)

Antonenko, Fernandes and Venderbos had predicted mirror-protected nodal loops from same-spin crossings in altermagnets that survive spin-orbit coupling [C-004]; the paper does not cite it. What is new here is a photoemission study of this compound. "Exclusive to altermagnets" is asserted without a symmetry argument. The family's G-type compounds are reported to carry a layer-local spin texture in a PT-symmetric bulk [C-002]. That the loops would then also exist layer by layer there is this review's inference; [C-002] does not discuss nodal lines.

#### I-4: The direct out-of-plane test is at an equivalent plane (D-04, D-05)

Z and T are drawn at kz = 0.75 Å⁻¹ (Fig. 12). With c of about 8.5 Å from Fig. 8b, π/c is 0.37 Å⁻¹ and 0.75 Å⁻¹ is 2π/c. Cuts C2 and C4 therefore repeat kz = 0 and do not test dispersion; the panels 13a and 13b, said to be nearly identical, also differ visibly. The Fermi map of Fig. 12b still spans more than a period and shows straight streaks, so quasi-2D behaviour survives (D-06). No nodal crossing is followed against kz. Resolution: re-cut the existing data at kz = π/c and track crossing energies.

![Fig. 12 of the paper: Z and T lines at kz = 0.75 inverse angstrom](figures/fig12_zone.png)

*What to look at: the Z and T lines and the square dashed box sit at kz = ±0.75 Å⁻¹, twice π/c. From Fig. 12 of Hu et al., arXiv:2601.02883; cropped.*

## 4. Minor and cosmetic points

- Fig. 9a is featureless, so the claimed rigid shift with cleave temperature is not shown (A-03).
- Domains are one untested cause of the 10 % polarization; the sentence about 10 % appears twice (B-04).
- The statement that only these compounds are d-wave altermagnets allowing spin current is not shown; [28] leaves the Cs magnetic structure open (B-06).
- Figs. 4a and 4c show calculations that differ by up to about 0.13 eV (C-01).
- The Lorentzian fits are announced but not shown (C-06).
- The SVLNL crossing energies disperse by about 0.1 eV, so "narrow window" needs a number (C-07).
- Fig. 5 marks more of the loops than the ten slices cover, without saying how; SVLNL1 is at X in Fig. 5a and at Y in Fig. 4b (C-08).
- "No magnetic system" has used spin as an index: holds at most for experiment (C-10).
- Reference [9] (a ferromagnet study) is cited for the d-wave texture (C-12).
- Fig. 11 swaps Γ and Y relative to the text, and ky = 4.0 π/a is below the minimum (about 5.8 π/a) possible at 81 eV (D-02).
- The platform outlook depends on layer number and stacking (E-02).
- The text cites a "Fig. 4d" that does not exist; no data-availability statement or sample counts are given.

## 6. References

[26] and [27] support the spin texture they are cited for ([26] not for KV2Se2O). [28] does not experimentally confirm altermagnetism. [9] does not support the d-wave sentence. [8] supports its sentence. [26] to [28] were read as preprints.

## 7. Methods

Sound: side cleaving to turn kz into an in-plane momentum; two symmetry-related spin cuts; a symmetry argument reproduced elsewhere. Gaps: no fits or uncertainties for the crossings, no spin-detector details, no stacking determination, an inconsistent zone construction on the side surface, and an unexplained difference between two calculated band sets.

## 8. What would settle the open questions

1. Neutron diffraction on these crystals (I-1). No finding here is Critical.
2. Spin-resolved spectra at -0.35 to -0.45 eV in both valleys (I-2).
3. Fitted high-resolution cuts through each loop with a gap bound (I-2).
4. Side-surface cuts at kz = π/c and crossing energies against kz (I-4).
5. A narrower novelty and exclusivity statement citing the earlier theory (I-3).
6. State inner potential, lattice constants, symmetrization and DFT scaling.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-05: d-wave altermagnet | established in part |
| C-04: spinless and spinful nodal lines observed | established in part |
| C-05: spin-valley locking of the spinful lines | established in part |
| C-09: a new nodal-line phase | established in part |
| C-11: exclusive to altermagnets | established in part |
| D-05: nodal lines are two-dimensional | established in part |
| D-06: quasi-2D, negligible interlayer coupling | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Layered structure | 1 | Supported | none | High |
| A-02 | Two in-plane sublattices | 1 | Supported | none | High |
| A-03 | Cleave temperature only shifts EF | 2 | Unsupported | Minor | High |
| B-01 | DFT vs measured Fermi surface | 1 | Supported | none | Medium |
| B-02 | Calculated spin texture | 1 | Supported | none | High |
| B-03 | Spin-ARPES sign sequences | 2 | Supported | none | Medium |
| B-04 | Small polarization from domains | 2 | Partially Supported | Minor | Medium |
| B-05 | RbV2Te2O is a d-wave altermagnet | 3 | Partially Supported | Major | Medium |
| B-06 | Only d-wave altermagnets allowing spin current | 2 | Unsupported | Minor | Medium |
| C-01 | Calculation matches dispersions | 1 | Partially Supported | Minor | Medium |
| C-02 | Orbital character | 1 | Supported | none | Medium |
| C-03 | SOC gaps spinless lines only | 2 | Supported | none | High |
| C-04 | Nodal lines observed | 2 | Partially Supported | Major | Medium |
| C-05 | Nodal lines are spin-valley locked | 3 | Partially Supported | Major | Medium |
| C-06 | Lorentzian fits | 1 | Cannot Evaluate | Minor | High |
| C-07 | Narrow energy window | 1 | Partially Supported | Minor | Medium |
| C-08 | Loop positions extracted from slices | 1 | Partially Supported | Minor | High |
| C-09 | A new nodal-line phase | 3 | Partially Supported | Major | Medium |
| C-10 | No magnetic system used spin as an index | 2 | Partially Supported | Minor | Medium |
| C-11 | Exclusive to altermagnets | 3 | Partially Supported | Major | Medium |
| C-12 | Citation for d-wave texture | 1 | Unsupported | Cosmetic | High |
| D-01 | Side cleave | 1 | Supported | none | High |
| D-02 | Photon energies map to ky = 0 and π | 2 | Partially Supported | Minor | Medium |
| D-03 | No kz dispersion at EF | 2 | Supported | none | Medium |
| D-04 | Same dispersion at kz = 0 and π | 2 | Contradicted | Major | High |
| D-05 | Nodal lines are two-dimensional | 2 | Partially Supported | Major | Medium |
| D-06 | Quasi-2D with negligible coupling | 2 | Supported | none | Medium |
| E-01 | Contrast with other magnetic nodal lines | 2 | Supported | none | Medium |
| E-02 | Platform for devices | 1 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Xie et al., neutron study of Rb1-δV2Te2O, arXiv:2604.17365 | full_text | confirmed |
| C-002 | Yang et al., hidden altermagnetism in Cs1-δV2Te2O, arXiv:2512.00972 | full_text | corrected |
| C-003 | Zhang et al. [26] | full_text (preprint) | confirmed |
| C-004 | Antonenko et al., PRL 134, 096703 | full_text (preprint) | confirmed |
| C-005 | Jiang et al. [27] | full_text (preprint) | confirmed |
| C-006 | Belopolski et al. [9] | abstract | confirmed |
| C-007 | Yang et al. [8] | abstract | confirmed |
| C-008 | Liu et al. [28] | full_text | confirmed |
| C-009 | Srivastava et al., arXiv:2607.26150 | full_text | confirmed |
| C-010 | Damascelli et al., Rev. Mod. Phys. 75, 473 | full_text (preprint) | confirmed |

## Appendix C: Limits of this review

- Published versions of [26], [27], C-004 and C-010 were not opened; preprints were read, in parts relevant to the points used.
- [8] and [9] were read as abstracts. The polarization values of references [20] and [22] were not checked.
- C-001, C-002, C-008 and C-009 are preprints. C-001 used polycrystalline samples. C-009 is later than the paper and cites it.
- Two checklist items (P-11, P-13) rest on unverified judgement, not on a benchmark source.
- No raw data are available. Values read from figures carry about ±0.02 eV.
- Searches for earlier experimental reports of these loops were limited.
