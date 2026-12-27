# Review of "Molecular Beam Epitaxy of AgTaO3"

| | |
|---|---|
| Paper | arXiv:2609.30229, v1 |
| Notices on the paper | none found (arXiv abstract page and bibliographic records); a journal version exists, doi:10.1116/6.0005937, not reviewed [C-014] |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. Supplementary figures S1-S7 were not available, so XPS, AFM, full diffraction scans and all EDX results could not be judged.

## 1. Summary

The paper reports MBE growth of AgTaO3 on SrTiO3 (001) and (111). The diffraction and microscopy shown establish an epitaxial, coherently strained film on (001) with a continuous, coherent lattice in the imaged region, and a coherent lower part of about 10 nm on (111). The main limit is that the general statements of high quality for both films go further than the evidence: the upper part of the (111) film is disordered, as the paper itself reports, and no cation composition is quantified in the main text. Two smaller points matter to anyone reusing numbers: the printed rocking-curve widths are about 2 to 2.5 times narrower than the plotted curves, and the structure attributed to Soon et al. is R-3m where their abstract says R-3c.

**In plain language.** The authors made thin crystalline layers of a silver tantalate. One orientation looks very good under X-rays and the electron microscope. The other is good only near the bottom and turns disordered above. The exact silver-to-tantalum ratio is not shown, and a few numbers and literature statements need correction.

## 2. What the paper establishes

- A (001) AgTaO3 film of about 28 nm that is coherent with SrTiO3 (C-03), with uniform thickness from Laue fringes (C-02, fringe part) and no visible extended defects in the imaged region (D-01). RSM and STEM are independent and agree.
- A (111) film whose lower ordered part, about 10 nm, is coherent with the substrate within the map's resolution (C-04, D-04).
- Rocking curves of film and substrate have similar widths on both orientations (C-07).
- Lattice mismatch values, the (001) out-of-plane constant and the (111) spacing recompute or agree with the figures (C-01, C-09, C-12, C-13).
- The growth sequence is described (B-01), and RHEED observations match Fig. 1 (B-02 to B-04).
- The paper reports the (111) disorder openly in its abstract and results.
- No earlier MBE growth of AgTaO3 was found (E-01).
- The recipe yields a coherent single-crystal (001) film, so a synthesis route is demonstrated; its robustness and the film stoichiometry are not tested (E-04).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Quality statements reach further than the evidence, mainly for the (111) film (C-08, D-03, E-03)

The summary says STEM "confirms the high crystalline quality of the samples and does not show any extended defects", and the abstract calls films on both orientations high-quality. Fig. 3c and p. 7 show that the (111) film loses order above about 10 nm into a Ta-rich region, roughly the top third or more of 17 nm (D-03, E-03). Equal rocking widths show that the diffracting, ordered part copies the substrate's mosaic; they do not probe the disordered part, point defects or cation ratio (C-08). No Ag:Ta value is given for either film in the main text, one film per orientation is shown, and the dosing recipe and growth temperature of each film are not stated (E-03). Supplementary EDX (Figs. S6, S7) was not available and may bear on composition. What would resolve it: restrict the quality statements to (001) and the lower part of (111), measure Ag:Ta for both films, and report repeat growths with dosing details.

## 4. Minor and cosmetic points

- **Rocking-curve widths (C-05, C-06).** At half maximum the plotted curves measure about 0.013 and 0.014 deg for (001) film and substrate (printed 0.0055 and 0.0050) and about 0.044 and 0.050 deg for (111) (printed 0.0178 and 0.0210), after removing the drawn line width, with about ±0.004-0.005 deg reading uncertainty. The curves are split at the top, so the labels may describe one lobe; the definition should be stated. The film-to-substrate comparison still holds.
- **Expanded c-axis (C-11, C-10).** No elastically expected value is given. With r = 2c12/c11 between 0.27 and 0.86, c would be 3.931-3.944 Å against 3.9429 Å measured, so the excess is zero to about 0.012 Å, against 0.035 Å for KTaO3 [C-009]. The PLD value 3.935 Å could not be checked [C-008].
- **Structure history (A-05, A-04).** Soon et al. favour R-3c, not R-3m [C-003]. Ref. 19's listed title says orthorhombic while the text says it assigned R3c; the source was not reached.
- **Antiferroelectric storage (A-02).** The cited works are on AgNbO3-based materials; AgTaO3 is reported as a quantum paraelectric [C-005, C-006, C-003, C-007].
- **Interfaces (D-02, C-02).** "Abrupt" should read coherent: the paper's own EDX finds intermixing, and fringes do not test chemical sharpness.
- **Mechanism for the Ta-rich region (D-07).** Offered as possibilities; nothing distinguishes them.
- **(111) map label (C-14).** The plotted coordinates are those of a {211} reflection, not 201.
- **Data link (E-05).** "10.34863/xxxx" is a placeholder and returned 404.
- **Not checkable (A-06, A-08, B-05, B-06, B-07, C-10, D-05, D-06).** Missing supplement or unopened sources.
- **Cosmetic, outside the registry.** Fig. 2 caption repeats (b), (c) for panels e, f; Fig. 2c tick labels end "23.4, 23.4"; 5.5281 Å is called apc; the plotted (001) in-plane Q is about 1.5% below 1/aSTO; "Vecco", "receptively".

## 6. References

The permittivity and loss statement holds on data reproduced in a review the paper does not cite [C-007], not on anything shown to be in refs 15-17. Supported: ref 32 (bulk constants), ref 28 (intermixing as a possibility), ref 18 (orthorhombic). In part: ref 29 (KTaO3 result correct, "comparable" not). Not supporting the statement as written: ref 20 for R-3m; refs 15 and 17 for AgTaO3 antiferroelectric storage. Could not be judged: refs 16, 19, 22 (temperatures), 26 (lattice value and method).

## 7. Methods

Growth: sources and fluxes described; no composition or dosing detail. XRD: the right measurements for strain state; widths, uncertainties and the strained-lattice comparison need attention. STEM: clear images, one lamella each; EDX only in the unavailable supplement. XPS and AFM: not checkable. Replication and data link: not reported and placeholder.

## 8. What would settle the open questions

No finding is Critical. In order of weight:
1. Quantitative Ag:Ta for both films (RBS, ICP or calibrated EDX).
2. Repeat growths with dosing, temperature and Ag flux stated, including (111) films at different Ag supply.
3. Supplementary Figs. S1-S7, with EDX interface widths.
4. Raw rocking curves and the FWHM definition.
5. A computed or measured Poisson ratio for the expected c-axis.
6. Corrected literature statements and a resolving data DOI.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-03: (001) coherently strained | established |
| C-04: (111) coherently strained | established |
| C-07: Widths comparable to substrate | established |
| C-08: High structural perfection | established in part |
| D-01: (001) coherent, low defect | established |
| D-03: Both samples high quality, no defects | established in part |
| D-04: (111) ordered to 10 nm | established |
| D-05: Ta-rich, Ag-depleted surface | not established |
| D-06: Narrow intermixing | not established |
| E-01: First MBE synthesis | established |
| E-03: High-quality films, both orientations | established in part |
| E-04: Effective synthesis route | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | High permittivity, low loss | 1 | Supported | - | Medium |
| A-02 | Antiferroelectric storage potential | 1 | Unsupported | Minor | Medium |
| A-03 | Early synthesis, orthorhombic | 1 | Supported | - | Medium |
| A-04 | Belyaev assigned R3c | 1 | Cannot Evaluate | Minor | Low |
| A-05 | Soon et al. proposed R-3m | 1 | Contradicted | Minor | Medium |
| A-06 | Bulk phase sequence | 1 | Cannot Evaluate | Minor | Medium |
| A-07 | Bulk lattice constants | 1 | Supported | - | Medium |
| A-08 | Ag2O decomposes first | 1 | Cannot Evaluate | Minor | Low |
| B-01 | Sequential Ag/TaO2 growth | 1 | Supported | - | Medium |
| B-02 | RHEED streaks, first layer | 1 | Supported | - | Medium |
| B-03 | Extra spots vanish | 1 | Supported | - | Medium |
| B-04 | (111) RHEED cloudy at end | 1 | Supported | - | High |
| B-05 | XPS Ag 3d values | 1 | Cannot Evaluate | Minor | Medium |
| B-06 | Ta is 5+ | 1 | Cannot Evaluate | Minor | Medium |
| B-07 | AFM roughness | 1 | Cannot Evaluate | Minor | Medium |
| C-01 | Lattice mismatch values | 1 | Supported | - | High |
| C-02 | Fringes imply abrupt interface | 1 | Partially Supported | Minor | High |
| C-03 | (001) coherently strained | 1 | Supported | - | High |
| C-04 | (111) coherently strained | 1 | Supported | - | Medium |
| C-05 | (001) rocking widths | 1 | Contradicted | Minor | Medium |
| C-06 | (111) rocking widths | 1 | Contradicted | Minor | Medium |
| C-07 | Widths comparable to substrate | 1 | Supported | - | High |
| C-08 | High structural perfection | 2 | Partially Supported | Major | Medium |
| C-09 | (001) c = 3.9429 Å | 1 | Supported | - | Medium |
| C-10 | Larger than PLD film | 1 | Cannot Evaluate | Minor | Medium |
| C-11 | Discrepancy comparable to KTaO3 | 2 | Unsupported | Minor | Medium |
| C-12 | (111) spacing near bulk | 1 | Supported | - | High |
| C-13 | Small mismatch explains it | 1 | Supported | - | Medium |
| C-14 | (111) RSM index 201 | 1 | Contradicted | Cosmetic | High |
| D-01 | (001) coherent, low defect | 2 | Supported | - | Medium |
| D-02 | Abrupt interfaces | 2 | Partially Supported | Minor | High |
| D-03 | Both samples high quality, no defects | 2 | Partially Supported | Major | High |
| D-04 | (111) ordered to 10 nm | 1 | Supported | - | Medium |
| D-05 | Ta-rich, Ag-depleted surface | 1 | Cannot Evaluate | Minor | Low |
| D-06 | Narrow intermixing | 1 | Cannot Evaluate | Minor | Low |
| D-07 | Cause of Ta-rich region | 2 | Unsupported | Minor | Medium |
| D-08 | Intermixing relieves polarity | 1 | Supported | - | Medium |
| E-01 | First MBE synthesis | 2 | Supported | - | Medium |
| E-02 | Thin-film work limited | 1 | Supported | - | Medium |
| E-03 | High-quality films, both orientations | 2 | Partially Supported | Major | High |
| E-04 | Effective synthesis route | 2 | Supported | - | Medium |
| E-05 | Data at stated DOI | 1 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | M. Wolcyrz and M. Lukaszewski, The crystal structure of the room-temperature phase of AgTaO3, Z. Kristallogr. 177, 53 (1986) | abstract | confirmed |
| C-002 | M. Francombe and B. Lewis, Structural and electrical properties of silver niobate and silver tantalate, Acta Crystallogr. 11, 175 (1958) | abstract | confirmed |
| C-003 | H. P. Soon, H. Taniguchi and M. Itoh, Dielectric and soft-mode behaviors of AgTaO3, Phys. Rev. B 81, 104105 (2010) | abstract | confirmed |
| C-004 | J. Li et al., A high-resolution neutron diffraction and electron diffraction study of the structure and phase transitions in AgTaO3, APL Materials 13, 091112 (2025) | abstract | confirmed |
| C-005 | L. Zhao, Q. Liu, J. Gao, S. Zhang and J.-F. Li, Lead-free antiferroelectric silver niobate tantalate with high energy storage performance, Adv. Mater. 29, 1701824 (2017) | abstract | confirmed |
| C-006 | Z. Liu et al., Antiferroelectrics for energy storage applications: a review, Adv. Mater. Technol. 3, 1800111 (2018) | abstract | confirmed |
| C-007 | D. Fu and M. Itoh, Ferroelectricity in silver perovskite oxides, arXiv:1108.5819 (2011) | full_text | confirmed |
| C-008 | T. Tachikawa, H. Y. Hwang and Y. Hikita, Enhancing the barrier height in oxide Schottky junctions using interface dipoles, Appl. Phys. Lett. 111, 091602 (2017) | abstract | confirmed |
| C-009 | T. Schwaigert et al., Above room temperature ferroelectricity in epitaxially strained KTaO3, Adv. Mater. 38, e74366 (2026) | full_text | confirmed |
| C-010 | T. Schwaigert et al., Molecular beam epitaxy of KTaO3, J. Vac. Sci. Technol. A 41 (2023) | full_text | confirmed |
| C-011 | T. C. Kaspar, T. Droubay, S. A. Chambers and P. S. Bagus, Spectroscopic evidence for Ag(III) in highly oxidized silver films by X-ray photoelectron spectroscopy, J. Phys. Chem. C 114, 21562 (2010) | abstract | confirmed |
| C-012 | M. Valant, A.-K. Axelsson and N. Alford, Review of Ag(Nb,Ta)O3 as a functional material, J. Eur. Ceram. Soc. 27, 2549 (2007) | metadata | unverified |
| C-013 | I. Belyaev, T. Lupeiko and V. Nalbandyan, Orthorhombic silver metatantalate and solid solutions of system (Ag,Na)TaO3, Ag(Nb,Ta)O3 (1978) | none | unverified |
| C-014 | T. Schwaigert et al., Molecular beam epitaxy of AgTaO3, J. Vac. Sci. Technol. A 45, 012702 (journal version of the reviewed preprint) | abstract | confirmed |

## Appendix C: Limits of this review

- Supplementary Figs. S1-S7 were not obtained: no arXiv ancillary files; the journal version's figshare host is blocked by this session's network settings and the publisher page refused access.
- Refs 16 and 19 were not opened; refs 15, 17, 18, 20, 22, 26, 32, 33 were read as abstracts only.
- Refs 1-14, 21, 23-25, 27, 30, 31, 34-38 were not checked.
- Figure values come from pixel readings of the PDF, not raw data.
- The journal version may differ from v1; it was not compared beyond its abstract.
- No person has checked this review.
