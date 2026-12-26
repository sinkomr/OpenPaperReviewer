# Review of "Comparing Bragg coherent diffraction imaging and molecular statics simulations to investigate three-dimensional strain field in metallic nanocrystals"

| | |
|---|---|
| Paper | arXiv:2612.02753v1 |
| Notices on the paper | none found (arXiv abstract page, Crossref record of the journal version) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. A journal version exists (J. Appl. Cryst., doi:10.1107/s1600576726010733); it and its supplement could not be opened, so only arXiv v1 is reviewed.

## 1. Summary

The paper compares Bragg coherent diffraction imaging (BCDI) strain maps of supported nanocrystals with molecular statics models that are far smaller than the particles. The parameter studies hold up: interatomic potential, voxel size and imposed base strain visibly change the simulated maps, and simulated amplitudes, rescaled by the size ratio, are of the measured order of magnitude. The headline agreement is weaker than stated. No metric or uncertainty is given, and in Fig. 5 parts of the measured NC650 particle, including the centres of three upper facets, have the opposite sign to all three models. Tensile and free boundary conditions are excluded only with the potential the paper rejects, and thermal mismatch, named as the source of interface strain, is never calculated. No finding is rated Critical: each headline claim survives in a narrower form.

**In plain language.** X-rays can map how the atomic spacing inside a tiny metal crystal is stretched or squeezed. The paper checks such maps against computer models of much smaller crystals. The models get some surfaces right, but others come out squeezed where the measurement shows stretched. The methods for studying what changes the models are useful; the statement that they reproduce the measurements quantitatively is not yet shown.

## 2. What the paper establishes

- A working chain from atomistic model to computed diffraction pattern to retrieved strain, cross-checked against direct atomic-position strain (A-02, A-04). Passing simulated data through the same inversion as measured data is a sound design.
- Retrieved surface strain depends strongly on voxel size; the (1̄1̄1) mean falls about fourfold between 0.25 and 0.76 nm voxels (B-07). At fixed shape and potential, displacement maps at 25 and 170 nm look alike (B-01).
- The interatomic potential has a large effect (C-09), and the imposed base strain changes the field throughout the particle (C-14).
- For the Au particle, a strain-free crystal cannot give the measured asymmetric pattern (D-01), and a coherent twin hardly changes the pattern (D-02).
- Measured NC650 facets show tension on {1̄1̄3}-type and compression on {1̄11}-type regions (E-10); the same data were reported earlier [C-002].
- The Foiles model of NC300 matches the broad pattern and scaled amplitude of the measured bulk slice by eye (Fig. 8a,b), without a residual (C-05).
- The workflow and its parameter study are described as stated (E-02, E-09, E-11, E-12, E-04).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Agreement with experiment is partial and judged by eye (C-01, C-02, C-04)

The abstract says the features are "quantitatively reproduced". Figs. 5b-d plot the three models on colour ranges 18, 7.2 and 2.6 times the experimental one. A 1/size rescaling brings the amplitudes to within about 1.6 of the data, which is to the paper's credit, but the signs do not all match. At the centres of (001), (1̄13) and (11̄3) the data are tensile and all models compressive. Over most of their area (001) and (11̄3) differ in this way, although the lower parts of the model facets are tensile; (1̄13) is mixed in the data, with the same gradient as the models but a shifted zero line. On (1̄1̄1) the data are strongly compressive and the models near zero. The (1̄1̄3) tension does match. The statement that {001} and {113} facets go into tension and are "well captured" holds for (113̄) in Fig. 10, not for all these facets, nor for (100) of NC300 in Fig. 10b. No residual, correlation or per-facet table with uncertainties appears in the main text (it may exist in the supplement). Measured amplitudes near 1e-4 are also at a level where BCDI artefacts and isosurface choice can matter [C-001], and no resolution or uncertainty is quoted. To resolve: per-facet means with errors for data and models on one stated scaling, and residual maps.

![Facet patches sampled in Fig. 5](figures/fig5_facets.png)

*Green squares mark the sampled patches: experiment (left), 32 nm model (middle), 160 nm model (right). Compare the upper row of three facets and the bottom facet. From Fig. 5a, b, d of Dupraz et al., arXiv:2612.02753v1; CC BY 4.0; cropped, rearranged, downscaled and marked by this review. Colour bars differ between panels (see the original).*

#### I-2: Tensile and free boundaries are excluded only with the rejected potential (C-13)

Fig. 7d,e use Zhou, which the paper judges inconsistent with the data on key facets; Foiles is shown only with compressive strain. Nor is the exclusion obvious from the images: the free-standing case is bluish on (1̄1̄1), as the data are. The sign of the Pt interface strain rests on this test. To resolve: Foiles runs that are tensile and free, scored with a residual (Supplementary Fig. 2 may hold part of this).

#### I-3: The thermal origin of the interface strain is not established (C-17)

The abstract attributes the base strain to thermal mismatch, but no expansion coefficients, temperature step or estimate is given, and Pt and Au are assigned opposite signs without comment. Molecular statics on a fixed shape also does not show relaxation "toward the equilibrium crystal shape". What the models do support: surface relaxation at the given shape plus a base constraint shape the simulated fields. To resolve: a mismatch estimate with sign for each metal, or one particle imaged at several temperatures.

#### I-4: No defect structure is imaged (E-01)

The abstract says BCDI "reveals detailed defect structures". Heterogeneous surface strain is shown for two Pt particles; no dislocation, fault or other defect is shown in real space. The Au twin is inferred from a diffraction pattern.

#### I-5: Predicting unmeasured strain components is not demonstrated (E-06)

The paper states the estimate is model-based and depends on model accuracy (p.14). No unmeasured component is tested here, "consistent" has no threshold, and one projected component does not determine the tensor. The cited single-reflection example could be read only as an abstract [C-013]. To resolve: predict two further reflections and measure them.

## 4. Minor and cosmetic points

- Bulk strain (C-05): Fig. 8 gives model and data scales that agree after size rescaling, and the broad pattern matches by eye; no residual is given.
- NC300 base strain (C-06): the main text cannot show that -0.26 % is best, since Fig. 8 has one Foiles run and Zhou runs at other strains; the series is said to be in Supplementary Fig. 2b.
- NC650 base strain (C-07): -0.025 % is an order-of-magnitude value with no fit criterion or uncertainty (the three runs rescale to 0.024-0.032 %). The earlier analysis imposed -0.05 % on a 200 nm model [C-002], which rescales to 0.015 %.
- Foiles versus Zhou (C-10): compared at one strain, -0.51 %; Zhou was not optimised.
- Faceting (C-15, C-16): the equal-size models of Fig. 10c,d show that shape changes the field, but not that it causes the main measured difference or that matched faceting fits better; their potential and base strain are not stated.
- Eq. 2 has a phase sign inconsistent with Eq. 1's convention, and Eq. 3 equates the dimensionless g·u with a displacement (A-01) [C-001].
- A 10 Å OVITO averaging radius is not smaller than a 12.76 Å voxel (A-03).
- Non-equilibrium shape: ratios not printed, Au compared with Pt, and one of the three references is about grain boundaries (A-05) [C-012].
- Au crystals are said to come from a "Pt film" (A-06).
- The 3°/0.012° scan matches NC300; the source of the data gives 2°/0.005° for NP650 (A-07) [C-002]. Temperature and gas cell are missing from Methods.
- Size independence "only depends on the NC shape" needs "at fixed material and potential" (B-02).
- Strain scales as 1/size, not "with the size" (B-03, B-09); size, voxel and imposed strain change together in Fig. 5b,d (B-04); size/voxel is 52, 65, 52 versus 79 in experiment, not constant (B-05).
- Atomic-layer strain versus size and bulk voxel sensitivity rest on the supplement (B-06, B-08), as does the cross-material statement (E-03).
- The bottom facet "captured for the 160 nm NC" is closer than in the 32 nm model but near zero on average, where the data are strongly compressive (C-03).
- The Au strain in the Fig. 9f caption (0.22 %) disagrees with the text (0.5 % at 50 nm), and "best agreement" has no measure (C-08, C-18).
- "Fitted to elastic constants" is offered as why Foiles does better without comparing any property of the two potentials (C-11) [C-004, unverified for Zhou: C-005].
- The Pd example: the cited study finds subsurface hydrogen to be the missing ingredient (C-12) [C-006].
- The twin is not separated from an uncut crystal by this pattern (D-03).
- Isolating catalytic strain by thermal subtraction is proposed, not shown (E-05).
- Kim et al. attribute edge strain mainly to oxygen (E-07) [C-008]. The FLARE model, not its training, is twice as fast as ReaxFF (E-08) [C-009].
- Figs. 5a, 7a, 8a and 10a,b appear to show data published in 2022 [C-002], which also compared NP650 with a 200 nm Foiles model. The present paper cites it only for a general sentence on p.14 and should say where the data come from (E-11).
- The Fig. 5 caption labels panel d as "c". THH acquisition is described but no THH data are shown.

## 6. References

Support their use: Dupraz 2022 [C-002], Foiles (abstract) [C-004], Huang (abstract) [C-011], Johansson [C-010], Ulvestad (preprint) [C-016], Carnis 2021 [C-017], Atlan 2023 (abstract) [C-014]. Support in part: Atlan 2025 [C-006], Kim [C-008], Watari (adsorption-induced strain, abstract) [C-007], Newton (abstract; shows full-tensor recovery from six reflections, not the three-reflection minimum) [C-015]. Does not support: Zheng for surface energies [C-012]; Vandermause (preprint and published abstract) for "training speeds" [C-009]. Could not be judged: Zhou fitting targets [C-005]; the OVITO method from ref. 43, whose preprint applies OVITO without presenting that method [C-003]; Chatelier beyond its abstract [C-013]. Refs. 47 and 48 were read at most as abstracts and no verdict rests on them. Ref. 46 has an erratum and ref. 56 a correction.

## 7. Methods

- Reconstruction recipe is stated in detail; resolution, isosurface and strain uncertainty are not (gap).
- The atoms-to-pattern-to-inversion chain is sound; potential properties, force tolerance and interface constraint details are missing.
- Comparison lacks a metric and a stated scaling (gap).
- Imposed strains do follow 1/size to about ±15 %, consistent with surface-stress elasticity [C-002].
- Controls mix factors (gap). Sample and scan reporting has inconsistencies.
- Data on request only; no code or input files.

## 8. What would settle the open questions

Items 1 and 2 address I-1 and I-2, item 3 I-3, and item 6 I-5.

1. Per-facet experimental and simulated means with uncertainties, and residual maps after a stated 1/size rescaling, including the Fig. 8 slices.
2. A base-strain series for Foiles and Zhou (and Sheng) with free and tensile cases, scored by that residual.
3. A thermal-mismatch estimate for Pt and Au on c-plane sapphire, or temperature-series BCDI.
4. Both measured maps compared with both 200 nm shape models under stated conditions.
5. Independent-reconstruction scatter, resolution and isosurface sensitivity of the measured maps.
6. Multi-reflection BCDI on one particle to test predicted components.
7. A statement of data provenance and deposited input files.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| E-01: BCDI reveals defect structures and heterogeneous surface relaxation | established in part |
| C-01: features quantitatively reproduced by small models | established in part |
| C-02: experimental trends very well reproduced with Foiles, independent of size | established in part |
| E-02: potential, size, voxel, boundary conditions shape the maps | established |
| C-17: strain governed by surface relaxation and thermal-mismatch interface strain | established in part |
| E-06: consistent simulation predicts the full tensor | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Phase to displacement relation | 1 | Partially Supported | Minor | High |
| A-02 | iFT and atomic fields agree | 1 | Supported | none | High |
| A-03 | Why OVITO maxima are higher | 1 | Contradicted | Minor | Medium |
| A-04 | Voxel-averaged strain definition | 1 | Supported | none | High |
| A-05 | Non-equilibrium shape inferred from ratios | 1 | Partially Supported | Minor | Medium |
| A-06 | Origin of the Au nanocrystals | 1 | Contradicted | Cosmetic | High |
| A-07 | Rocking scan of the Pt particles | 1 | Contradicted | Minor | Medium |
| B-01 | Bulk displacement independent of size | 1 | Supported | none | Medium |
| B-02 | Free-particle displacement depends only on shape | 2 | Partially Supported | Minor | Medium |
| B-03 | Bulk strain scaling with size | 1 | Partially Supported | Minor | High |
| B-04 | Surface strain scaling and the factor five | 1 | Partially Supported | Minor | Medium |
| B-05 | Voxel to size ratio held constant | 1 | Contradicted | Minor | High |
| B-06 | Topmost-layer strain independent of size | 1 | Cannot Evaluate | Minor | Medium |
| B-07 | Voxel size changes retrieved surface strain | 1 | Supported | none | High |
| B-08 | Bulk strain less sensitive to voxel | 1 | Cannot Evaluate | Minor | Medium |
| B-09 | Scaling of the best interfacial strain | 2 | Partially Supported | Minor | High |
| C-01 | Features quantitatively reproduced | 2 | Partially Supported | Major | High |
| C-02 | Trends very well reproduced with Foiles | 2 | Partially Supported | Major | High |
| C-03 | Bottom facet captured only by large model | 2 | Partially Supported | Minor | Medium |
| C-04 | Tension on {001} and {113} captured | 2 | Partially Supported | Major | Medium |
| C-05 | Bulk strain reasonably reproduced | 2 | Partially Supported | Minor | Medium |
| C-06 | Best in-plane strain for NC300 | 2 | Cannot Evaluate | Minor | Medium |
| C-07 | Interfacial strain of NC650 | 2 | Partially Supported | Minor | Medium |
| C-08 | Au in-plane strain extrapolation | 2 | Partially Supported | Minor | High |
| C-09 | Potential has a large influence | 1 | Supported | none | High |
| C-10 | Foiles much more consistent than Zhou | 2 | Partially Supported | Minor | Medium |
| C-11 | Why Foiles does better | 2 | Unsupported | Minor | Low |
| C-12 | Cited Pd example of potential failure | 1 | Partially Supported | Minor | High |
| C-13 | Tensile or free boundary excluded | 2 | Partially Supported | Major | Medium |
| C-14 | Boundary condition acts through the volume | 1 | Supported | none | High |
| C-15 | NC650-NC300 difference due to faceting | 2 | Partially Supported | Minor | Medium |
| C-16 | Faceting improves agreement | 2 | Unsupported | Minor | Medium |
| C-17 | What governs the strain | 2 | Partially Supported | Major | Medium |
| C-18 | Au best agreement with substrate | 2 | Partially Supported | Minor | Medium |
| D-01 | Unrelaxed crystal cannot explain pattern | 1 | Supported | none | High |
| D-02 | Twin boundary leaves little signature | 1 | Supported | none | High |
| D-03 | Experiment confirms a twin boundary | 2 | Partially Supported | Minor | Medium |
| E-01 | BCDI reveals defects and relaxation | 1 | Partially Supported | Major | High |
| E-02 | Parameters that shape the maps | 1 | Supported | none | Medium |
| E-03 | Highly strained particles look alike across fcc metals | 2 | Cannot Evaluate | Minor | Medium |
| E-04 | Isosurface choice matters | 1 | Supported | none | High |
| E-05 | Isolating catalytic strain by subtraction | 2 | Unsupported | Minor | High |
| E-06 | Full tensor from one reflection | 2 | Partially Supported | Major | Medium |
| E-07 | Multiscale reactive MD example | 1 | Partially Supported | Minor | High |
| E-08 | FLARE training speed | 1 | Contradicted | Minor | High |
| E-09 | Earlier MS agreement with BCDI | 1 | Supported | none | Medium |
| E-10 | Measured facet strain of NC650 | 1 | Supported | none | Medium |
| E-11 | Combined approach presented | 1 | Supported | none | High |
| E-12 | Machine-learned potentials as a way forward | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Carnis, J. et al. Towards a quantitative determination of strain in Bragg Coherent X-ray Diffraction Imaging: artefacts and sign convention in reconstructions. Sci. Rep. 9, 17357 (2019) | full_text | confirmed |
| C-002 | Dupraz, M. et al. Imaging the facet surface strain state of supported multi-faceted Pt nanoparticles during reaction. Nat. Commun. 13, 3003 (2022) | full_text | confirmed |
| C-003 | Dupraz, M., Leake, S. J. & Richard, M.-I. Bragg coherent imaging of nanoprecipitates: role of superstructure reflections. J. Appl. Crystallogr. 53, 1353 (2020) | full_text | confirmed |
| C-004 | Foiles, S. M., Baskes, M. I. & Daw, M. S. Embedded-atom-method functions for the fcc metals Cu, Ag, Au, Ni, Pd, Pt, and their alloys. Phys. Rev. B 33, 7983 (1986) | abstract | confirmed |
| C-005 | Zhou, X. W., Johnson, R. A. & Wadley, H. N. G. Misfit-energy-increasing dislocations in vapor-deposited CoFe/NiFe multilayers. Phys. Rev. B 69, 144113 (2004) | abstract | unverified |
| C-006 | Atlan, C. et al. Probing Strain in Individual Palladium Nanocrystals during Electrochemically Induced Phase Transitions. J. Am. Chem. Soc. 147, 25417 (2025) | full_text | confirmed |
| C-007 | Watari, M. et al. Differential stress induced by thiol adsorption on facetted nanocrystals. Nat. Mater. 10, 862 (2011) | abstract | confirmed |
| C-008 | Kim, D. et al. Active site localization of methane oxidation on Pt nanocrystals. Nat. Commun. 9, 3422 (2018) | full_text | confirmed |
| C-009 | Vandermause, J. et al. Active learning of reactive Bayesian force fields applied to heterogeneous catalysis dynamics. Nat. Commun. 13, 5183 (2022) | full_text | confirmed |
| C-010 | Johansson, A. et al. Micron-scale heterogeneous catalysis with Bayesian force fields from first principles and active learning. arXiv (2022) | full_text | confirmed |
| C-011 | Huang, W. J. et al. Coordination-dependent surface atomic contraction in nanocrystals revealed by coherent diffraction. Nat. Mater. 7, 308 (2008) | abstract | confirmed |
| C-012 | Zheng, H. et al. Grain boundary properties of elemental metals. arXiv (2019) | full_text | confirmed |
| C-013 | Chatelier, C. et al. Unveiling Core-Shell Structure Formation in a Ni3Fe Nanoparticle with In Situ Multi-Bragg Coherent Diffraction Imaging. ACS Nano 18, 13517 (2024) | abstract | confirmed |
| C-014 | Atlan, C. et al. Imaging the strain evolution of a platinum nanoparticle under electrochemical control. Nat. Mater. 22, 754 (2023) | abstract | confirmed |
| C-015 | Newton, M. C. et al. Three-dimensional imaging of strain in a single ZnO nanorod. Nat. Mater. 9, 120 (2010) | abstract | confirmed |
| C-016 | Ulvestad, A. et al. In Situ 3D Imaging of Catalysis Induced Strain in Gold Nanoparticles. J. Phys. Chem. Lett. 7, 3008 (2016) | full_text | confirmed |
| C-017 | Carnis, J. et al. Twin boundary migration in an individual platinum nanocrystal during catalytic CO oxidation. Nat. Commun. 12, 5385 (2021) | full_text | confirmed |

## Appendix C: Limits of this review

- Supplementary material (Table 1, Figures 1-13, Section 9) was not available: no ancillary files on arXiv; journals.iucr.org returned 403. Some findings, notably the absence of per-facet tables, may be answered there.
- The journal version (2027 issue) was not read; it may differ from v1.
- Facet values come from colours in rendered figures (about ±0.2 of full scale) at single patches, not from data.
- HAL, Research Square and the NIST potential repository were refused by the session network.
- Sapphire and Pt expansion coefficients were not verified; no verdict rests on them.
- Zhou 2004 fitting targets are unverified. Several background references were checked for their record only, or not at all where they lack an identifier.
- No raw data or input files; no simulation was rerun.
