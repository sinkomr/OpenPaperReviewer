# Review of "Polymer-free Assembly of Unencapsulated van der Waals Heterostructure Devices"

| | |
|---|---|
| Paper | arXiv:2609.21120v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper presents muscovite mica as one material for picking up, stacking, supporting and masking van der Waals flakes without a polymer stamp. The mechanical steps are shown: a trilayer stack was assembled and kept on mica, pickup of few-layer graphene improved strongly on heating (15 of 16 at 150 °C against 1 of 9 at 25 °C), and a mica flake defined Ni contacts without lithography. The claim that matters most to the intended use, surfaces ready for scanning tunneling microscopy, is shown only for multilayer MoS2 released onto gold, not for any assembled heterostructure, and the paper does not exclude that the imaged face was created by the flake splitting. The after-deposition AFM image shows particles that the before image does not, although the text reports no detectable degradation. The transport result is in supplementary material that could not be obtained.

**In plain language.** The authors use thin sheets of mica as a clean tool for stacking atom-thick crystals and for covering parts of them while metal is added. The stacking and covering work in the examples shown. It is not yet shown that the finished stacks are clean enough for atom-scale microscopy. One check of cleanliness after adding metal appears to disagree with the pictures.

## 2. What the paper establishes

- A three-layer graphene/hBN/graphene stack can be assembled by successive pickup and used on the mica that carried it (C-01).
- Pickup of few-layer graphene is far more successful at 150 °C than at 25 or 75 °C, with outcomes counted in four classes (B-07). Reporting counted outcomes, failures included, is a strength.
- Mica flakes placed with a PPC-tipped needle work as removable shadow masks (D-01, D-04, D-07).
- A MoS2 surface moved with a mica stamp onto Au(111) and annealed can be imaged with atomic resolution (A-02, part of A-01).
- Cited background on adhesion hierarchy and adhesion against temperature matches the earlier mica work (B-04, B-10, F-03).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: STM suitability is not shown for the structures the paper is about (A-01, F-01)

All STM data are on MoS2 on Au(111) (Fig. 1). The assembled stacks (Figs. 2, 3) were examined by optical microscopy, AFM and Raman only. Their exposed face touched SiO2 during exfoliation, not mica, and the stacks then went through pickup and flipping and, for one, masking and metal deposition. Babich et al. report residue-free mica-assembled surfaces by AFM and conductive AFM [C-002], so the claim is plausible; it is not demonstrated here. STM or STS on a contacted, gated stack made by the route would settle it. The same preprint already used a broken-off mica cantilever as a device substrate, so the added content here is mainly the mica mask, the counted graphene pickup and the MoS2 STM.

#### I-2: The imaged face may not be the one mica touched (A-05)

Au(111) was chosen for strong adhesion to dichalcogenides, and that adhesion is what allows gold-assisted splitting of layered crystals [C-004] (abstract read). A multilayer flake that split on release would expose a new face, clean whatever the stamp did. The observed gap argues against a metallized monolayer only, not against a split higher up. Tracking the thickness of the same flakes on SiO2, mica and gold, or transferring a monolayer, would settle it.

#### I-3: Particles after masking and deposition are not addressed (D-02, D-05)

Fig. 3f shows a chain of bright particles along the lower edge of top MLG1, and particles and trails on hBN. Fig. 2d, the same flake before deposition, has no such chain, yet the text says the surface "appears unperturbed" and calls the processing contamination-free. The two images differ in field and colour scale, and the particles' origin is unknown (mask or PDMS residue, Ni under the mask, dust between scans, tip effect). Same-area, same-scale images before and after, and STM or chemical mapping under the mask, would settle it.

#### I-4: The transport demonstration cannot be checked (E-01, E-04)

The abstract's gate-dependent transport rests on Figs. S10-S11, which were not available. The main text gives no mobility, gate range or leakage, and, while it says the device was made to validate the stacking and contact patterning, does not describe how its 50 nm Pd contacts were patterned. This is Cannot Evaluate, not a finding against the result.

## 4. Minor and cosmetic points

- A-03: the gap is labelled 1.4 eV, but the plotted onsets (-0.74 and +0.43 V) and the drawn arrow span about 1.2 V. Lu et al. give 1.2 ± 0.1 eV for a 6-layer film and about 1.3 eV for bulk MoS2 [C-001].
- A-04: separate resolution of S and Mo sites is not shown.
- A-07: no polymer-stamp control.
- B-05: ">90%" matches 15/16 at 150 °C only when folded or partial pickups count, as the paper defines yield (95% Wilson interval 72-99%); fully intact pickup was 7/16 (44%). No flake areas are reported for the 1000 µm² limit.
- B-06: the 120-180 °C window has no counted trials at 120 or 180 °C; all 37 are at 25, 75 and 150 °C. The temperature dependence itself stands.
- B-01: no release data. B-02: untested hierarchy; state it in work of adhesion. B-03: cited abstracts show protein adsorption, not a polarity comparison with SiO2.
- B-08, B-11, B-12, C-05, C-06, D-06: asserted without data.
- B-09: the temperature dependence attributed to the SiN paper is not in its main text; its supplement was not read.
- C-02: blisters and particles in Fig. 2c-e; no roughness or height scale.
- C-04: the stack spectrum has a peak at 1360 cm⁻¹, between the hBN-only peak (1366 cm⁻¹) and the usual D position; BLG alone was not measured.
- E-02, E-03: data in the unavailable supplement.
- F-02: ref. 10 is, by its abstract, STM of graphene on BN, not of precursor-grown samples.
- Cosmetic: "that that"; "are including in"; ref. 36 carries a leftover database note; the arXiv comment lists 4 figures and the PDF has 3.

## 6. References

Ref. 25 supports its uses and already contains the mica-as-substrate route. Ref. 28 supports the gold adhesion statement and also shows the splitting risk. Ref. 29 gives 1.2 ± 0.1 eV (6 layers) and about 1.3 eV (bulk), not 1.4 eV. Refs. 35-37 support their uses in kind. Refs. 31-33 support protein adsorption at most (33 not read). Ref. 10 does not evidently concern precursor growth. Ref. 18's temperature dependence was not found in the main article. All 37 records in the paper's list matched; no retraction was found. Correction notices are on record for refs 6 and 16 (background; not read).

## 7. Methods

Counted pickup outcomes are sound practice. Gaps: no methods section or data statement; STS settings and gap criterion, Raman settings and AFM processing not stated; no polymer control; before and after AFM not matched in scale; one stack and one device documented in the main text.

## 8. What would settle the open questions

1. STM/STS on a contacted heterostructure made entirely by the route (with item 2, the smallest set for the Major findings on STM).
2. Flake thickness tracked through release onto gold, or a monolayer transfer.
3. Same-area, same-scale AFM before masking and after removal.
4. Posting Figs. S1-S11, with mask route and numbers for the transport device.
5. Counted pickup trials at 120 and 180 °C with flake areas.
6. A matched polymer-stamp control.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: clean surfaces for atomic-resolution STM | established in part |
| B-07: temperature dependence of pickup quantified | established |
| C-01: sequential pickup on mica without release | established |
| D-01: mica flakes as shadow masks | established |
| E-01: gate-dependent transport | not established (supplement unavailable; cannot be evaluated) |
| F-01: integrated route for surface-sensitive spectroscopy | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Clean surfaces for atomic-resolution STM | 2 | Partially Supported | Major | Medium |
| A-02 | Surface clean apart from particles | 1 | Supported | none | Medium |
| A-03 | Gap 1.4 eV | 1 | Contradicted | Minor | High |
| A-04 | S and Mo lattice resolved | 1 | Partially Supported | Minor | Medium |
| A-05 | Imaged face touched mica | 2 | Unsupported | Major | Medium |
| A-06 | Polymer contact leaves residue | 1 | Supported | none | Medium |
| A-07 | No post-transfer cleaning needed | 2 | Partially Supported | Minor | Medium |
| B-01 | Pickup and release rise with T | 1 | Partially Supported | Minor | High |
| B-02 | Interfacial-energy hierarchy | 2 | Unsupported | Minor | Medium |
| B-03 | Mica polar, binds proteins | 1 | Partially Supported | Minor | Medium |
| B-04 | Receiver must adhere more strongly | 1 | Supported | none | Medium |
| B-05 | >90% yield up to 1000 µm² | 2 | Partially Supported | Minor | Medium |
| B-06 | 120-180 °C window | 2 | Unsupported | Minor | High |
| B-07 | Pickup vs temperature quantified | 1 | Supported | none | High |
| B-08 | Adsorbate attribution | 2 | Unsupported | Minor | High |
| B-09 | SiN similar T dependence | 1 | Cannot Evaluate | Minor | Low |
| B-10 | AFM adhesion falls with T | 1 | Supported | none | Medium |
| B-11 | Ageing and non-uniformity lower yield | 1 | Unsupported | Minor | High |
| B-12 | hBN-stamp pickup quantitative | 1 | Unsupported | Minor | Medium |
| C-01 | Sequential pickup on mica | 1 | Supported | none | High |
| C-02 | Flat, largely clean surfaces | 1 | Partially Supported | Minor | Medium |
| C-03 | G width 14 cm⁻¹ | 1 | Supported | none | Medium |
| C-04 | No D band, undamaged | 1 | Partially Supported | Minor | Medium |
| C-05 | 0-1000 K, negligible outgassing | 1 | Unsupported | Minor | Medium |
| C-06 | Fewer strain cycles | 2 | Unsupported | Minor | High |
| D-01 | Mica shadow masks | 2 | Supported | none | High |
| D-02 | No degradation after mask removal | 2 | Contradicted | Major | Medium |
| D-03 | MLG1 RMS 0.1 nm | 1 | Supported | none | Medium |
| D-04 | Sharp, conformal edges | 1 | Supported | none | Medium |
| D-05 | Contamination-free processing | 2 | Unsupported | Major | High |
| D-06 | Masks protect in storage | 1 | Unsupported | Minor | High |
| D-07 | PPC away from stack | 1 | Supported | none | Medium |
| E-01 | Gate-dependent transport | 1 | Cannot Evaluate | Major | High |
| E-02 | Neutrality point shifts on anneal | 1 | Cannot Evaluate | Minor | High |
| E-03 | Pd contacts explain doping | 1 | Cannot Evaluate | Minor | High |
| E-04 | Compatible with gated devices | 2 | Cannot Evaluate | Major | High |
| F-01 | Integrated route for surface spectroscopy | 2 | Partially Supported | Major | Medium |
| F-02 | In situ growth preferred | 1 | Partially Supported | Minor | Medium |
| F-03 | Mica recently emerged | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Lu, C. P. et al., Bandgap, mid-gap states, and gating effects in MoS2, Nano Letters 14, 4628 (2014) | full_text | corrected |
| C-002 | Babich, I. et al., Polymer-free van der Waals assembly of 2D material heterostructures using muscovite crystals, Nature Communications (2026) | full_text | confirmed |
| C-003 | Babich, I. et al., Polymer-free van der Waals assembly of 2D material heterostructures using muscovite crystals, Nature Communications (2026) | full_text | confirmed |
| C-004 | Velický, M. et al., Mechanism of gold-assisted exfoliation of centimeter-sized transition-metal dichalcogenide monolayers, ACS Nano 12, 10463 (2018) | abstract | confirmed |
| C-005 | Wang, W. et al., Clean assembly of van der Waals heterostructures using silicon nitride membranes, Nature Electronics 6, 981 (2023) | full_text | confirmed |
| C-006 | Ferrari, A. C. and Basko, D. M., Raman spectroscopy as a versatile tool for studying the properties of graphene, Nature Nanotechnology 8, 235 (2013) | full_text | confirmed |
| C-007 | Decker, R. et al., Local electronic properties of graphene on a BN substrate via scanning tunneling microscopy, Nano Letters 11, 2291 (2011) | abstract | confirmed |
| C-008 | Radmacher, M. et al., Direct observation of enzyme activity with the atomic force microscope, Science 265, 1577 (1994) | abstract | confirmed |
| C-009 | Raab, A. et al., Antibody recognition imaging by force microscopy, Nature Biotechnology 17, 901 (1999) | abstract | confirmed |
| C-010 | Riener, C. K. et al., Simple test system for single molecule recognition force microscopy, Analytica Chimica Acta 479, 59 (2003) | metadata | unverified |
| C-011 | McKenzie, J., Sharma, N. and Liu, X., Fabrication of pristine 2D heterostructures for scanning probe microscopy, APL Materials 12, 070602 (2024) | abstract | confirmed |
| C-012 | Kinoshita, K. et al., Dry release transfer of graphene and few-layer h-BN by utilizing thermoplasticity of polypropylene carbonate, npj 2D Materials and Applications 3, 22 (2019) | full_text | confirmed |
| C-013 | Addou, R., Colombo, L. and Wallace, R. M., Surface defects on natural MoS2, ACS Applied Materials & Interfaces 7, 11921 (2015) | abstract | confirmed |
| C-014 | Tien, D. H. et al., Characterization of graphene-based FET fabricated using a shadow mask, Scientific Reports 6, 25050 (2016) | full_text | confirmed |
| C-015 | Huard, B. et al., Evidence of the role of contacts on the observed electron-hole asymmetry in graphene, Physical Review B 78, 121402 (2008) | abstract | confirmed |
| C-016 | Vaňo, V. et al., Artificial heavy fermions in a van der Waals heterostructure, Nature 599, 582 (2021) | full_text | confirmed |

## Appendix C: Limits of this review

- Supplementary Figs. S1-S11 and Note 1 were not available.
- C-010 (the paper's ref. 33) was confirmed by record only; no verdict rests on it.
- C-004, C-007 to C-009, C-011, C-013 and C-015 were read as abstracts only.
- The journal version and supplement of ref. 25, and the supplement of ref. 18, were not read.
- Values from figures were read from rendered crops; no raw data exist for this review.
