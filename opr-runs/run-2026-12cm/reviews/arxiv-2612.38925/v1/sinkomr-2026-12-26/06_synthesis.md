# Review of "Anionic Au 6p honeycomb hosting nodal-line-derived electrons"

| | |
|---|---|
| Paper | arXiv:2612.38925v1 |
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

The paper reports XPS, magnetotransport and DFT for BaAu2, an AlB2-type compound with Au honeycomb layers. The calculated results (Au p states near the Fermi level, a Dirac crossing, a mirror-protected nodal loop, a 15-75 meV spin-orbit gap and a ring-shaped Fermi sheet) are shown by the figures. The measured Au 4f shift, the large magnetoresistance and the nonlinear Hall effect are also shown. The weaker link is between them. The statement that transport is consistent with the calculated Fermi surface holds only qualitatively: the fitted electron and hole densities differ by 1.3×10^21 cm^-3, while stoichiometric BaAu2, with an even electron count, must have equal electron and hole pocket volumes.

**In plain language.** The authors made a barium-gold compound in which gold atoms form honeycomb sheets. Computer calculations predict unusual electronic states in it, and electrical measurements show it conducts with both negative and positive charge carriers. The measurements do not by themselves test the predicted unusual states.

## 2. What the paper establishes

- Samples: phase, composition and air sensitivity are documented (A-01, A-02, A-03, A-05).
- A 0.21 eV Au 4f shift on the measured surface, with a sound charging check (B-01, B-02); two population analyses giving Ba to Au transfer (B-05).
- Calculated structure: Au 6p dominance (C-01), contrast with elemental gold (C-03), orbital occupation (C-04), Dirac crossing and its SOC gap (C-05, C-06), mirror-protected loop from interlayer dispersion (C-08, C-09), Zak phase (C-10), gap of 15-75 meV (C-11), torus-like sheet (C-12).
- Transport: metallic with resistivity ratio 22 (D-01), about 190% magnetoresistance at 14 T (D-02), Hall curvature that requires both carrier signs (D-03, D-05), angle dependence (D-07, D-08).
- BaAu2 as an Au honeycomb compound with Au p states (E-02).
- Methods done well: the surface carbonate is reported openly, the Z+1 calculation is benchmarked on two compounds, the two-carrier search uses many starting points and the text calls the model minimal.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Transport is not quantitatively tied to the calculated Fermi surface (E-01)

No calculated density, frequency or transport coefficient is compared with the data. Ba has two valence electrons and each Au eleven, 24 per cell, so electron and hole pocket volumes must be equal, with or without spin-orbit coupling. The fit gives ne = 3.0 and nh = 1.7×10^21 cm^-3 (p. 7), a difference of 0.11 electrons per formula unit (cell volume 82.3 Å^3). A two-carrier model with ne = nh gives a Hall resistivity strictly linear in field, unlike Fig. 4b. So either the model is too simple (more carrier types or anisotropic scattering), in which case the fitted densities are not pocket densities (D-04), or the sample is off stoichiometry, which the EDX value 1.91 ± 0.14 cannot test. The paper does call the model a phenomenological description (pp. 7-8), but that leaves the agreement with the calculation untested. What the data support is a multiband metal with both carrier signs, qualitatively compatible with the calculation. A calculated Boltzmann magnetotransport curve, a constrained multi-carrier fit or quantum oscillations would resolve it.

#### I-2: Charge transfer rests on calculation; XPS is a consistency check (B-06)

The abstract says XPS and calculations support the transfer. The population analyses do, and the body of the paper calls the XPS shift only "compatible" with anionic Au (p. 5). The shift is positive, opposite to the simple electrostatic expectation, and is reconciled by a Z+1 calculation giving 0.13 eV against 0.21 eV (B-04). Single-atom-layer gold (goldene), with no electropositive partner, is also reported with a higher Au 4f binding energy (0.88 eV; Kashiwaya et al., C-009, abstract only, cause not checked), so the sign alone does not identify an anion. The surface measured was Ba-rich with carbonate (SI p. 10), which also compromises the Ba Auger parameter the SI offers for cationic Ba. A probe of Au valence occupation on a clean or bulk-sensitive sample would settle it.

#### I-3: "Charge transfer as a route to nodal-line-derived electrons" is not demonstrated (E-03)

The loop comes from interlayer pz dispersion in one compound's calculation (C-09). No calculation or experiment varies the charge transfer and none probes the loop, which lies about 0.3-0.4 eV below E_F (read from Fig. 3b). The supported statement is that DFT predicts nodal-loop-derived states at the Fermi surface of BaAu2. Band-filling or cation-substitution calculations and photoemission would address it.

## 4. Minor and cosmetic points

- D-04: fit parameters lack uncertainties, combine two current paths and miss the zero-field resistivity (model 1.19, data about 1.08 µΩ cm).
- D-06: the supplement calls n/p = 1.74 "nearly compensated"; convergence from many starting points is not an uncertainty.
- B-04: "quantitative agreement" overstates 0.13 against 0.21 eV with benchmark errors to 0.2 eV.
- B-03: the cited support for earlier positive shifts could not be checked beyond abstracts (Cannot Evaluate).
- A-04: failed delamination does not show how Ba stabilizes the network.
- A-06: the carrier-density argument does not exclude a parallel gold film; the short exposure and size argument is better.
- C-07: the "heavy-graphene" Dirac bands are calculated, about 3.5 eV above E_F.
- D-09: Kohler violation has other ordinary causes; temperatures are not stated.
- E-04: one compound does not establish a class platform.
- C-02 (cosmetic): Figs. S9 and S10 are band structures, not a density of states.
- The SI methods cite references [4,5] and [7,8] for Z+1 and charge analysis; these are software, functional and pseudopotential papers. Two SI references are garbled.
- Ref. [24] as listed matches a study of O2 and CO on CsAu surfaces.

## 6. References

Rangel (C-001), Chan (C-005; it includes a reflection-operator phase term that bears on which side of the loop carries π), Kim (C-006, inversion rather than mirror case), Johansson (C-004), Jansen (C-007), Liu (C-008) and Kashiwaya (C-009) support their use as far as read. Wertheim (C-002) and Carley (C-003) could not be judged from abstracts. Wertheim's abstract describes charge leaving Au 6p-character states on alloying, which the authors may wish to discuss against their 6p occupation. The Harms thesis (C-010), source of the lattice constants and earlier electronic structure, was not reached.

## 7. Methods

Sample characterization and air handling are well documented. The DFT settings are stated but lack shift or functional tests and pocket volumes. The XPS analysis has a good charging check but no uncertainty. The transport analysis needs a neutrality-consistent model and a statement of symmetrization, device dimensions and number of devices. No data or code statement is given.

## 8. What would settle the open questions

1. Report calculated electron and hole pocket volumes and compare Boltzmann ρxx(B), ρyx(B) with the data.
2. Refit with an ne = nh constraint and more carrier types, using tensor components from one current path, with uncertainties.
3. Quantum oscillations or photoemission to test the pockets and the loop.
4. A clean-surface or bulk-sensitive spectroscopy of Au valence.
5. Band-filling calculations for the "route" claim.

No Critical finding was made.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-06: charge transfer from XPS and DFT | established in part |
| C-01: Au 6p states near E_F | established |
| C-05: Dirac crossing from honeycomb symmetry | established |
| C-08: mirror-protected nodal loop | established |
| C-10: Zak phase π inside the loop | established |
| C-11: SOC gap 15-75 meV | established |
| C-12: torus-like Fermi surface | established |
| D-02: large nonsaturating magnetoresistance | established |
| E-01: transport consistent with calculated Fermi surface | established in part |
| E-02: heavy-element p-orbital honeycomb | established |
| E-03: charge transfer as a route | established in part |

The calculated items are established as results of the stated DFT calculation, not as measured properties.

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Phase identification | 1 | Supported | none | High |
| A-02 | EDX composition | 1 | Supported | none | High |
| A-03 | Au-Au distance | 1 | Supported | none | High |
| A-04 | Role of Ba layers | 2 | Partially Supported | Minor | Medium |
| A-05 | Air sensitivity | 1 | Supported | none | High |
| A-06 | Degradation and transport | 2 | Partially Supported | Minor | Medium |
| B-01 | Measured Au 4f shift | 1 | Supported | none | Medium |
| B-02 | Charging check | 1 | Supported | none | High |
| B-03 | Earlier positive shifts | 1 | Cannot Evaluate | Minor | Low |
| B-04 | Z+1 agreement | 2 | Partially Supported | Minor | High |
| B-05 | Population analysis | 1 | Supported | none | Medium |
| B-06 | Charge transfer (abstract) | 2 | Partially Supported | Major | Medium |
| C-01 | Au 6p dominance | 2 | Supported | none | Medium |
| C-02 | DOS location | 1 | Contradicted | Cosmetic | High |
| C-03 | Elemental Au comparison | 1 | Supported | none | Medium |
| C-04 | pxy and pz occupation | 1 | Supported | none | High |
| C-05 | Dirac crossing at K | 1 | Supported | none | High |
| C-06 | SOC gap at K | 1 | Supported | none | High |
| C-07 | Heavy-graphene physics | 2 | Partially Supported | Minor | High |
| C-08 | Mirror-protected loop | 2 | Supported | none | High |
| C-09 | Interlayer origin | 2 | Supported | none | Medium |
| C-10 | Zak phase | 2 | Supported | none | Medium |
| C-11 | SOC gap 15-75 meV | 2 | Supported | none | Medium |
| C-12 | Torus-like Fermi surface | 2 | Supported | none | Medium |
| D-01 | Metallic resistivity | 1 | Supported | none | High |
| D-02 | Large nonsaturating MR | 1 | Supported | none | High |
| D-03 | Nonlinear Hall effect | 1 | Supported | none | Medium |
| D-04 | Two-carrier parameters | 2 | Partially Supported | Minor | High |
| D-05 | Electron-hole coexistence | 2 | Supported | none | Medium |
| D-06 | Near compensation | 2 | Unsupported | Minor | High |
| D-07 | Angle dependence | 1 | Supported | none | High |
| D-08 | Three-dimensionality | 1 | Supported | none | Medium |
| D-09 | Kohler scaling | 2 | Partially Supported | Minor | Medium |
| E-01 | Consistency with calculated Fermi surface | 2 | Partially Supported | Major | Medium |
| E-02 | Honeycomb platform established | 2 | Supported | none | Medium |
| E-03 | Charge transfer as a route | 2 | Partially Supported | Major | Medium |
| E-04 | Materials platform | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Rangel 2012 | full_text | confirmed |
| C-002 | Wertheim 1979 | abstract | confirmed |
| C-003 | Carley 1997 | abstract | unverified |
| C-004 | Johansson 1980 | abstract | confirmed |
| C-005 | Chan 2016 | full_text | confirmed |
| C-006 | Kim 2015 | full_text | confirmed |
| C-007 | Jansen 2008 | abstract | confirmed |
| C-008 | Liu 2017 | abstract | confirmed |
| C-009 | Kashiwaya 2024 | abstract | confirmed |
| C-010 | Harms 2008 | none | unverified |

## Appendix C: Limits of this review

- Ref. [20] (not found) was not read; [24] and [25] only as abstracts, so the sign of earlier shifts and the Table S1 experimental values are unverified.
- Rangel, Chan and Kim were read as arXiv versions (text; figures not viewed). The goldene study was read only as an abstract.
- No raw data or input files; no DFT was rerun. Plot values were read from rendered figures.
- The compensation argument assumes stoichiometric, nonmagnetic BaAu2.
