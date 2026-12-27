# Review of "Hydrogen-induced modification of the local charge density in MnSb2Te4"

| | |
|---|---|
| Paper | arXiv:2611.04649, v1 |
| Notices on the paper | none found (arXiv page checked 2026-12-22) |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Opus 5.6 (claude-opus-5-6); effort: medium |
| Tool | Claude Code 2.1.354 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports photoemission on MnSb2Te4 crystals before and after soaking in acid to load hydrogen. It concludes that hydrogen binds near particular lattice defects, passivates them, and shifts charge locally. The measurements do show differences between treated and untreated crystals. The Mn 2p lines move to lower binding energy, the valence band changes by about 10%, and the conduction band signal halves in one composition and roughly triples in the other. What is not shown is that these differences come from hydrogen at specific defects. The most important reason is in the core levels: the untreated crystal has a second Sb species that holds about half of the Sb signal. That is too much for the antisite defect it is assigned to, and its energy matches oxidized Sb. If the untreated reference surface was oxidized, part of the before-and-after contrast is not due to hydrogen.

**In plain language.** The authors treated a magnetic crystal with acid to push hydrogen into it and compared its electrons before and after. They saw clear differences and explained them by hydrogen healing specific flaws in the crystal. The differences are real, but some may arise because the untreated crystal had a partly oxidized surface, or because the two kinds of crystal were treated and measured under different conditions. A few extra checks, such as looking for oxygen, would show which explanation is right.

## 2. What the paper establishes

- MnSb2Te4 is strongly p-type, with a polarization-dependent band structure and Mn 3d weight at -3.2 eV and near -0.5 eV (B-01, B-02, B-08).
- The separation of the two excited-state features, which the paper calls the gap, changes by no more than about 30 meV out of 0.5 eV on hydrogenation (C-06).
- In the pairs of crystals measured, the conduction band signal falls by about half in the FM crystal and rises by a factor of about 3 in the AFM crystal (C-11, C-12).
- The Mn 2p main lines move to lower binding energy in the treated FM crystal, and the second Sb 3d component almost disappears (D-01, D-08).
- The cited background on antisite levels, defect types and earlier hydrogenation work is reported correctly (A-02, A-03, A-06, E-02).
- Measuring all four crystals above their magnetic transitions removes magnetic order as a cause of the contrast. The lifetimes are given with fit uncertainties.
- No earlier photoemission band-structure study of a hydrogenated magnetic topological material was found (A-05, low confidence).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The second Sb species in the untreated crystal is too large to be an antisite and matches oxidized Sb (D-04, D-05, D-06, D-07)

In Fig. 5c the as-grown crystal shows a second Sb 3d component, assigned to Sb on Mn sites. A fit to the plotted curve gives it about 55% of the Sb 3d3/2 area; peak heights alone give about 40%. The paper cites at most 40% Sb on Mn sites, which is 0.4 of about 2.07 Sb atoms per formula unit, or 19% [C-004]. The component lies near 530.1 and 539.4 eV. Oxidized Sb2Te3 has lines at 530.31 and 539.64 eV [C-005]. In that work Sb oxidizes while the Te lines stay unchanged, so the lack of a Te oxide line here does not exclude oxide. The 5/2 line of the component is also stronger than its 3/2 partner allows, as an O 1s line underneath would cause. The paper sets oxidation aside because the crystals were cleaved in vacuum, but shows no oxygen spectrum. The Sb 4d spectrum shows almost no second species. That argues against a uniform oxide, but it argues equally against antisites, and the difference in probing depth is too small to explain it. The claim that hydrogen passivates these antisites also conflicts with the paper's own mechanism: Sb on Mn is a donor [C-003], and the paper says hydrogen bonds only at acceptors. An O 1s or survey spectrum of the same surface would resolve this.

#### I-2: The data do not locate hydrogen or show that it passivates acceptor defects (B-09, B-10, D-02, D-03, E-01, E-03, E-04, E-05, E-06)

No measurement detects hydrogen, gives its amount, or counts defects. The site assignment is inferred. The Mn 2p shift is the best evidence, but the change is a loss of intensity on the high-energy side of the line, as it would be if an oxidized Mn component were missing after treatment. The Te 3d line becomes narrower and loses intensity about 1 eV above its peak, where the work cited for hydrogen on Te reports an added component [C-002]. The valence band change is assigned to Mn 3d states by energy alone, with no resonant data after treatment. The statement that hydrogen can bond only at acceptor defects is contradicted in a related material, where it bonds to regular Te in the van der Waals gap [C-002]. Earlier work on MnSb2Te4 does support hydrogen near Mn-Te bonds at Mn-on-Sb sites [C-001], so the picture may be right. This paper is compatible with it and does not establish it. Resolving it needs hydrogen detection and carrier density on the measured crystals, and calculated spectra for candidate sites.

#### I-3: The contrast between the two compositions is not separated from dose, fluence and crystal variation (C-13, C-14)

The opposite conduction band changes are the most striking result. The two compositions were soaked for different times, 46 and 93 hours. Two pump fluences 20-fold apart are listed, and the one used for the untreated crystals is not stated. The signal is a ratio to the equilibrium spectrum I0, which should be nearly zero at the conduction band, so a small change in background could change it. One pair of crystals per composition is shown. The opposite signs do survive scaling by the E1 signal, which favours a real difference. The step from signal to number of states does not follow, because the transient signal also depends on population and matrix elements [C-007]. Stated fluences and a repeat at one fluence with a dose series would resolve it.

#### I-4: The valence band transfer rests on one pair of spectra with no stated normalization (B-03)

The differences in Fig. 1g are +12% from 0 to -3 eV and -10% from -6 to -12 eV. A change of background or normalization between two cleaves would look the same. The zero sum of the areas follows automatically if the spectra were scaled to equal area (B-04). Repeats on untreated cleaves would show whether 10% is outside the normal spread.

#### I-5: The explanation for the missing doping shift is not valid (B-06)

The paper argues that hydrogen in the bulk creates no surface field, so the chemical potential stays pinned. Donors in the bulk move the chemical potential without any surface field. Ref. [26] reports this for hydrogen in Bi2Te3 [C-002], and ref. [18] reports a lower hole density in hydrogenated MnSb2Te4 [C-001]. The expected shift may be only 0.02 to 0.10 eV (estimate with an assumed mass of 0.3 and 1e19 to 1e20 holes per cm³), and no detection limit is given (B-05). Hall data on the same crystals would resolve it.

#### I-6: The account of the carrier dynamics leaves out the largest change (C-05, C-09)

The text says that the FM dynamics are unchanged and that the AFM crystal slows by 1 ps. The printed values show the E1 lifetime in the FM crystal rising from 0.57 ± 0.02 to 0.97 ± 0.05 ps, and the AFM E2 lifetime rising by 0.70 ± 0.21 ps. The defect-healing explanation rests on elastic scattering, which does not remove energy, and it does not address the FM change. Lifetimes at matched fluence and a discussion of E1 would resolve it.

## 4. Minor and cosmetic points

- The gap difference between the compositions is 0.554 - 0.487 = 67 meV, not 100 meV (C-02), and its cause is not established by one crystal of each (C-03).
- E2 minus E1 is an upper estimate of the gap in a p-type crystal, and the values need uncertainties (C-01, C-04).
- The lifetime statements for each crystal need correcting (C-07, C-08).
- The population at the conduction band minimum peaks at about 0.5 ps, not within 150 fs (C-10).
- Electron doping moves bands to higher binding energy, not lower (B-07).
- The band-shift null result needs a limit (B-05), and the zero sum needs the normalization (B-04).
- Stoichiometry is not shown to be the only difference between the crystals (C-15).
- The first-study claim should be limited to angle-resolved photoemission (A-04), and the outlook on magnetic properties goes beyond what was measured (E-07).
- Cosmetic: the Fig. 3 legends swap E1 and E2 relative to the text and brackets; the Fig. 5 caption lists the panels in a different order from the figure; "Fig. 1c" on p. 3 should be Fig. 1g; refs. [2] and [4] have the wrong volume; energies above the Fermi level are called binding energies.

## 6. References

Refs. [18], [9] and [10] support the uses made of them. Ref. [26] supports hydrogen bonding to Te, but its Te 3d signature is not the one seen here, and it shows a bulk doping shift of the kind the paper argues away. Ref. [35] was read as an abstract only, which does not give the gap values compared with. This review brought in two further sources that bear on Major findings: oxidized Sb2Te3 reference energies [C-005] and a review of time-resolved ARPES [C-007].

## 7. Methods

Sound: band maps, resonant photoemission of the untreated crystal, use of two photon energies for core levels, measurement above the magnetic transitions, and fit uncertainties on lifetimes. Gaps: crystals not characterized after treatment, unequal doses, unstated fluence and normalization, no core-level fits, no oxygen check, and no number of crystals or cleaves. No data statement is given.

## 8. What would settle the open questions

1. O 1s or survey spectra of the as-grown and treated FM surfaces, with fits of the Mn 2p, Te 3d and Sb 3d lines (I-1, and much of I-2).
2. The pump fluence and normalization for every panel of Figs. 3 and 4, and a repeat at one fluence (I-3, I-6).
3. Hall density and hydrogen detection on the measured crystals, before and after treatment (I-2, I-5).
4. Several untreated and treated cleaves for each composition, with one dose series (I-3, I-4).
5. Calculated core-level and valence spectra with hydrogen at candidate sites (I-2).

There are no Critical findings. The first two items would settle most of the Major ones, and may need only data already taken.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-03: spectral weight moves toward the Fermi level | established in part |
| C-05: carrier dynamics change little | established in part |
| C-06: band gap changes little | established |
| C-13: conduction band response depends on stoichiometry | established in part |
| E-03: hydrogen binds near specific sites and redistributes charge | established in part |
| E-04: strong interaction with defects, selective dopant | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Immersion times | 1 | Supported | none | High |
| A-02 | Reversible, non-destructive tuning (citation) | 1 | Supported | none | High |
| A-03 | Hydrogen lowers hole density and turns FM into AFM (citation) | 1 | Supported | none | High |
| A-04 | First spectroscopic study | 2 | Partially Supported | Minor | Medium |
| A-05 | Band-structure effect not observed before | 2 | Supported | none | Low |
| A-06 | Antisite levels in MST (citation) | 1 | Supported | none | High |
| B-01 | p-type valence band | 1 | Supported | none | High |
| B-02 | Polarization dependence | 1 | Supported | none | Medium |
| B-03 | Spectral-weight transfer in the FM valence band | 2 | Partially Supported | Major | High |
| B-04 | Zero sum of the difference areas | 2 | Unsupported | Minor | Medium |
| B-05 | No band shift on hydrogenation | 2 | Partially Supported | Minor | Medium |
| B-06 | Pinned chemical potential | 2 | Unsupported | Major | High |
| B-07 | Direction of the doping shift | 1 | Contradicted | Minor | High |
| B-08 | Mn 3d partial density of states | 2 | Supported | none | Medium |
| B-09 | Affected bands are Mn 3d related | 2 | Unsupported | Major | Medium |
| B-10 | Local charge density inferred from the valence band | 2 | Unsupported | Major | Medium |
| C-01 | Gap values | 2 | Partially Supported | Minor | High |
| C-02 | Size of the FM-AFM gap difference | 1 | Contradicted | Minor | High |
| C-03 | Cause of the FM-AFM gap difference | 2 | Unsupported | Minor | Medium |
| C-04 | Gap reduction on hydrogenation | 2 | Partially Supported | Minor | Medium |
| C-05 | Carrier dynamics change little (abstract) | 2 | Partially Supported | Major | High |
| C-06 | Band gap changes little (abstract) | 2 | Supported | none | Medium |
| C-07 | Unchanged recombination in the FM crystal | 2 | Partially Supported | Minor | High |
| C-08 | AFM recombination slower by 1 ps | 2 | Partially Supported | Minor | High |
| C-09 | Defect healing explains the lifetimes | 2 | Unsupported | Major | Medium |
| C-10 | Thermalization within 150 fs | 2 | Partially Supported | Minor | Medium |
| C-11 | E2 halves in the FM crystal | 2 | Supported | none | High |
| C-12 | E2 triples in the AFM crystal | 2 | Supported | none | High |
| C-13 | Stoichiometry-dependent conduction band response (abstract) | 2 | Partially Supported | Major | High |
| C-14 | E2 intensity read as number of states | 2 | Unsupported | Major | Medium |
| C-15 | Stoichiometry is the only difference | 2 | Unsupported | Minor | Medium |
| D-01 | Mn 2p main lines shift | 2 | Supported | none | High |
| D-02 | Mn shift means more electron density | 2 | Partially Supported | Major | Medium |
| D-03 | Site-dependent change at the two Te sites | 2 | Unsupported | Major | Medium |
| D-04 | Second Sb component assigned to antisites | 2 | Contradicted | Major | High |
| D-05 | Oxidation excluded | 2 | Unsupported | Major | High |
| D-06 | Hydrogen passivates these antisites | 2 | Unsupported | Major | High |
| D-07 | 4d spectra confirm bulk origin | 2 | Unsupported | Major | Medium |
| D-08 | Second Sb component decreases | 2 | Supported | none | High |
| E-01 | Bonds only at acceptor-like defects | 2 | Unsupported | Major | High |
| E-02 | Acceptor defects in MST (citation) | 1 | Supported | none | High |
| E-03 | Hydrogen binds near specific sites (abstract) | 2 | Partially Supported | Major | Medium |
| E-04 | Selective dopant (abstract) | 2 | Partially Supported | Major | Medium |
| E-05 | Compensation of acceptor-like defects (conclusion) | 2 | Unsupported | Major | High |
| E-06 | Preferred binding at Mn- and Te-related defects (conclusion) | 2 | Unsupported | Major | Medium |
| E-07 | Basis for control of electronic and magnetic properties | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Tamanna et al., Nature Communications 15, 9830 (2024), ref. [18] | full_text | confirmed |
| C-002 | Deng et al., Nature Communications 13 (2022), ref. [26], arXiv version | full_text | confirmed |
| C-003 | Xiong et al., Materials 16, 5496 (2023), ref. [9] | full_text | confirmed |
| C-004 | Liu et al., Physical Review X 11, 021033 (2021), ref. [10], arXiv version | full_text | confirmed |
| C-005 | Ghosh et al., arXiv:2308.07906 (2023) | full_text | confirmed |
| C-006 | Xi et al., J. Phys. Chem. Lett. 13, 10897 (2022), ref. [35] | abstract | confirmed |
| C-007 | Boschini et al., Reviews of Modern Physics 96, 015003 (2024), arXiv version | full_text | confirmed |
| C-008 | Damascelli et al., Reviews of Modern Physics 75, 473 (2003), arXiv version | full_text | confirmed |

## Appendix C: Limits of this review

- Curves were read from the vector graphics of the PDF, not from raw data. The Sb 3d shares come from a two-doublet fit made for this review with one line shape and a linear background. The 3d3/2 share is 55% with free widths, and about 40% with equal widths or from peak heights alone.
- The escape depths used in D-07 and the band mass used in B-05 are general estimates that were not checked against a source.
- The supplementary information of ref. [18], which holds its XPS and carrier-density data, was not opened. The gap values of ref. [35] could not be read.
- Refs. [8], [11], [13], [19] to [21], [30] to [34] and [36] were checked as records only. Ref. [25] was not matched to a record.
- The novelty claims were tested with one web search.
- The benchmark sources listed on the method's own checklist cards were not reopened.
