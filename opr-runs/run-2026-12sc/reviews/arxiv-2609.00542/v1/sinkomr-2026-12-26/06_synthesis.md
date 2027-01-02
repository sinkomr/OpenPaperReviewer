# Review of "Heavily Sr-Doped La2SrNi2O7−δ as a Tetragonal Ruddlesden-Popper Phase at Ambient Pressure"

| | |
|---|---|
| Paper | arXiv:2609.00542v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports a heavily Sr-substituted bilayer nickelate, nominally La2SrNi2O7−δ, grown at 3 GPa, with a tetragonal I4/mmm structure, and finds no superconductivity under pressure up to 51.9 GPa or after oxygen treatments. The synthesis, the average tetragonal structure and the null result, for the samples and ranges measured, stand. The explanation, that heavy hole doping empties the Ni dz2 band too far from half filling, is a reasonable candidate but is not established. The main reason is that the oxygen content is never measured: with δ unknown, the Ni valence, which is +3 − δ, and hence the hole count used in the calculations are unknown. No finding is Critical.

**In plain language.** The authors made a new form of a nickel oxide that resembles known superconductors in its crystal shape, and it did not superconduct in their tests. They propose that it has too few electrons of one particular kind. That idea fits their computer calculations, but they did not measure how much oxygen the material contains, which changes the electron count.

## 2. What the paper establishes

- A Sr-rich n = 2 Ruddlesden-Popper phase made by HPHT flux growth (A-01); no earlier report was found by a limited search (A-02).
- An average I4/mmm structure with straight c-axis Ni–O–Ni links, supported by single-crystal and powder diffraction and SAED (B-01), with the orthorhombic peak doublets gone and c shortened to 19.99 Å (B-05). Sr sits mainly on the rock-salt site (B-06).
- Metallic resistance with a low-temperature upturn (C-01), much weaker in the pressurised crystal (C-03), and no density-wave anomaly in R(T) or χ(T) (C-05), with a Curie-Weiss fit giving 1.05 μB per formula (C-06).
- No superconductivity detected by resistance in the oxygen-treated pellets or in as-grown material up to 51.9 GPa (D-01, D-05).
- DFT for the stoichiometric compound places most of the added hole in dz2, roughly halving its occupation, with a large γ sheet at ambient pressure (E-01, E-02, E-03, E-08).
- The statement that superconducting states commonly show a tetragonal, straight-bond structure holds as background (F-04), with the caveat in Section 4; the statement on earlier tetragonal non-superconductors matches the sources read (F-06); the informative value of the null result is fair as a general statement (F-07).

The nine-pressure series and the side-by-side powder patterns against La2PrNi2O7 are clear, direct presentations of the data.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Oxygen content is unmeasured (A-06)

The paper states that vacancies are substantially reduced, citing Extended Data Fig. 4, which is not supplied; the text there names La3Ni2O7−δ as the imaged crystals (p.6). Table 1 sets all oxygen sites to full occupancy without reporting a refinement of them. Adding SrO2 as an oxygen source (p.9), the full occupancies of Table 1 and the insulating state of the reduced sample S3 suggest the as-grown material is not strongly reduced, but none bounds δ quantitatively. Charge balance gives Ni = +3 − δ. At δ = 0.5 the nominal valence would be 2.5+, that of La3Ni2O7, and the over-doping picture would not apply. This is not a claim that δ is large, only that nothing supplied bounds it. A titration, thermogravimetric or neutron measurement on the measured batch would settle it.

#### I-2: The explanation of the missing superconductivity is not tested (F-01, F-02, F-03)

The attribution to the departure from half filling rests on DFT for an assumed composition plus a null result at one Sr content. Other causes are not examined: finite δ, La/Sr disorder (41% Sr on the rock-salt site), oxygen vacancies on particular sites, or limits of a resistance-only search in a solid pressure medium. No exchange coupling, susceptibility or pairing strength is computed, so "suppresses the interlayer superexchange coupling and strongly quenches superconductivity" is an expectation from a theoretical picture, not a result (F-02). The conclusion that the position of the γ pocket, not its presence, is crucial cannot follow from one composition with a calculated pocket (F-03). What stands: the calculated compound is far from the filling associated with superconductivity, and in strained films Sr doping removes superconductivity by x ≈ 0.38 [C-002], which makes over-doping a plausible candidate.

## 4. Minor and cosmetic points

- A-03: the x = 0.2 "limit" for bulk Sr doping is not stated by the cited study's preprint [C-003], and the paper's own crystals have x near 1.
- A-04: normalising Ni to 2 cannot give Ni = 2.02; La + Sr = 3 was evidently fixed; La:Sr = 1.63.
- A-05: no Rietveld agreement factors.
- B-02: "undistorted" octahedra: Table 1 gives Ni–O of 1.915, 1.953 and 1.99 Å and an in-plane Ni–O–Ni angle of about 175.8°. The octahedra are untilted, not undistorted.
- B-03: HAADF cannot show oxygen, so Fig. 2a cannot show unbuckled octahedra.
- B-04: fourfold spot positions alone cannot exclude a 1% orthorhombicity.
- B-07: refined occupancies add to exactly La2Sr; restraints and constraints should be stated.
- C-02, C-04: causes of the upturn are not separated.
- C-07: the orange curve named in the Fig. 3b caption is not in the figure.
- D-02, E-09: the supporting Extended Data and Supplementary Materials are missing.
- D-03, D-04: apical-oxygen assignments are not measured.
- E-04 (cosmetic): by Fig. 4a the β sheet is hole-like.
- E-05, E-06, E-07: α and β "intact", the crystal-field origin and the nesting statement lack a reference or decoupled calculation.
- F-04 (supported, with a caveat): for bulk La3Ni2O7 the symmetry of the superconducting phase is disputed. Ref. 26 reports I4/mmm [C-010]; Refs. 2 and 27, both cited by the paper, report orthorhombic Fmmm [C-006, C-011].
- F-05 (cosmetic): Ref. 36 concerns isovalent substitution [C-008].
- Also: the diffractometer detector is PHOTON-II in Methods and PHOTON-III in Table 1; Ref. 38 has a garbled author name; the pressure and normalisation of the 0.92/1.08 occupations are not stated.

## 6. References

Refs. 61, 31, 32 and 21 support the uses checked [C-004, C-001, C-007, C-002]. Ref. 2 supports a straight c-axis bond under pressure but reports an orthorhombic, not tetragonal, phase [C-006]; Ref. 27 likewise [C-011]; Ref. 26 reports the tetragonal phase [C-010]. Ref. 49 supports x = 0.2 as a synthesised content but not as a limit [C-003]. Ref. 36 does not illustrate aliovalent doping [C-008]. Ref. 50 (x < 0.1 under oxygen annealing) could not be read [C-009, unverified]; no finding rests on it. Other references were background and were not checked. The paper's in-plane and interlayer hoppings compare well with Luo et al. [C-005], which it does not cite.

## 7. Methods

- Oxygen content: not determined; the central gap.
- Diffraction and composition: space group well supported; composition constraints and Rietveld statistics not reported.
- Microscopy: cation order and Sr site preference shown; oxygen not imaged for this compound in what was supplied.
- Transport: broad pressure series; runs, hydrostaticity and magnetic checks not given.
- Magnetisation: good fit; parameters incomplete.
- DFT: filling results follow charge counting and agree with literature numbers; no same-setup reference or pairing calculation.
- Availability: CSD number given; Extended Data and Supplementary Materials missing.

## 8. What would settle the open questions

1. Measure δ on the as-grown batch and on S1–S5 (smallest set for the Major findings, together with 2).
2. A Sr (or Sr/Ce) series at controlled δ, showing where superconductivity is lost or recovered.
3. A pairing or susceptibility calculation against filling, with a same-setup La3Ni2O7 and a finite-δ case.
4. A second crystal in a gas pressure medium with magnetisation and XRD under pressure.
5. Supply Extended Data Figs. 3 and 4, the Supplementary Materials, the CIF restraints and fit parameters.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: synthesis of the Sr-rich bilayer phase | established |
| B-01: tetragonal I4/mmm with 180° c-axis bond | established |
| C-01: metallic with low-temperature upturn | established |
| C-05: no density-wave features | established |
| D-01: no superconductivity | established |
| E-01: holes mainly in dz2 | established |
| E-03: very large γ pocket | established |
| F-01: absence attributed to departure from half filling | established in part |

For E-01 and E-03, "established" means as results of the stated DFT model at δ = 0.

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Sr-rich bilayer phase synthesised | 2 | Supported | none | High |
| A-02 | First synthesis | 2 | Supported | none | Low |
| A-03 | Sr limit x = 0.2 | 1 | Contradicted | Minor | Medium |
| A-04 | EDS ratio near nominal | 1 | Partially Supported | Minor | High |
| A-05 | Phase purity from PXRD | 1 | Partially Supported | Minor | Medium |
| A-06 | Oxygen vacancies reduced | 2 | Cannot Evaluate | Major | High |
| B-01 | I4/mmm, 180° c-axis bond | 2 | Supported | none | Medium |
| B-02 | Undistorted octahedra | 1 | Contradicted | Minor | High |
| B-03 | Unbuckled bilayers (HAADF) | 2 | Partially Supported | Minor | High |
| B-04 | SAED excludes orthorhombic | 1 | Partially Supported | Minor | Medium |
| B-05 | Peak merging, shorter c | 1 | Supported | none | High |
| B-06 | Sr prefers rock-salt site | 1 | Supported | none | Medium |
| B-07 | XRD La:Sr ratio | 1 | Partially Supported | Minor | Medium |
| C-01 | Metallic with upturn | 1 | Supported | none | Medium |
| C-02 | Grain-boundary origin | 1 | Unsupported | Minor | Medium |
| C-03 | Weaker upturn in crystals | 1 | Supported | none | High |
| C-04 | Vacancies cause upturn | 1 | Cannot Evaluate | Minor | High |
| C-05 | No density-wave features | 2 | Supported | none | Medium |
| C-06 | Curie-Weiss fit | 1 | Supported | none | Medium |
| C-07 | 1/(χ−χ0) curve | 1 | Unsupported | Minor | High |
| D-01 | No superconductivity | 2 | Supported | none | Medium |
| D-02 | Treated samples stay tetragonal | 1 | Cannot Evaluate | Minor | High |
| D-03 | S3 lacks apical O | 1 | Unsupported | Minor | Medium |
| D-04 | Apical loss hinders pairing | 2 | Unsupported | Minor | Medium |
| D-05 | Upturn persists to 51.9 GPa | 1 | Supported | none | High |
| E-01 | Holes mainly in dz2 | 2 | Supported | none | Medium |
| E-02 | dz2 filling halved | 2 | Supported | none | Medium |
| E-03 | Very large γ pocket | 2 | Supported | none | Medium |
| E-04 | α, β electron pockets | 1 | Contradicted | Cosmetic | Medium |
| E-05 | α, β nearly intact | 2 | Unsupported | Minor | Medium |
| E-06 | Crystal-field origin of γ | 2 | Partially Supported | Minor | Medium |
| E-07 | Nesting worse | 2 | Unsupported | Minor | Medium |
| E-08 | Hoppings under pressure | 1 | Supported | none | Medium |
| E-09 | Doping-site test | 1 | Cannot Evaluate | Minor | High |
| F-01 | Null attributed to filling | 2 | Partially Supported | Major | Medium |
| F-02 | Excess holes quench pairing | 2 | Unsupported | Major | Medium |
| F-03 | γ position is crucial | 2 | Unsupported | Major | Medium |
| F-04 | Superconducting-state structures | 1 | Supported | none | Medium |
| F-05 | Aliovalent doping citations | 1 | Partially Supported | Cosmetic | High |
| F-06 | Earlier tetragonal nulls | 1 | Supported | none | High |
| F-07 | Significance | 1 | Supported | none | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | M. Shi et al. (arXiv:2501.14202) | full_text | confirmed |
| C-002 | B. Hao et al. (doi:10.1038/s41563-025-02327-2) | full_text | confirmed |
| C-003 | M. Xu et al. (doi:10.1002/aelm.202400078) | full_text | confirmed |
| C-004 | Y. Zhang et al. (doi:10.1038/s41467-024-46622-z) | full_text | confirmed |
| C-005 | Z. Luo et al. (doi:10.1103/PhysRevLett.131.126001) | full_text | confirmed |
| C-006 | H. Sun et al. (doi:10.1038/s41586-023-06408-7) | full_text | corrected |
| C-007 | M. Shi et al. (arXiv:2501.12647) | full_text | confirmed |
| C-008 | S. Kasahara et al. (doi:10.1038/nature11178) | full_text | corrected |
| C-009 | K. Jiao et al. (doi:10.1016/j.physc.2024.1354504) | metadata | unverified |
| C-010 | L. Wang et al. (doi:10.1021/jacs.3c13094) | abstract | confirmed |
| C-011 | H. Zhang et al. (arXiv:2511.15265) | abstract | confirmed |

## Appendix C: Limits of this review

- Extended Data Figs. 3 and 4 and the Supplementary Materials were not available (not in the PDF, no arXiv ancillary files, no published version found).
- The CSD entry 2574391 was not opened.
- All outside sources that were opened were read as arXiv preprints; published versions were not opened. For C-010 and C-011 the abstract and searched passages were read.
- Ref. 50 was not reached. Most background references were not checked.
- The novelty search did not cover crystallographic databases.
- No raw data were available; values read from plots carry the reading uncertainty stated.
