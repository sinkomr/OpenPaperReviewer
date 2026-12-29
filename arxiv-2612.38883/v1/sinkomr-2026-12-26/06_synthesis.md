# Review of "From Structural Stabilization to Phase Transformation: the Role of Antiphase Boundaries in γ-Ga₂O₃"

| | |
|---|---|
| Paper | arXiv:2612.38883v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper studies the cubic γ-Ga₂O₃ layer made by Ni implantation of β-Ga₂O₃ and argues that {100} antiphase boundaries (APBs) hold the Ga vacancies, seed β on annealing and set the optical gap. The implanted γ layer, the multi-zone-axis observation that its contrast can be produced by overlapping displaced domains, a low computed energy for a periodic APB model, and Ni collection into spinel grains at high temperature stand. Two headline claims do not: that β nucleates at APBs with orientations dictated by them, and that the ≈4.4 eV edge is a distinct signature of ordered APBs. The most concrete reason for the second is that the paper's own optical reference (ref. 37), measuring by the same method, lists 4.50 eV for bulk (010) β and 4.38 eV for the implanted bilayer, so the 0.4 eV contrast with β comes from comparing with film values.

**In plain language.** Firing nickel ions into a gallium oxide crystal changes its top layer into a different, more disordered structure with many internal boundaries. The images support that this layer exists and that it has such boundaries. They do not show that the original structure regrows from those boundaries on heating, or that the boundaries are what changes how the material absorbs ultraviolet light.

## 2. What the paper establishes

- An implanted cubic γ layer about 325 nm thick on β (A-01), with FFTs showing no sharp superstructure reflections (A-02).
- A geometric APB model in which some cation sites must be empty, with a consistent Ga:O count (B-01).
- In DFT, a periodic APB cell lies below 18 random-vacancy cells and between β and α in energy (C-01, C-04).
- An apparent direct absorption edge of 4.38–4.44 eV in the implanted and 300 °C layers (C-06).
- A geometrically consistent γ/β orientation relationship (D-03) and no intermediate phase seen at the temperatures examined (D-05).
- Ni-rich spinel grains in recrystallised β at 1100–1200 °C (E-01).

Methods done well: examining several zone axes before assigning an ordered phase, modelling overlap of displaced domains, comparing FIB lamellae with Ar-ion-milled ones, and computing β and α alongside the γ models.

## 3. Main problems

### 3.1 Critical

#### I-1: The absorption edge does not identify APBs (C-08, C-07)

The β reference in Fig. 2i is a thin film at 4.85 eV, but the samples are implanted layers on bulk (010) β. Ref. 37, read as arXiv v2 [C-001], reports by diffuse reflectance 4.50 ± 0.02 eV for bulk (010) β, 4.83 eV for a β film, 4.60 eV for a γ film and 4.38 ± 0.02 eV for a γ/β bilayer, and says bulk samples read lower than films. Against bulk β of the same orientation the difference is 0.06–0.12 eV, no larger than the 0.10 eV that table shows between two orientations of bulk β. The β range the text cites (4.8–5.0 eV, refs. 32–35) is, by the titles, from film studies (records checked only). The text refers to samples "containing ordered APBs", yet the as-implanted sample, described as having random APBs, gives 4.38 eV. The calculated 4.5 eV (C-07) matches numerically, but calculations for disordered γ also put it below β: by 0.25 eV with the same exchange fraction on PBE-optimised structures [C-009] and by 0.14 eV from simulated spectra [C-001], against 0.3 eV for the APB model. Applying the −0.3 eV difference between calculated and bulk-measured β to the APB model would move its expected edge to about 4.2 eV (an estimate that assumes the difference transfers). The data establish an edge near 4.4 eV; they do not attribute it to APBs. Resolution: measure the bare substrate, a γ film and layers with different APB density in one geometry, and compute the gaps of the random cells identically.

#### I-2: Nucleation of β at APBs is not shown (D-02)

Fig. 3e–h show β regions inside γ but no boundary at any of them; in the [110] view the proposed APBs are inclined. The orientations are what continuity of the oxygen sublattice would allow, which needs no APB. Under the paper's own correspondence, the [010]β variant of Fig. 3h needs a (001) APB, which §2.1 prefers to think is not created (A-07). The layer geometry (B-06) makes an APB route plausible but is not evidence that it is taken. Resolution: images or orientation maps that place β nuclei on identified APBs.

### 3.2 Major

#### I-3: The {100} habit is under-determined (A-05)

Projected overlap patterns fix the shift vector, not the boundary plane. Sn-implanted γ was reported to have {100} 1/4⟨110⟩ APBs [C-003] (abstract), which makes {100} a reasonable expectation, but the present as-implanted images do not show it. Resolution: edge-on imaging or tomography along another cube axis.

#### I-4: Vacancy location, arrangement and ordering at APBs are modelled, not measured (B-02, B-03, B-05, B-06)

No column-intensity or occupancy measurement locates vacancies. The arrangement is one of several the paper allows, and the resemblance to (100)β is judged by eye for that one (the abstract drops the condition). Direct resolution of ordered APBs rests on one averaged 1–2 nm region matched by eye at a chosen defocus; a β precipitate, whose (200) spacing of 5.9 Å is about 4 % from the observed 6.2 Å, is separated only by that visual match. Resolution: quantitative HAADF over several regions against competing models.

#### I-5: Ordered nanodomains are not excluded (A-03)

Absence of sharp superstructure spots excludes long-range order. Domains of 0.5–3 nm would give reflections broad enough to merge with the diffuse intensity in Fig. 1c. The paper's simulation test against maghemite-type overlap (Fig. S3) was not supplied, and none is described for δ-type structures. Resolution: diffuse-scattering analysis against short-range-order models.

#### I-6: The comparison with the published γ energies has no common reference (C-03)

Ref. 31 (arXiv v1 with supporting information) gives only energies relative to its own γ structures, mainly from another code [C-002]. The statement that almost all of them lie above the APB phase is not derivable from it. The published version was not opened. Resolution: compute its low-energy structures with the present settings.

#### I-7: APB control of stability, strain and phase selection is broader than the evidence (F-02)

A static energy comparison bears on stability. No strain is measured here, high-temperature phase selection is attributed by the paper to Ni, and no experiment varies APB density. Resolution: compare layers with different APB populations at equal Ni content.

## 4. Minor and cosmetic points

- A-04 and A-08 (site occupancies, pseudosymmetry) and B-04, E-02, F-01 cannot be judged: missing supplement or unreadable source.
- A-06: the 0.5–3 nm domain size is an argument, not a measurement.
- A-07: not seeing edge-on (001) boundaries does not show they are absent, as the paper's own first reading allows; the [010]β variant would call for one.
- C-05: the stated anisotropic distortion has no data, no cell relaxation is described, and the sentence ends in a broken cross-reference. The relaxed arrangement itself is reported as stable.
- C-02: 8a configurations are higher on average, but #12 and #14–16 are as low as or lower than several others.
- D-01: "predominantly" is not quantified. D-04: ref. 28 could be read only as an abstract.
- E-03, E-04: causal and morphological explanations are asserted.
- F-03: the {100} 1/4⟨110⟩ APB type had been reported (ref. 11).
- Fig. 1e prints r1 and r4 both as 1/4[110] (Topic 2); the text writes [021]β where Fig. 3b uses [201] (B-06).
- Two "Hiba! A hivatkozási forrás nem található." strings (Topic 7).
- Printed titles of refs. 5, 8, 11, 12, 15 and 27 do not match the records at their DOIs (refs. 8, 12 and 27 checked as records only), and ref. 5 (a memory device) does not support the sentence on polymorph structures (reference file ref_5; Topic 7).

## 6. References

Ref. 37 supports the film and α, κ values but its bulk and bilayer values undercut the fingerprint. Ref. 31 could not support the energy comparison. Ref. 11 supports APBs in implanted γ and narrows the novelty statement. Refs. 15, 36 and 40 support their statements (36 has no γ value). Ref. 5 does not support its sentence. Refs. 28 and 30 were readable only as abstracts, which do not settle their use. Refs. 8, 12, 22–24, 27, 32–35, 41 and the other background references were checked as records only.

## 7. Methods

Preparation is well specified and FIB artefacts were considered. The imaging strategy is strong on zone-axis coverage and weak on determining the boundary plane and on quantitative simulation matching. The DFT has a usable reference scale but small sampling and no described cell relaxation. The optics lacks matched references and uncertainties. Ni enrichment is shown; its quantification is not in the main text. The supplement was not available.

## 8. What would settle the open questions

1. Diffuse reflectance of the bare (010) substrate, a γ film and layers with differing APB density, same instrument and fit (smallest set for I-1, with item 2).
2. HSE gaps for the random-vacancy cells.
3. Atomic-resolution or 4D-STEM maps locating β nuclei relative to APBs, all variants (smallest set for I-2).
4. Edge-on imaging of boundaries along a second cube axis.
5. Quantitative column-intensity analysis at boundaries.
6. Cell-relaxed DFT with ref. 31 structures on one reference.
7. The supplement, structure files and raw images.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: implanted epitaxial cubic γ phase | established |
| A-05: dense {100} APB network | established in part |
| B-02: vacancies order at APBs | established in part |
| B-03: boundary structure and stabilisation determined | established in part |
| B-06: APB layer resembles a β layer | established in part |
| C-07: calculated gap matches measured | established in part |
| C-08: distinct optical fingerprint of APBs | not established |
| D-02: β nucleates at APBs, which dictate orientation | not established |
| E-01: Ni into NiGa₂O₄ as β recrystallises | established |
| F-02: APB networks govern stability, strain, phase selection | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | epitaxial γ layer | 1 | Supported |  | High |
| A-02 | no superstructure reflections | 1 | Supported |  | Medium |
| A-03 | exclusion of vacancy-ordered phases | 2 | Partially Supported | Major | Medium |
| A-04 | T and O occupancy differences | 2 | Cannot Evaluate | Minor | Low |
| A-05 | dense network of {100} APBs | 2 | Partially Supported | Major | Medium |
| A-06 | domain size 0.5–3 nm | 2 | Partially Supported | Minor | Medium |
| A-07 | no (001) APBs | 2 | Unsupported | Minor | Medium |
| A-08 | pseudosymmetry from APB averaging | 2 | Cannot Evaluate | Minor | Low |
| B-01 | forced vacancies at an APB | 2 | Supported |  | Medium |
| B-02 | vacancies preferentially order at APBs | 2 | Partially Supported | Major | Medium |
| B-03 | structure and stabilisation determined | 2 | Partially Supported | Major | Medium |
| B-04 | diffuse maxima at 300 °C | 2 | Cannot Evaluate | Minor | Low |
| B-05 | direct resolution of ordered APBs | 2 | Partially Supported | Major | Medium |
| B-06 | resemblance to a β layer | 2 | Partially Supported | Major | Medium |
| C-01 | APB cell below the 18 configurations | 2 | Supported |  | High |
| C-02 | 8a vacancies least favourable | 2 | Partially Supported | Minor | High |
| C-03 | comparison with ref. 31 energies | 2 | Unsupported | Major | Medium |
| C-04 | APB, β and α energies | 2 | Supported |  | Medium |
| C-05 | stable with anisotropic distortion | 2 | Partially Supported | Minor | Medium |
| C-06 | measured 4.4 eV edge | 1 | Supported |  | Medium |
| C-07 | calculated gap matches measured | 2 | Partially Supported | Major | Medium |
| C-08 | optical fingerprint and distinct origin | 3 | Unsupported | Critical | Medium |
| D-01 | first β nanocrystals at 700 °C | 1 | Partially Supported | Minor | Medium |
| D-02 | nucleation at APBs dictates orientation | 3 | Unsupported | Critical | Medium |
| D-03 | orientation relationship | 1 | Supported |  | Medium |
| D-04 | earlier orientation report | 1 | Cannot Evaluate | Minor | Low |
| D-05 | no intermediate phases seen | 2 | Supported |  | Medium |
| E-01 | Ni into NiGa₂O₄ with β recrystallisation | 1 | Supported |  | Medium |
| E-02 | site distribution and formula | 2 | Cannot Evaluate | Minor | Low |
| E-03 | why NiGa₂O₄ persists | 2 | Partially Supported | Minor | Medium |
| E-04 | grain shape and diffusion channels | 2 | Unsupported | Minor | Medium |
| F-01 | consistency with measured strain | 2 | Cannot Evaluate | Minor | Low |
| F-02 | APB networks govern stability, strain, phase selection | 3 | Partially Supported | Major | Medium |
| F-03 | novelty of APB structure | 1 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Galeckas et al., arXiv:2412.13987 | full_text | confirmed |
| C-002 | Ratcliff et al., Adv. Mater. 34, 2204217 | full_text (arXiv) | confirmed |
| C-003 | Yoo et al., APL 121, 072111 | abstract | confirmed |
| C-004 | Lábár et al., Nanoscale 18, 2264 | abstract | confirmed |
| C-005 | García-Fernández et al., Mater. Adv. 5, 3824 | abstract | confirmed |
| C-006 | Penman et al., Phys. Status Solidi B 262, 2400615 | abstract | confirmed |
| C-007 | Zhu et al., Nat. Commun. 14, 5396 | full_text | confirmed |
| C-008 | Polyakov et al., J. Mater. Chem. C 12, 1020 | abstract | corrected |
| C-009 | Liu et al., arXiv:2412.07576 | full_text | confirmed |
| C-010 | Kato et al., ACS Appl. Electron. Mater. 5, 1715 (ref. 8) | metadata | unverified |
| C-011 | Huang et al., APL Mater. 11, 061113 (ref. 12) | metadata | unverified |
| C-012 | Tang et al., APL 123, 012103 (ref. 27) | metadata | unverified |
| C-013 | Kovarik et al. (ref. 22) | metadata | unverified |
| C-014 | Kovarik et al. (ref. 23) | metadata | unverified |
| C-015 | Kovarik et al. (ref. 24) | metadata | unverified |
| C-016 | Gucmann et al. (ref. 32) | metadata | unverified |
| C-017 | Thapa et al. (ref. 33) | metadata | unverified |
| C-018 | Wheeler et al. (ref. 34) | metadata | unverified |
| C-019 | Sun et al. (ref. 35) | metadata | unverified |
| C-020 | García-Alonso et al. (ref. 41) | metadata | unverified |
| C-021 | Correction to ref. 47, doi:10.1063/1.2204597 | metadata | unverified |

## Appendix C: Limits of this review

- The supplementary material was not supplied and is not among arXiv ancillary files; claims resting on it are Cannot Evaluate or judged on the main text.
- Refs. 28 and 30: publisher copies refused (HTTP 403) and repository hosts not allowed by the session's network settings; abstract only. Refs. 11, 15, 36: abstract only. Refs. 8, 12, 22–24, 27, 32–35, 41 and the correction notice on ref. 47 were not opened; statements about them rest on their records.
- Ref. 31 was read as its preprint; ref. 40 as its preprint. The finding on C-03 rests on a preprint.
- The orientation-angle, spacing and Ni-areal-density figures are the review's own calculations from lattice parameters: a_SP = 8.23 Å (paper) and recalled β values a = 12.23, b = 3.04, c = 5.80 Å, β = 103.8°, close to those in refs. 37 and 40.
- Values read from Fig. 2f and 2h carry reading uncertainties of about 0.005 eV and 0.05 eV.
- No raw data, images or structure files were available.
