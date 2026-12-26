# Review of "Electronic inhomogeneity in Cs- and Sb-terminated surfaces of CsV3Sb5 probed by scanning photoemission spectromicroscopy"

| | |
|---|---|
| Paper | arXiv:2606.29749v1 (listed as Phys. Rev. B 112, 075106; published version not opened) |
| Notices on the paper | none found on arXiv, Crossref or OpenAlex; the publisher page could not be opened |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | claude-sonnet-5-6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper uses scanning photoemission spectromicroscopy on cleaved CsV3Sb5 at 120 K and 60 K and reports two kinds of surface region, spatial variation within the Cs-terminated one, a small growth of that variation below the charge-density-wave (CDW) transition, an origin in out-of-plane Sb disorder, and a preference for the Cs termination at interfaces. The data show two distinct regions with similar band dispersions, lower intensity at K/H on one of them, and real position-dependent spectral weight within the other. The temperature increase (std/mean 0.105 to 0.107) is not established: it has no uncertainty and is smaller than the effect of moving the analysis box. The Sb-disorder origin, its link to Γ-A band folding and the interface recommendation are not tested by the measurements. The single most important reason is that the quantitative inhomogeneity values include a large counting-noise part and no error estimate.

**In plain language.** The authors photographed a crystal surface with a very small X-ray spot and saw patches that emit differently. The patches are real. The claim that they get slightly stronger on cooling, and the explanation of what causes them, are not shown by these measurements.

## 2. What the paper establishes

- Two surface regions with a sharp boundary and clearly different K/H spectra (B-05), with nearly the same dispersions (B-03), consistent with earlier micro-ARPES.
- Maps of the Cs-side bands that follow the bulk DFT calculation qualitatively (B-01), a Fermi-surface shape unchanged at this resolution (B-08), and weaker Sb 5pz weight near Γ on the other region (B-09).
- Position-dependent spectral weight within the Cs region (C-01, C-11): the fine scans carry structure above pixel noise, and the A1 and A2 spectra differ near E_F while agreeing at high binding energy.
- At M/L the two points compared have the same spectra (C-09).
- The stated energy and angle resolution (A-02).

Momentum-selected imaging at three points of the zone, with wide and fine scans at matched positions, is the useful part of the data set.

## 3. Main problems

### 3.1 Critical

#### I-1: The growth of inhomogeneity below the CDW transition is not shown (C-03, C-06)

The evidence is std/mean of 0.105 at 120 K and 0.107 at 60 K for the Sb 5p window (p. 3), with 0.110 from a fine scan that has no 120 K partner. No uncertainty is given. The reviewer estimated the values from the rasters embedded in the PDF (assumption: grey level linear in counts): the paper's box, moved with the sample drift, gives 0.107 and 0.109; about two thirds of that variance is pixel-to-pixel noise (0.46-0.84 over box choices); shifting or resizing the box by a few pixels changes std/mean from 0.09 to 0.13, and the 60 K minus 120 K difference from -0.009 to +0.007. The statement that the band "is reconstructed" inhomogeneously across the transition rests on a fine scan at one temperature. To resolve it: noise-subtracted variance with uncertainties from registered, repeated maps at both temperatures.

![Grey-level std/mean of the Sb 5p window over 75 box choices at 120 K and 60 K](figures/box_spread.png)

*What to look at: the spread from the choice of box is far larger than the quoted 0.002 change. Plotted by the reviewer from the rasters of Fig. 2(a,b) of Mizokawa et al., arXiv:2606.29749v1, with the 60 K boxes moved to follow sample drift; dashed lines are the paper's values.*

#### I-2: The Sb-disorder origin and its link to band folding are not tested (D-01, D-02, C-12, D-03)

No measurement sees Sb disorder, and no folding along Γ-A is measured. The argument uses a stronger -1.5 eV peak in dark spots, called out-of-plane Sb derived on p. 5, while pp. 2-3 assign the same peak to V 3d and analyse it as the V 3d band. Variation of Cs coverage, which changes surface doping (C-001), is the natural alternative and is not excluded. Cs 4d and Sb 4d core-level maps registered with the Sb 5p map, and STM, would decide.

#### I-3: The interface recommendation goes beyond the data (E-01)

No interface and no superconducting state is measured; the lowest temperature is 60 K and Tc is about 2.5 K. The homogeneity comparison it rests on is itself only partly shown (I-4).

### 3.2 Major

#### I-4: The comparisons of homogeneity are not quantified (C-10, C-08)

No statistic is given for the Sb region or for K/H and M/L, and every narrow scan lies in the Cs region. In the reviewer's grey-level estimate (noise-subtracted), the stated order Γ/A > K/H > M/L is reproduced mainly in the E_F window of Fig. 7: Γ/A clearly exceeds K/H (0.079 against 0.030), while K/H and M/L separate only weakly, in the fine scans. In the windows of Figs. 2 and 3, K/H (0.075-0.082) is not below Γ/A (0.059-0.063). The Sb region is more uneven than the Cs box at Γ/A in the E_F and -1.5 eV windows, but flat Sb patches are as uniform as the box in the -0.5 eV Sb 5p window.

#### I-5: Termination labels, contrast change and what differs between them (A-04, C-05, B-02, B-07)

The labels rest on a weak -0.5 eV weight, without the core levels that earlier work used (C-001), and the 30-90 meV shift that work reports between terminations is not evident in Fig. 6(a,b). The contrast reduction on cooling appears in the Γ/A -0.5 eV window (B/A 0.74 to 0.96) but not at K/H (0.68 to 0.64), and one cooling run cannot separate the CDW from surface ageing. At K/H the intensity changes strongly, but no change in dispersion is shown, and the proposed loss of hybridisation is not tested.

## 4. Minor and cosmetic points

- A-01: photoemission cannot exclude impurities in general.
- A-03: the kz of 4.43 × 2π/c implies an unstated inner potential near 12 eV.
- A-05: the DFT "cubic unit cell" should be hexagonal.
- B-04: [18] is a KV3Sb5 paper carrying the title of [17]; cite [17].
- B-06, D-04: [19] does not discuss V-Sb hybridisation or surface disorder.
- B-10, B-11: M/L changes on cooling are shown without normalised EDCs; folding is not resolved.
- B-12: the size of CDW band changes does not measure correlation strength.
- B-13: cannot be judged; [66] and [67] report no core levels, and [65] could not be read beyond its abstract.
- B-14: the 8 K at 2 GPa value is in [30], not [12].
- B-15: [26] reports a nearly isotropic gap in doped samples; [27] was not read.
- C-02: the std/mean values are reproducible but include counting noise and have no uncertainty.
- C-04: the V 3d std/mean does fall on cooling, but without uncertainty or noise correction.
- C-07: K/H is more uniform than Γ/A in the E_F maps (Fig. 7), not in Fig. 3(c) as cited.
- D-03: [68] reports reduced lattice distortion on Sb termination, but no disorder mechanism.
- E-02: the interface-hybridisation expectation has no testable observable.
- Figure 1 captions and text refer to a dotted line "in (a)" that is in (c), and the maps of Fig. 1(c,d) label both axes kx.

## 6. References

Support their use: [30] (for B-14), [45] (at abstract level, for correlation and core levels). Support in part: [13], [17], [25], [26], [68]. Do not support: [12], [18], [19], [66], [67]. Could not be read well enough: [65]. All other references were checked only as records, or not at all ([36], [53]).

## 7. Methods

Sound: identification of bands on both regions with a submicron spot; momentum-selected imaging with matched wide and fine scans. Gaps: inhomogeneity statistic without noise correction or uncertainty; termination assignment without core levels; no stated normalisation, no thermal cycle; one field of view and no sample characterisation shown; no orbital projections; no data statement.

## 8. What would settle the open questions

The smallest set for the Critical findings is items 1 and 2.

1. Noise-corrected spatial variance with uncertainties from repeated, registered maps at 120 K and 60 K, then warmed back.
2. Cs 4d and Sb 4d core-level maps over the same field, compared pixel by pixel with the Sb 5p map (and STM on a cleave).
3. The same fine scan on a flat Sb-terminated area.
4. Slab DFT with orbital projections for both terminations.
5. Interface or proximity measurements before recommending a termination.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: Cs-terminated bands close to bulk calculation | established |
| B-02: Sb termination modifies the K/H band structure | established in part |
| C-01: Cs region is inhomogeneous in the Sb 5p window | established |
| C-03: Inhomogeneity increases slightly below T_CDW | not established |
| C-05: Cs-Sb contrast reduced below T_CDW | established in part |
| C-08: Ordering of inhomogeneity: Γ/A, K/H, M/L | established in part |
| C-10: Cs termination less inhomogeneous than Sb | established in part |
| D-01: Sb 5p inhomogeneity caused by out-of-plane Sb disorder | not established |
| D-02: Relevance to band folding along Γ-A | not established |
| E-01: Cs termination more suitable for interfaces | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Bulk impurities excluded by HAXPES | 1 | Partially Supported | Minor | Medium |
| A-02 | Resolution of the measurement | 1 | Supported | none | Medium |
| A-03 | Out-of-plane momentum at 27 eV | 1 | Partially Supported | Minor | Medium |
| A-04 | Assignment of Cs and Sb terminations | 2 | Partially Supported | Major | Medium |
| A-05 | Cubic unit cell in the DFT | 1 | Contradicted | Cosmetic | High |
| B-01 | Cs-terminated bands close to bulk calculation | 1 | Supported | none | Medium |
| B-02 | Sb termination modifies the K/H band structure | 2 | Partially Supported | Major | High |
| B-03 | Overall dispersion similar on both terminations | 1 | Supported | none | High |
| B-04 | Agreement with "Kato et al. [18]" | 1 | Unsupported | Minor | High |
| B-05 | V 3d intensity reduced on Sb termination at K/H | 1 | Supported | none | High |
| B-06 | K/H orbital hybridisation attributed to [19] | 1 | Unsupported | Minor | Medium |
| B-07 | Intensity loss due to reduced hybridisation | 2 | Unsupported | Major | Medium |
| B-08 | Fermi surface geometry unchanged across T_CDW | 1 | Supported | none | Medium |
| B-09 | Sb 5pz intensity suppressed on Sb termination | 1 | Supported | none | Medium |
| B-10 | M/L intensity increase on cooling | 2 | Partially Supported | Minor | Medium |
| B-11 | Folding and gap already pointed out in [13, 18] | 2 | Partially Supported | Minor | Medium |
| B-12 | Small CDW effect implies weak correlation | 2 | Unsupported | Minor | Medium |
| B-13 | No core-level splitting, as in 1T-VSe2 | 1 | Cannot Evaluate | Minor | Medium |
| B-14 | Pressure maximum of Tc cited to [12] | 1 | Unsupported | Cosmetic | High |
| B-15 | Anisotropic s-wave gap cited to [25-27] | 1 | Partially Supported | Cosmetic | Medium |
| C-01 | Cs region is inhomogeneous in the Sb 5p window | 2 | Supported | none | Medium |
| C-02 | Std/mean values for the Sb 5p intensity | 2 | Partially Supported | Minor | Medium |
| C-03 | Inhomogeneity increases slightly below T_CDW | 2 | Unsupported | Critical | High |
| C-04 | V 3d inhomogeneity decreases on cooling | 2 | Partially Supported | Minor | Medium |
| C-05 | Cs-Sb contrast reduced below T_CDW | 2 | Partially Supported | Major | Medium |
| C-06 | Sb 5p band reconstructs inhomogeneously at the CDW | 3 | Unsupported | Major | High |
| C-07 | K/H less inhomogeneous than Γ/A | 2 | Partially Supported | Minor | Medium |
| C-08 | Ordering of inhomogeneity: Γ/A, K/H, M/L | 2 | Partially Supported | Major | Medium |
| C-09 | M/L: A1 and A2 spectra not different | 1 | Supported | none | High |
| C-10 | Cs termination less inhomogeneous than Sb | 2 | Partially Supported | Major | Medium |
| C-11 | Dark regions: weaker near E_F, stronger -1.5 eV peak | 1 | Supported | none | Medium |
| C-12 | The -1.5 eV peak is from out-of-plane Sb | 2 | Contradicted | Major | High |
| D-01 | Sb 5p inhomogeneity caused by out-of-plane Sb disorder | 3 | Unsupported | Critical | High |
| D-02 | Relevance to band folding along Γ-A | 3 | Unsupported | Critical | High |
| D-03 | Link to CDW suppression reported by Kurtz et al. | 2 | Unsupported | Minor | Medium |
| D-04 | M/L hybridisation small, per [19] | 2 | Unsupported | Minor | Medium |
| E-01 | Cs termination more suitable for interfaces | 3 | Unsupported | Critical | High |
| E-02 | Inhomogeneity expected to affect interface hybridisation | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | T. Kato et al., Polarity-dependent charge density wave in the kagome superconductor CsV3Sb5, Phys. Rev. B 106, L121112 (2022) | full_text | confirmed |
| C-002 | T. Kato et al., Three-dimensional energy gap and origin of charge-density wave in kagome superconductor KV3Sb5, Commun. Mater. 3, 30 (2022) | full_text | confirmed |
| C-003 | Y. Hu et al., Rich nature of Van Hove singularities in kagome superconductor CsV3Sb5, Nat. Commun. 13, 2220 (2022) | full_text | confirmed |
| C-004 | K. Nakayama et al., Multiple energy scales and anisotropic energy gap in the charge-density-wave phase of the kagome superconductor CsV3Sb5, Phys. Rev. B 104, L161112 (2021) | full_text | confirmed |
| C-005 | H. Chen et al., Roton pair density wave in a strong-coupling kagome superconductor, Nature 599, 222 (2021) | full_text | confirmed |
| C-006 | F. H. Yu et al., Unusual competition of superconductivity and charge-density-wave state in a compressed topological kagome metal, Nat. Commun. 12, 3645 (2021) | full_text | confirmed |
| C-007 | Y. Zhong et al., Nodeless electron pairing in CsV3Sb5-derived kagome superconductors, Nature 617, 488 (2023) | full_text | confirmed |
| C-008 | L. Zheng et al., Emergent charge order in pressurized kagome superconductor CsV3Sb5, Nature 611, 682 (2022) | full_text | confirmed |
| C-009 | D. Takegami et al., Bulk electronic structure of AV3Sb5 (A=K, Cs) studied by hard x-ray photoemission spectroscopy, Phys. Rev. B 109, 155108 (2024) | abstract | confirmed |
| C-010 | K. Terashima et al., Charge-density wave transition of 1T-VSe2 studied by angle-resolved photoemission spectroscopy, Phys. Rev. B 68, 155108 (2003) | abstract | confirmed |
| C-011 | R. Sereika et al., Novel superstructure-phase two-dimensional material 1T-VSe2 at high pressure, J. Phys. Chem. Lett. 11, 380 (2020) | full_text | confirmed |
| C-012 | S. Sahoo et al., Pressure-induced suppression of charge density wave and emergence of superconductivity in 1T-VSe2, Phys. Rev. B 101, 014514 (2020) | full_text | confirmed |
| C-013 | F. Kurtz et al., Evidence for reduced periodic lattice distortion within the Sb-terminated surface layer of the kagome metal CsV3Sb5, arXiv:2412.02599 (2024) | full_text | confirmed |
| C-014 | P. Dudin et al., Angle-resolved photoemission spectroscopy and imaging with a submicrometre probe at the SPECTROMICROSCOPY-3.2L beamline of Elettra, J. Synchrotron Rad. 17, 445 (2010) | abstract | confirmed |

## Appendix C: Limits of this review

- The published version (PRB 112, 075106) was not opened; it may differ from arXiv v1.
- The pixel statistics come from rendered grey-level rasters, not counts. The linear-scaling assumption was not verified; std/mean values and B/A ratios depend on it, the noise fraction does not. Box positions were read from the figure; the shift between the 120 K and 60 K maps was taken from cross-correlation, to whole pixels. Fine-scan panels are contrast-stretched, so their std/mean values were not compared.
- Band positions compared between Fig. 6(a) and (b) were recovered from the colour map, about ±30 meV.
- Most preprint sources were read in place of the published versions (noted in the citations table); [45], [65] and [46] only as abstracts. [27] was not read. Supplements of cited works were not read.
- Figure images of the published Hu et al. article were not inspected.
