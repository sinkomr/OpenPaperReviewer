# Review of "Co-Catalyst-Free Photocatalysis of Black High-Entropy Perovskite Rich in Intrinsic Oxygen Vacancies"

| | |
|---|---|
| Paper | arXiv:2612.01838v1 |
| Notices on the paper | none found on the arXiv abstract page; publisher page not opened |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper makes (Sr1/2Ba1/2)(Ti1/3Fe1/3Sn1/3)O3 by high-pressure torsion and by sol-gel, and reports that the black powders evolve H2 and reduce CO2 without a co-catalyst. A predominantly cubic perovskite, a black powder that absorbs out to 900 nm, and H2 evolution without Pt (mostly with methanol) are shown. The explanation is not: the 5.5% vacancy content is charge-balance arithmetic, nothing separates vacancies from iron as the cause of the colour, and the band positions rest on an assumed gap. The "20 times BaTiO3" figure is methanol reforming rather than water splitting, the carbon in CO and CH4 is not traced to CO2, and one replicate curve in Fig. 8b coincides with the curve of the other synthesis route.

**In plain language.** The researchers made a black oxide powder that releases some hydrogen under a strong lamp, mostly when alcohol is added to help. The paper's explanation for why it works has not been tested. Some figures and sentences disagree with each other and should be corrected.

## 2. What the paper establishes

- A predominantly cubic perovskite forms by both routes, with even element distribution at the micrometre scale (A-02, A-03, A-04, A-06; A-01 in part).
- Both powders are black and absorb far more visible light than the BaTiO3 used; no edge is seen up to 900 nm (C-01, C-03).
- H2 is measured without Pt, with and without methanol (D-01, D-05); adding Pt lowered it (D-06); three 3 h cycles overlap (D-09).
- CO and CH4 are detected under irradiation, with the plotted initial rates (E-02; E-01 in part).
- Fitted O 1s components after and before reaction differ between the routes as described (B-08, F-03).

Done well: two synthesis routes, three reaction conditions for H2, a stated repeat synthesis, a 24 h CO2 run, and post-reaction XRD and XPS. The paper says plainly that the band gap and conduction band were not measured.

## 3. Main problems

### 3.1 Critical

#### I-1: Vacancies are not shown to cause the black colour (C-02)

The only contrast is with white BaTiO3 (Fig. 12b), which differs in Fe, Sn, Sr and vacancies at once. Iron-containing oxides can be dark without vacancies (my judgement, not a checked source). Resolve it by varying oxygen content at fixed composition, or with vacancy-poor Fe-containing controls.

#### I-2: The attribution to band structure and active sites has no independent support (C-06)

The valence band comes from an onset above the Fermi level (I-6), the gap of 2 to 3 eV is assumed (I-6), and no active-site measurement is made. Sec. 4.2 says the conduction band could not be established and argues from the observed activity. Mott-Schottky or inverse photoemission and a site measurement would test it.

### 3.2 Major

#### I-3: Iron valence and vacancy content are assumed, and the XPS does not support them (B-01, B-03, B-04)

Fe 2p splittings read from Figs. 3d, 4d and 11 are 9.2 to 10.0 eV; a ferrite analysis uses 13.3 eV [C-003]. No fit, background or satellite is shown, and Fe4+ is not considered, although it is reported in a calcined strontium ferrite [C-003]. The 5.5% follows from all-Fe3+ charge balance and is an upper-type nominal value, not a measurement. The higher vacancy content of the HPT sample rests on O 1s areas, a disputed vacancy measure [C-004], and an Fe-dominated EPR line. Raw XPS data, Mössbauer spectroscopy and a titration or thermogravimetric oxygen measurement would settle it.

#### I-4: Hydrogen claims: methanol, not water splitting; no oxygen (D-02, D-03)

Pure water gives 0.05 and 0.02 mmol/g in 3 h and no O2 is reported, so overall water splitting is not shown [C-009]. The ratio of about 20 over BaTiO3 (0.249/0.013 = 19, 0.273/0.013 = 21) uses the methanol runs, and Fig. 12c, captioned as water splitting without a co-catalyst, plots those runs (0.75 and 0.82 mmol/g). The BaTiO3 powder is not described. Correct the wording and measure O2.

#### I-5: One replicate curve coincides with the other sample (D-08)

In Fig. 8b the sol-gel "Sample #1" points equal the HPT "Sample #1" points of Fig. 8a (0.06, 0.135, 0.32, 0.46, 0.565, 0.747 mmol/g). Marker centres at 90 to 180 min agree within 1 image pixel, about 0.003 mmol/g, while the paper states GC scatter below 10%. The sol-gel cycling and Fig. 12c follow sample #2. The raw records and a corrected panel would settle it.

![Fig. 8a and 8b of the paper](figures/fig8ab.png)

*What to look at: the filled red circles in (a) and (b). From Fig. 8 of Gao et al., arXiv:2612.01838v1; cropped to panels a and b.*

#### I-6: Band positions rest on a questionable onset and an assumed gap (C-04, C-05)

Eb is placed near -1.3 eV binding energy, above the Fermi level; on TiO2 powders the valence band maximum lies 2.5 to 2.9 eV below it [C-008]. The secondary cutoff is measured, the valence band top is not. A 2 to 3 eV gap is hard to reconcile with absorption of about 1.0 out to 900 nm (1.38 eV).

#### I-7: CO and CH4 are not traced to CO2 (E-01)

The only blank has light and no catalyst. There is no 13C label, dark run or inert-gas run with the catalyst, although residual organics on a catalyst can be counted as products [C-010]. Rates fall several-fold over 24 h, which a depleting carbon source would also produce (speculation). Run 13CO2 with GC-MS and an Ar control.

#### I-8: Comparisons between routes and the wider outlook are overstated (E-07, G-02, G-10)

Summed from Fig. 9 over 24 h, CO is about equal (73 and 69 µmol/g) but CH4 differs (12 and 28). Earlier high-entropy perovskites with the same A site and no Fe gave 0.9 to 1.1 mmol/g in 3 h with methanol in a somewhat different setup [C-005], above the present 0.75 to 0.82. Iron and black colour are therefore not needed to reach this rate; those samples also showed vacancy signals, so the role of vacancies stays untested (G-02). The solar-fuel outlook rests on tests with UV-containing lamps.

#### I-9: Structure statements need narrowing (A-01, A-05)

A weak reflection near 28 degrees is not indexed (Fig. 1); strain is not separated from crystallite size. A full refinement with agreement factors and a size/strain analysis would settle both.

#### I-10: The mixed-configuration mechanism is untested (G-01)

No composition removing one of the configurations was measured. In the group's earlier high-entropy perovskites, B-site choice changed methanol-assisted H2 little [C-005].

## 4. Minor and cosmetic points

- Fig. 12c is captioned as water splitting but plots the methanol runs; correct the caption (D-04).
- Table 1 is described as identical conditions, but the 0.096 value was measured with 805 mL reactor volume and 8 mL methanol (G-08) [C-006].
- The used sol-gel powder shows very weak new reflections near 24.5, 35.6 and 43 degrees (F-01).
- XPS peaks move by 0.5 to 1.6 eV after use with no charge reference stated (F-02).
- Raman: first-order modes are assigned as consistent with Pm-3m, which allows none (A-07) [C-001, C-002]; the HPT/sol-gel band-shape contrast is not quantified (A-08).
- EDS at% sum to 101 for HPT and the energy axis is mislabelled (A-09); surface areas are geometric (A-10, G-06).
- Sr 3d area ratio inverted in Fig. 4a (B-02); text says sol-gel Fe peaks are narrower and Ba peaks more symmetric, the figures show otherwise (B-07, B-06); hydroxyl does not imply activity (B-05); EPR does not isolate vacancies (B-09).
- CO2/CO and CO2/CH4 potentials are swapped in the text (C-07).
- Text swaps the HPT and sol-gel rates of Table 1 (G-07).
- Pt effect explanation untested (D-07).
- "Steady state" rates and selectivities are still drifting; H2 from the CO2 runs is not reported (E-03, E-04, E-05, E-06).
- Entropy stabilization, grain-boundary homojunctions, crystallinity and electronic-structure explanations are untested (F-04, G-03, G-04, G-05).
- The novelty statement could not be checked (G-09).
- The reference list has two entries numbered [8] and none numbered [7].
- O 1s is labelled "O2+" in Figs. 3, 4 and 11.

## 6. References

Read as preprints: [8] supports its use and reports higher rates than the present samples; [12] matches the 0.096 value but not the "identical conditions"; [14] matches 0.267; [28] supports the point that first-order modes signal distortion. Not readable: [7], [33], [47].

## 7. Methods

XRD, SAED and HRTEM agree on the cubic phase. XPS fitting, UPS onset, CO2 carbon source, oxygen detection, blanks and error bars are the main gaps (see 05_methods.md).

## 8. What would settle the open questions

Smallest set for the Critical findings (starred).

1. *Vary oxygen content at fixed composition; measure absorbance and activity.
2. *Mott-Schottky or inverse photoemission plus Fermi-referenced UPS and a measured gap.
3. 13CO2 labelling, Ar and dark runs with catalyst.
4. O2 and H2 together; catalyst-free and dark H2 blanks; temperature.
5. Raw GC data for Fig. 8; corrected Figs. 8b and 12c and Sec. 4.4.
6. Mössbauer, oxygen titration, raw XPS with fit parameters.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: Single cubic phase | established in part |
| A-02: Elemental homogeneity | established |
| A-05: HPT lattice strain | established in part |
| A-06: HPT grain boundaries | established |
| B-01: Fe oxidation state | established in part |
| B-03: Intrinsic vacancy content | established in part |
| C-01: Strong visible absorption | established |
| C-02: Vacancies cause the black colour | not established |
| C-06: Band structure and active sites | not established |
| D-01: Co-catalyst-free H2 | established |
| D-02: Overall water splitting | established in part |
| D-03: Twenty times BaTiO3 | established in part |
| E-01: CO2 reduction to CO and CH4 | established in part |
| E-07: Similar overall yields | established in part |
| G-10: Promising for solar fuels | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Single cubic phase | 2 | Partially Supported | Major | Medium |
| A-02 | Elemental homogeneity | 1 | Supported | — | Medium |
| A-03 | Lattice parameter | 1 | Supported | — | Medium |
| A-04 | Sol-gel crystallite size | 1 | Supported | — | Medium |
| A-05 | HPT lattice strain | 2 | Partially Supported | Major | Medium |
| A-06 | HPT grain boundaries | 1 | Supported | — | Medium |
| A-07 | Raman modes of Pm-3m | 1 | Contradicted | Minor | High |
| A-08 | HPT Raman distortion | 1 | Unsupported | Minor | Medium |
| A-09 | EDS composition | 1 | Partially Supported | Minor | Medium |
| A-10 | Geometric surface areas | 1 | Partially Supported | Minor | High |
| B-01 | Fe oxidation state | 2 | Partially Supported | Major | Medium |
| B-02 | Other cation states | 1 | Partially Supported | Minor | High |
| B-03 | Intrinsic vacancy content | 2 | Partially Supported | Major | High |
| B-04 | HPT has more vacancies | 2 | Unsupported | Major | High |
| B-05 | Hydroxyl-rich active surface | 1 | Partially Supported | Minor | Medium |
| B-06 | Ba environment | 1 | Contradicted | Minor | Medium |
| B-07 | Fe peak widths | 1 | Contradicted | Minor | High |
| B-08 | Sol-gel lattice oxygen | 1 | Supported | — | Medium |
| B-09 | EPR vacancy signal | 2 | Unsupported | Minor | Medium |
| C-01 | Strong visible absorption | 1 | Supported | — | High |
| C-02 | Vacancies cause the black colour | 2 | Unsupported | Critical | High |
| C-03 | No Kubelka-Munk gap | 1 | Supported | — | Medium |
| C-04 | Valence band top | 2 | Unsupported | Major | Medium |
| C-05 | Assumed gap range | 2 | Unsupported | Major | Medium |
| C-06 | Band structure and active sites | 2 | Unsupported | Critical | High |
| C-07 | Redox potentials | 1 | Contradicted | Minor | High |
| D-01 | Co-catalyst-free H2 | 2 | Supported | — | Medium |
| D-02 | Overall water splitting | 2 | Partially Supported | Major | High |
| D-03 | Twenty times BaTiO3 | 2 | Partially Supported | Major | High |
| D-04 | Fig. 12c labelling | 1 | Contradicted | Minor | High |
| D-05 | Methanol yields | 1 | Supported | — | High |
| D-06 | Pt lowers H2 | 1 | Supported | — | High |
| D-07 | Why Pt lowers H2 | 1 | Unsupported | Minor | Medium |
| D-08 | Reproducibility | 2 | Partially Supported | Major | High |
| D-09 | Short-term recycling | 1 | Supported | — | Medium |
| E-01 | CO2 reduction to CO and CH4 | 2 | Partially Supported | Major | High |
| E-02 | Initial rates | 1 | Supported | — | High |
| E-03 | Steady-state rates | 1 | Partially Supported | Minor | High |
| E-04 | Selectivity | 1 | Partially Supported | Minor | High |
| E-05 | Route and selectivity | 1 | Partially Supported | Minor | Medium |
| E-06 | HPT long-term stability | 2 | Partially Supported | Minor | Medium |
| E-07 | Similar overall yields | 2 | Partially Supported | Major | High |
| F-01 | Bulk structure after reaction | 1 | Partially Supported | Minor | Medium |
| F-02 | Surface states after reaction | 2 | Unsupported | Minor | Medium |
| F-03 | Oxygen contributions after reaction | 1 | Supported | — | High |
| F-04 | Entropy stabilization | 2 | Unsupported | Minor | Medium |
| G-01 | Mixed configuration mechanism | 2 | Unsupported | Major | Medium |
| G-02 | Vacancies essential | 2 | Unsupported | Major | High |
| G-03 | Sol-gel initial rates | 2 | Unsupported | Minor | Medium |
| G-04 | Grain-boundary homojunctions | 2 | Unsupported | Minor | Medium |
| G-05 | Electronic structure sets yield | 2 | Unsupported | Minor | Medium |
| G-06 | Area-normalized activity | 1 | Unsupported | Minor | Medium |
| G-07 | Yields quoted in text | 1 | Contradicted | Minor | High |
| G-08 | Table 1 ranking | 2 | Contradicted | Minor | High |
| G-09 | Integration unexplored | 2 | Cannot Evaluate | Minor | Low |
| G-10 | Promising for solar fuels | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | C. Toulouse et al., Lattice dynamics and Raman spectrum of BaZrO3 single crystals, Phys. Rev. B 100, 134102 (2019) | full_text | confirmed |
| C-002 | M. Deluca et al., Advantages and developments of Raman spectroscopy for electroceramics, Commun. Mater. 4, 78 (2023) | full_text | confirmed |
| C-003 | R. Saha, K.S. Samantaray, P. Maneesha, S.C. Baral, S. Sarangi, R. Urkude, B. Ghosh, A. Mekki, K. Harrabi, S. Sen, Room temperature ferromagnetism induced by high valence cation V+5/V+4 substitution in SrFeO3-delta, arXiv:2411.01152 (2024) | full_text | corrected |
| C-004 | W. Cai, S. Kucharski, C. Blackman, J.M. Kahk, J. Lischner, Predicting core-level X-ray photoemission spectra of oxide surfaces from first principles - a case study for SnO2, arXiv:2606.03853 (2026) | full_text | confirmed |
| C-005 | H.T.N. Hai, M. Arita, K. Edalati, High-entropy perovskites as new photocatalysts for cocatalyst-free water splitting, Appl. Catal. B 383, 126081 (2026) | full_text | corrected |
| C-006 | J. Hidalgo-Jiménez et al., Mixed atomic-scale electronic configuration as a strategy to avoid cocatalyst utilization in photocatalysis by high-entropy oxides, Acta Mater. 283, 120559 (2025) | full_text | corrected |
| C-007 | J. Hidalgo-Jiménez et al., Active high-entropy photocatalyst designed by incorporating alkali metals to achieve d0+d10+s0 cationic configurations and wide electronegativity mismatch, Acta Mater. 302, 121632 (2026) | full_text | confirmed |
| C-008 | C. Maheu, L. Cardenas, E. Puzenat, P. Afanasiev, C. Geantet, UPS and UV spectroscopies combined to position energy levels of TiO2 anatase and rutile nanopowders, arXiv:2201.05369 (2022) | full_text | confirmed |
| C-009 | F. Haydous, M. Döbeli, W. Si, F. Waag, F. Li, E. Pomjakushina, A. Wokaun, B. Gökce, D. Pergolesi, T. Lippert, Oxynitride thin films versus particle-based photoanodes: a comparative study for photoelectrochemical solar water splitting, arXiv:1902.07482 (2019) | full_text | confirmed |
| C-010 | T. Baran, D. Caringella, A. Dibenedetto, M. Aresta, Pitfalls in photochemical and photoelectrochemical reduction of CO2 to energy products, Molecules 29, 4758 (2024) | full_text | confirmed |
| C-011 | P. Edalati et al., Photocatalytic hydrogen evolution on a high-entropy oxide, J. Mater. Chem. A 8, 3814 (2020) | metadata | unverified |
| C-012 | J. Wang, D.N. Mueller, E.J. Crumlin, Recommended strategies for quantifying oxygen vacancies with X-ray photoelectron spectroscopy, J. Eur. Ceram. Soc. 44, 116709 (2024) | metadata | unverified |
| C-013 | K. Edalati et al., Improved photocatalytic hydrogen evolution on tantalate perovskites CsTaO3 and LiTaO3 by strain-induced vacancies, ACS Appl. Energy Mater. 3, 1710 (2020) | metadata | unverified |

## Appendix C: Limits of this review

- [7], [33] and [47] were not readable; the Table 1 values citing [7] and [47] are unchecked against their sources. No Critical or Major finding rests on them alone.
- [8], [12], [14] and [28] were read as preprints. The benchmarks [C-001], [C-002], [C-008] and [C-009] were read as arXiv versions; [C-003] and [C-004] are arXiv records with no published version checked, and [C-004] concerns SnO2.
- Values read from figures carry the stated reading uncertainties; no raw data were available.
- The publisher's version of the paper and its page were not opened.
- Sources not in the reading list were not checked, including the paper's black-oxide citations [20]-[23].
