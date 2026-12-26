# Review of "Crystal Growth, Defect Structures and Properties of Thorium-Doped BaF2 Single Crystal for Solid-State Nuclear Optical Clocks"

| | |
|---|---|
| Paper | arXiv:2611.35482, v1 |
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

The paper reports Bridgman growth of pure and 232Th-doped BaF2, structural and optical characterization, and DFT of Th defects. Crystal growth, the fluorite powder pattern, local single-crystallinity and the pure-crystal transmittance are shown. The points that matter most for a clock host are weaker: the doped crystal's transmission is a single number with no spectrum, the Th concentration has an unstated conversion and no uncertainty, and the ratio quoted as a segregation coefficient is taken from the end of the boule that would normally freeze last. The most important single gap is the missing Th:BaF2 spectrum.

**In plain language.** The authors grew barium fluoride crystals containing thorium, a candidate material for a nuclear clock. The crystals exist and contain thorium. The clock needs them to pass ultraviolet light at 148.4 nm, and the paper does not show how well the thorium-doped one does. Calculations of an ideal crystal cannot replace that measurement.

## 2. What the paper establishes

- Crystals of both compositions were grown (B-01); Laue patterns at two positions are single-crystal like (B-03) and powder XRD shows the fluorite pattern (B-04).
- The pure crystal's Raman-active line is at 241.7 cm-1, with a stated silicon calibration (C-01).
- A 1 mm pure plate transmits about 64% at 148.4 nm (F-01), without a quoted uncertainty.
- The PBE0 gaps of the stated ideal cells are 9.38 and 9.07 eV, and the wavelength conversions are correct (D-03).
- These gaps support further evaluation of BaF2 as a host (D-04). They do not predict the transmission of grown Th:BaF2; no gap was computed for any dimer.
- A broad set of 31 dimer starting structures was relaxed, and six reach a common lowest energy near a Th–Th distance of 4.28 Å (E-02).
- Supported literature statements: Th clustering in CaF2 (A-03), F loss in vacuum-grown CaF2 (F-07) and the concentration trend in Th:CaF2 (G-03). No earlier Th:BaF2 study turned up in searches (A-04).

## 3. Main problems

### 3.1 Critical

None. Each affected headline claim survives in a narrower form.

### 3.2 Major

#### I-1: The doped crystal's transmission is not shown (F-03, F-04)

The abstract calls VUV attenuation the main limitation of Th:BaF2. The evidence is one sentence giving "~14.44%" at 150 nm. No spectrum, plate identity, repeat or 148.4 nm value is given; Fig. 6 shows only pure BaF2 among the BaF2 samples. Calculation: relative to the pure plate's 67.15%, the extra attenuation would be 15.4 cm^-1. Whether it is Th-related absorption, oxygen, F deficiency, scattering or a surface fault is unknown. A large loss in this sample is credible as a report; a material limitation and its cause are not established. Resolve with both doped spectra over 120–200 nm and two thicknesses.

#### I-2: Th content and segregation coefficient (B-06, B-08)

Table 1 does not say what its weight percentage counts. With the measured density (4.910 g/cm3), 2.482 wt% of elemental Th is 3.16×10^20 cm^-3, and of ThF4 is 2.38×10^20. The printed 2.29×10^20 needs ThF4 and about 4.72 g/cm3. Separately, the quoted k_eff = 1.38 is top content over charge content. In a lowered-crucible Bridgman boule the top normally freezes last, where a dopant with k > 1 is depleted: the Scheil relation C_s = kC0(1−g)^(k−1) gives 0.58 C0 at 90% solidified for k = 1.38. An enriched top points to k < 1, evaporation of the other components, or a problem in the two numbers. The authors' Th:SrF2 work used the same ratio for a Czochralski boule, where the top freezes first [C-001]. Resolve with ICP at several positions, stated conversion and a Scheil fit.

#### I-3: The kinetic preference for the 90° monomer is not shown (D-02)

The 90° cell is 0.79 eV lower than the 180° cell, which is a sound energetic result. The kinetic argument rests on smaller lattice distortion; no barrier is computed, and Table 2's two interstitial rows are not labelled 90° or 180°. The authors' SrF2 study prefers the 180° configuration by a distortion argument although 90° is lower in energy [C-001]. Resolve with migration barriers.

## 4. Minor and cosmetic points

- E-01: Eq. (9) references isolated defects, while the text says two neutral Th monomers. The text's version is probably what was computed (judgement); confirm it and correct the equation. The dimer ranking is unaffected.
- C-03: "Maximum phonon energy 241.71 cm-1" is the Raman-active zone-centre mode. BaF2 has a transverse optical mode at 184 cm-1 and higher longitudinal optical phonons; 319 cm-1 is quoted as its maximum [C-013, C-014].
- C-04: no linewidth advantage follows from the Raman frequency; neighbouring nuclear moments are expected to dominate the broadening [C-004].
- D-01: Fig. 3b plots two different chemical potentials on one axis, leaves μTh unstated, and its interstitial slopes (about −0.94) differ from Eq. (1) (−2). With μTh fixed by ThF4 both formation energies are independent of μF, and F-interstitial compensation is still preferred. Eqs. (4) and (6) are also misprinted or wrong.
- B-09: a = 6.119 Å contradicts the 238.26 Å3 volume in the same row (6.119^3 = 229.1).
- G-02: the factors over LiF and BaLiF3 are 28 and 70, not about 100.
- B-02: the seed procedure named in the abstract is not described in the body.
- B-05, B-07: XRD does not set a second-phase limit or show the lattice site.
- F-02: BaF2 is about 10 points below pure SrF2 at 150 nm. F-08: processing advice is untested. G-01: a lower melting point alone does not show easier growth.
- A-02, C-02, G-04: citations [45], [46], [48] do not report aggregation; [65] is a lattice-constant study; the preprint of [12] gives shifts up to about 100 MHz, not GHz.
- A-01, F-05, F-06: not checkable with what could be opened.
- Cosmetic, outside the claim list: the XRD stick near 51° is (222), not (422). Methods say vacuum while results add an inert backfill.
- Fig. 1b: the drawn 1 cm bar gives a boule about 3.5 mm across, while the polished plates read about 5 mm on their own grid; check the scale bar.

## 6. References

Of 75 references with DOIs, 73 matched their records; [75] differs in first-author form and the thesis DOI of [21] was not found in the registry. Among those read: [28], [22], [51] and [71] support their use; [65] does not support the Raman value; [45], [46], [48] do not report the aggregation they are cited for; [12] supports it in part; [69] (preprint lacks the statement) and [70] (abstract only) could not be assessed.

## 7. Methods

Sound: calibrated Raman, standard XRD and Laue phase checks, listed DFT settings and a wide dimer search. Gaps: incomplete growth record; one ICP value with unstated conversion; no uncertainties on composition, lattice constants or transmittance; missing doped spectra; unstated chemical potentials and reference states; data only on request.

## 8. What would settle the open questions

The first two settle the two most consequential issues.

1. Transmission spectra of both Th:BaF2 plates, 120–200 nm, with repeats and a second thickness.
2. ICP or EPMA at seed, middle and top, with stated species and density, and a Scheil fit.
3. Migration barriers between monomer configurations; the dimer reference energies on one stated definition.
4. Optical calculations for the preferred dimer.
5. Rietveld refinement and elemental mapping.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: crystals grown | established |
| B-04: fluorite structure retained | established |
| B-06: Th concentration 2.29×10^20 cm^-3 | established in part |
| B-08: k_eff 1.38 | established in part |
| D-02: 90° monomer favoured | established in part |
| D-03: PBE0 gaps | established |
| D-04: edges support BaF2 as host | established |
| E-02: six preferred dimers | established |
| F-01: pure BaF2 transmittance | established |
| F-04: VUV loss is the main limitation | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Thermal properties of fluorite hosts | 1 | Cannot Evaluate | Minor | Low |
| A-02 | Th aggregation and multiple EFG centres | 1 | Partially Supported | Minor | High |
| A-03 | Mössbauer and STEM aggregation | 1 | Supported | none | High |
| A-04 | First systematic study | 2 | Supported | none | Medium |
| B-01 | Crystals grown | 2 | Supported | none | High |
| B-02 | Seed preservation and slow cooling | 1 | Unsupported | Minor | High |
| B-03 | Laue single-crystal quality | 1 | Supported | none | High |
| B-04 | Fluorite structure retained | 1 | Supported | none | High |
| B-05 | No secondary phase | 1 | Partially Supported | Minor | High |
| B-06 | Th concentration | 2 | Partially Supported | Major | Medium |
| B-07 | Incorporation into the lattice | 2 | Partially Supported | Minor | High |
| B-08 | Segregation coefficient | 2 | Partially Supported | Major | High |
| B-09 | Grown pure BaF2 lattice constant | 1 | Contradicted | Minor | High |
| C-01 | T2g Raman mode | 1 | Supported | none | High |
| C-02 | Raman values of CaF2 and SrF2 | 1 | Partially Supported | Minor | Medium |
| C-03 | Maximum phonon energy | 1 | Contradicted | Minor | High |
| C-04 | Phonons and nuclear broadening | 2 | Unsupported | Minor | Medium |
| D-01 | F interstitials preferred over Ba vacancy | 1 | Partially Supported | Minor | High |
| D-02 | 90° monomer favoured | 1 | Partially Supported | Major | High |
| D-03 | PBE0 band gaps | 1 | Supported | none | Medium |
| D-04 | Edges below 148.4 nm support BaF2 | 2 | Supported | none | Medium |
| E-01 | All dimers bound | 2 | Partially Supported | Minor | Medium |
| E-02 | Six preferred dimers | 2 | Supported | none | Medium |
| F-01 | Pure BaF2 transmittance | 1 | Supported | none | Medium |
| F-02 | Slightly lower than CaF2 and SrF2 | 1 | Partially Supported | Minor | High |
| F-03 | Th:BaF2 transmittance | 2 | Cannot Evaluate | Major | High |
| F-04 | VUV attenuation is the main limitation | 2 | Partially Supported | Major | Medium |
| F-05 | Oxygen band near 8.4 eV | 1 | Cannot Evaluate | Minor | Low |
| F-06 | F defect migration barriers | 1 | Cannot Evaluate | Minor | Low |
| F-07 | F depletion in vacuum-grown CaF2 | 1 | Supported | none | High |
| F-08 | Processing recommendations | 1 | Partially Supported | Minor | Medium |
| G-01 | Lower melting point, easier growth | 1 | Unsupported | Minor | High |
| G-02 | Two orders more Th than LiF, BaLiF3 | 1 | Contradicted | Minor | High |
| G-03 | Transmittance falls with Th in CaF2 | 1 | Supported | none | Medium |
| G-04 | Broadening and shift scales | 1 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Gong, Q. et al., Opt. Lett. (2025) | full_text | confirmed |
| C-002 | Gong, Q. et al., Inorg. Chem. (2024) | abstract | confirmed |
| C-003 | Batchelder, D. N. et al., J. Chem. Phys. (1964) | abstract | confirmed |
| C-004 | Rellergert, W. G. et al., Phys. Rev. Lett. (2010) | full_text | confirmed |
| C-005 | Kazakov, G. A. et al., New J. Phys. (2012) | full_text | confirmed |
| C-006 | Beeks, K. et al., Nat. Commun. (2025) | full_text | confirmed |
| C-007 | Zhang, C. et al., Nature (2024) | full_text | confirmed |
| C-008 | Shvyd’ko, Y. et al., Nature (2023) | metadata | unverified |
| C-009 | Hiraki, T. et al., Science (2026) | full_text | confirmed |
| C-010 | Shendrik, R. et al., Sci. Rep. (2025) | full_text | confirmed |
| C-011 | Ogawa, T. et al., J. Mater. Chem. A (2024) | abstract | confirmed |
| C-012 | Beeks, K. et al., Phys. Rev. B (2024) | full_text | confirmed |
| C-013 | Balabhadra, S. et al., arXiv:1909.02645 (2019) | full_text | confirmed |
| C-014 | Kaiser, W. et al., Phys. Rev. (1962) | abstract | confirmed |
| C-015 | Freysoldt, C. et al., Rev. Mod. Phys. (2014) | abstract | confirmed |
| C-018 | Warrier, A. V. R. et al., Naturwissenschaften (1964) | metadata | unverified |
| C-019 | Gong, Q. et al., Adv. Opt. Mater. (2023) | abstract | confirmed |

## Appendix C: Limits of this review

- Published versions of [12], [28], [45], [46], [48], [51], [69], [71] were not opened; preprints were read.
- [22], [65], [70] and the Kaiser infrared paper were read as abstracts only; [47] and [66] as records only.
- nature.com (503), PubMed Central (browser check), Research Square, RSC, NIST, NEA, refractiveindex.info and two repositories could not be reached.
- The refractive index, the BaF2 formation enthalpy and the Scheil assumptions are recalled, not verified; conclusions were written so as not to hinge on them.
- No raw data, coordinates or supplementary material exist for this paper. DFT results were not recomputed.
