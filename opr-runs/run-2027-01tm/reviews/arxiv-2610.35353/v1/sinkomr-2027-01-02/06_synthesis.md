# Review of "Direct observation of a spin-polarized surface Dirac gap in the antiferromagnetic topological insulator NdBi"

| | |
|---|---|
| Paper | arXiv:2610.35353v1 (listing gives Nature Communications 17, 10841 (2026)) |
| Notices on the paper | none found on the arXiv listing or the DOI record; publisher page not read |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that NdBi has a spin-polarized surface Dirac cone with a 17 ± 2 meV gap in the antiferromagnetic domain with out-of-plane moments, and that the gap needs surface magnetic order. The band mapping, domain selection, momentum-odd spin polarization of the upper cone and the temperature dependence of a hybridization gap are well shown. The gap value and its magnetic origin are less secure. The main reason: the gap is read from two shoulders in a Γ̄ spectrum, fitted with three forced-equal Gaussians, and it is never followed through the Néel temperature; the temperature series in the paper tracks a different, hybridization gap.

**In plain language.** The researchers looked at how electrons behave on the surface of a magnetic crystal. They see the expected surface electrons and their spin clearly. The small energy gap they report is plausible, but it rests on faint features, and the proof that magnetism causes it is incomplete. The wider claims about settling a long debate and enabling a quantum effect at 10 K go beyond the data.

## 2. What the paper establishes

- Domain-selective laser ARPES separates surfaces with C4 and C2 symmetry, consistent with calculations and earlier work (B-01, B-02).
- A Γ̄ surface state with momentum-odd spin polarization on its upper branch exists (C-02, C-03), consistent with earlier identification of this cone.
- Below TN the cone and a second surface band anticross, and this hybridization gap grows on cooling to about 50 meV at 13 K (C-05, E-01). The 1 K temperature steps, the two scan directions and the stability record are good practice.
- Two weak features sit above the bulk peak at Γ̄ on fresh surfaces (D-01).
- Calculations show bulk bands with Dirac-like edges that can mimic a surface cone, and a shorter surface-state decay length in the ordered phase (B-03, D-06).
- Surface-band intensity is reduced at 10 eV compared with 7-9 eV (F-01).
- The measured gap is several times smaller than the earlier 125 meV report (D-05), and MnBi2Te4 surface gaps have been found small or absent (A-01).

## 3. Main problems

No finding is rated Critical: each headline claim survives in a narrower form.

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The 17 ± 2 meV value, its resolution from bulk states and the DFT agreement (C-01, D-02, D-04)

The value comes from one 13 K spectrum fitted with three Gaussians of equal width on a linear background (Fig. S9). The peaks are about 18 meV wide (read from the figure), about as wide as the separation, and far wider than the 2.5 meV instrument resolution. The ± 2 meV is the fit uncertainty only (Supp. Note 11). No other line shape, free widths, gapless alternative or second cleave is shown, although three cleaves are said to agree. The spin-resolved data, at 21 meV resolution, identify the upper branch; their quantitative spectra are at kx = ±0.025 1/Å, and the spin map through Γ̄ (Fig. 3h) does not resolve the two states. The measured value exceeds the calculated 12 meV by 5 meV, 2.5 quoted uncertainties; no theory uncertainty is given, and the computed gap lies about 30 meV from the measured one in energy.

![Gamma-point EDC and three-Gaussian fit](figures/figS9_gamma_edc.png)

*The two components assigned to the surface state are shoulders on the bulk peak. From Fig. S9 of Fukushima et al., arXiv:2610.35353v1; CC BY 4.0; cropped.*

**What holds.** Under the stated model the two shoulders are 17 meV apart, and a gap of order 15-20 meV is plausible; the separate 15 K spectra at 30 minutes and 2 hours (Fig. 5f) show marks with a similar spacing. **Would resolve it:** fits of all cleaves with free widths and alternative models, and spin-resolved spectra at Γ̄.

#### I-2: The link between the Dirac gap and surface magnetism (E-04, E-06, E-07, E-08)

The abstract cites temperature dependence and "controlled surface contamination". The temperature data (Figs. 5a-e, S12) follow only the hybridization gap; the Γ̄ gap is never plotted against temperature. The contamination evidence shown is one four-hour series on a surface exposed to residual gas ("natural surface contamination", p. 9), with no dose, adsorbate or repeat. Surface magnetism is not measured; its loss is inferred from the hybridization gap, whose states extend several atomic layers. Broadening is said to be excluded, but no widths are given and the aged map has more diffuse intensity. No spectrum without surface order is shown to be gapless: the paramagnetic spectrum is one broad peak with a shoulder.

![Fresh and aged surface](figures/figS13_aging.png)

*Compare the region between -0.2 and -0.28 eV in panels c and d. From Fig. S13 of Fukushima et al., arXiv:2610.35353v1; CC BY 4.0; cropped to panels c-e.*

**What holds.** On one surface the Γ̄ double shoulder and the hybridization gap faded together over 3-4 hours. **Would resolve it:** the Γ̄ gap fitted through TN on fresh surfaces; widths against time; controlled, repeated gas dosing.

#### I-3: Assigning the earlier 125 meV gap to bulk bands (F-02)

At 10 eV a broad spectrum fits with two peaks 83 meV apart. That is not 125 meV, and the earlier data were taken at 60-75 eV, where this work has none. The earlier study also reported that its double peak disappears above TN [C-001]. The paper's answer is a calculated bulk gap that grows below TN (Fig. S6e,f, about 100 meV), which is not compared with the earlier spectra. A bulk origin is a reasonable hypothesis (the paper's page 7 says "likely"), not a demonstration. **Would resolve it:** 60-75 eV data on these crystals compared with photon-energy-selected bulk calculations.

#### I-4: Definitive evidence, a resolved discrepancy and QAHE at 10 K (G-01, G-02, G-03)

"Definitive" rests on I-1 and I-2. No MnBi2Te4 data or calculation supports resolving that system's discrepancy; the Discussion itself says only "an important clue". For the quantum anomalous Hall effect, the paper names thin films and gating as routes (pp. 10-11), but the Dirac point lies about 0.27 eV below the Fermi level in a semimetal, and no estimate leads from the gap to a 10 K transport temperature. In MnBi2Te4 the measured transport activation gap (21 K) is far below calculated exchange gaps [C-005]. **Would resolve it:** narrower wording, or a film with the Fermi level in the gap and a transport measurement.

## 4. Minor and cosmetic points

- A-02: reference [20], cited for the early large gaps, is a Bi2Te3/MnBi2Te4 heterostructure film with a temperature-dependent surface gap; nothing opened shows that this gap is a bulk feature [C-006].
- A-03: the 80 meV splitting is at M̄; the cited work does not require protection there [C-001].
- B-04: the resolution simulation omits linewidth.
- B-05 (cosmetic): "> 200 µm" domains is not in the cited note.
- C-04: no error or momentum plot supports "approximately 20%" and its decrease.
- D-03: no data for the other cleaves (Cannot Evaluate).
- E-02: the neutron overlay uses a free scale and a different sample.
- E-03: β = 0.32(6) is also consistent with XY and Heisenberg exponents [C-011].
- E-05: the gap fills; zero splitting is not fitted.
- E-09: the Dirac gap is said to vanish after three hours and, in the same paragraph, after four.
- F-03: the M̄ reassignment is calculation only.
- G-04: temperature evolution of NdBi surface bands had been reported; the Γ̄ anticrossing detail appears new.
- G-05: no test shows a perturbative model fails.
- Other: BL7U and BL07 are both given; SI Note 7 writes Domain-B where C is meant; no data availability statement appears in the arXiv PDF.

## 6. References

The 125 meV, 80 meV and gapless MnBi2Te4 values are reported in the sources opened, with the qualification on the 80 meV above. Reference [20] supports an early large gap only in a related heterostructure system, and attributes it to surface magnetism. Reference [13] supports the small transport gap in part; the 1.4 K figure is not in the preprint read. References [44] and [45] were read in abstract and key passages only. Reference [44] carries a correction notice that was not examined. No reference was found to be misidentified among those whose records were checked.

## 7. Methods

Domain-selective ARPES, the fine temperature series, stability records and neutron domain check are sound. Gap extraction lacks robustness tests. Spin-ARPES is adequate for the upper-branch sign but not for the gap, and a background polarization is not discussed. The aging experiment lacks controls. The DFT reproduces topology and spin signs; the 12 meV value is not tested against U. No per-cleave values or data deposit are given.

## 8. What would settle the open questions

The first two form the smallest set for the main findings.

1. Γ̄ spectra fitted at each temperature through TN, with the paramagnetic data treated by the same models.
2. Fits of every measured cleave with free widths, other line shapes and a gapless alternative; per-cleave table.
3. Controlled gas dosing, repeated, with widths, positions and chemical potential.
4. Spin-resolved spectra at Γ̄ with resolution below the gap.
5. DFT gap against U, with a slab in which only the top layers are disordered.
6. 60-75 eV data on the same crystals.
7. Data and input files in a repository.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-01: laser (S)ARPES unambiguously disentangles surface and bulk | established in part |
| C-02: upper-cone spin reverses across Γ̄ | established |
| C-03: spin-polarized topological surface Dirac cone | established |
| D-02: 17 ± 2 meV gap | established in part |
| D-04: excellent agreement with DFT | established in part |
| E-07: direct link between surface magnetism and gap | established in part |
| E-08: gap only with surface magnetic order | established in part |
| G-01: definitive evidence for an intrinsic gap | established in part |
| G-02: resolves the AFM-TI discrepancy | established in part |

"Established in part" for G-02 means only that the paper offers a clue from NdBi.

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | MnBi2Te4 gap small or absent | 1 | Supported | none | Medium |
| A-02 | Early >50 meV gaps as bulk states | 1 | Partially Supported | Minor | Medium |
| A-03 | 80 meV gap on the side surface | 1 | Partially Supported | Minor | High |
| B-01 | Domain identification by symmetry | 1 | Supported | none | High |
| B-02 | SS1 and SS2 in AFM-C | 1 | Supported | none | High |
| B-03 | Dirac-like bulk bands | 2 | Supported | none | Medium |
| B-04 | Resolution needed to see the cone | 2 | Partially Supported | Minor | Medium |
| B-05 | Spot smaller than domains | 1 | Partially Supported | Cosmetic | Medium |
| C-01 | Disentangling surface and bulk | 2 | Partially Supported | Major | High |
| C-02 | Spin reversal on the upper branch | 2 | Supported | none | Medium |
| C-03 | A spin-polarized topological surface cone | 2 | Supported | none | Medium |
| C-04 | Spin magnitude about 20% and falling with kx | 2 | Partially Supported | Minor | Medium |
| C-05 | M shape from hybridization | 2 | Supported | none | Medium |
| D-01 | Two features at Γ̄ in AFM-C | 2 | Supported | none | Medium |
| D-02 | Gap of 17 ± 2 meV | 2 | Partially Supported | Major | Medium |
| D-03 | Same gap in several samples | 2 | Cannot Evaluate | Minor | High |
| D-04 | Excellent agreement with DFT | 2 | Partially Supported | Major | Medium |
| D-05 | About ten times smaller than 125 meV | 1 | Supported | none | High |
| D-06 | Calculated decay length | 2 | Supported | none | Medium |
| E-01 | Hybridization gap grows on cooling | 2 | Supported | none | High |
| E-02 | ΔHyb follows the neutron order parameter | 2 | Partially Supported | Minor | Medium |
| E-03 | Exponent matches 3D Ising | 2 | Partially Supported | Minor | High |
| E-04 | ΔHyb as a probe of surface magnetism | 2 | Partially Supported | Major | Medium |
| E-05 | ΔHyb vanishes after four hours | 2 | Partially Supported | Minor | Medium |
| E-06 | Broadening ruled out | 2 | Unsupported | Major | Medium |
| E-07 | A direct link between surface magnetism and the Dirac gap | 3 | Partially Supported | Major | Medium |
| E-08 | Gap only with surface magnetic order | 3 | Partially Supported | Major | Medium |
| E-09 | The two closures coincide | 2 | Partially Supported | Minor | High |
| F-01 | Lower photon energy favours the surface states | 1 | Supported | none | Medium |
| F-02 | Large gaps shown to be bulk | 2 | Unsupported | Major | Medium |
| F-03 | M̄ gap reassigned to bulk | 2 | Partially Supported | Minor | Medium |
| G-01 | Definitive evidence for an intrinsic gap | 3 | Partially Supported | Major | Medium |
| G-02 | Resolves the theory-experiment discrepancy in AFM-TIs | 3 | Partially Supported | Major | High |
| G-03 | QAHE at about 10 K | 3 | Unsupported | Major | Medium |
| G-04 | Previously unexplored temperature evolution | 2 | Partially Supported | Minor | Medium |
| G-05 | Beyond a perturbative framework | 2 | Unsupported | Minor | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Honma et al., Antiferromagnetic topological insulator with selectively gapped Dirac cones, Nat. Commun. 14, 7396 (2023) (doi:10.1038/s41467-023-42782-6) | full_text | confirmed |
| C-002 | Yamamoto et al., Spin splitting in the surface electronic structure of antiferromagnet NdBi, Phys. Rev. Research 7, L022005 (2025) (doi:10.1103/PhysRevResearch.7.L022005) | full_text | confirmed |
| C-003 | Schrunk et al., Emergence of Fermi arcs due to magnetic splitting in an antiferromagnet, Nature 603, 610 (2022) (doi:10.1038/s41586-022-04412-x) | abstract | confirmed |
| C-004 | Wang et al., Unconventional surface state pairs in a high-symmetry lattice with anti-ferromagnetic band-folding, Commun. Phys. 6, 78 (2023) (doi:10.1038/s42005-023-01180-6) | abstract | confirmed |
| C-005 | Deng et al., Quantum anomalous Hall effect in intrinsic magnetic topological insulator MnBi2Te4, Science 367, 895 (2020) (doi:10.1126/science.aax8156) | full_text | confirmed |
| C-006 | Rienks et al., Large magnetic gap at the Dirac point in Bi2Te3/MnBi2Te4 heterostructures, Nature 576, 423 (2019) (doi:10.1038/s41586-019-1826-7) | full_text | confirmed |
| C-007 | Hao et al., Gapless surface Dirac cone in antiferromagnetic topological insulator MnBi2Te4, Phys. Rev. X 9, 041038 (2019) (doi:10.1103/PhysRevX.9.041038) | abstract | confirmed |
| C-008 | Sobota, He, Shen, Angle-resolved photoemission studies of quantum materials, Rev. Mod. Phys. 93, 025006 (2021) (doi:10.1103/RevModPhys.93.025006) | full_text | confirmed |
| C-009 | Sánchez-Barriga et al., Nonmagnetic band gap at the Dirac point of the magnetic topological insulator (Bi1−xMnx)2Se3, Nat. Commun. 7, 10559 (2016) (doi:10.1038/ncomms10559) | abstract | confirmed |
| C-010 | Jozwiak et al., Widespread spin polarization effects in photoemission from topological insulators, Phys. Rev. B 84, 165113 (2011) (doi:10.1103/PhysRevB.84.165113) | abstract | confirmed |
| C-011 | Guida and Zinn-Justin, Critical exponents of the N-vector model, J. Phys. A 31, 8103 (1998) (doi:10.1088/0305-4470/31/40/006) | full_text | confirmed |

## Appendix C: Limits of this review

- The arXiv v1 was reviewed. The published version and its publisher page were not read (sign-in redirect), so changes made on publication are unknown. Readers should check values against the published version.
- Supplementary Movie 1 was not available.
- All outside sources were read as arXiv versions. Sources marked "abstract" were read only in abstract and key passages.
- No raw data: fits were not repeated. Widths and energies read from figures carry a few meV of reading uncertainty.
- Reference 61 and the background references not listed in Phase 1 were not checked.
- The correction on reference [44] was not examined.
- "Citation verification: all" means every outside source this review relies on was opened and checked, at the access level in Appendix B; it does not mean each was read in full.
