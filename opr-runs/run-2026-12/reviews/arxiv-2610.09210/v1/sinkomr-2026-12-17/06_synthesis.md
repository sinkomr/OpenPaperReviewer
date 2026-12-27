# Review of "Multiorbital Anisotropy and Magnetic Excitations in Trilayer Nickelate Pr4Ni3O10"

| | |
|---|---|
| Paper | arXiv:2610.09210, version v1 (6 Oct 2026), with the Supplemental Material appended to the PDF |
| Notices on the paper | none found (arXiv landing page opened 2026-12-17) |
| Review | standard; 2026-12-17 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.0 |
| Model | Sonnet 5.5 (claude-sonnet-5-5); effort: high (Phases 0 to 6, and Phase 7 by a separate agent on the same model and effort) |
| Tool | Claude Code 2.1.351 (Claude Code) |
| Citation verification | partial (set in Phase 7 from the citations table: 12 sources opened and confirmed or corrected, 4 not opened, see Appendix B) |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports polarization-dependent Ni L-edge and O K-edge XAS, incident-energy RIXS maps, and momentum-resolved low-energy Ni L3 RIXS on a Pr4Ni3O10 single crystal at 30 K. It claims that sigma/pi dichroism separates in-plane and out-of-plane Ni-O hybridization channels, that dispersive magnetic excitations of 20-85 meV soften toward the incommensurate SDW vector, that a spin-wave analysis gives an effective coupling Jz of about 16 meV between the outer layers, comparable to the in-plane couplings, that this is similar to La4Ni3O10, and that layer architecture rather than rare-earth substitution is a key control of the magnetic interactions. The measurements and the main observations hold: the clean Ni L3 edge, the dichroism, the dispersion and its softening at H = -0.31, and a sizable Jz of 15-21 meV in three model classes. The principal limit is the last claim: that layer architecture is "a key" or "a primary" control parameter rests on a comparison with bilayer and La-based values from other studies and models, not on data in the paper; the quoted exchange uncertainties are statistical only, the twin-domain weighting is assumed, and several orbital interpretations are argued, not tested.

**In plain language.** The authors shone soft X-rays on a nickel oxide crystal and measured how the X-rays lose small amounts of energy to magnetic waves in the crystal. They find waves with the expected behaviour, and a fit tells them that the magnetic link between the top and bottom nickel-oxygen planes of each three-plane block is about as strong as the links within a plane, much like in the lanthanum version of the material. The measurements look sound. The step from this to saying that the number of layers, rather than the rare-earth atom, is what controls the magnetism is a reasonable idea supported by comparison with other people's numbers, but this paper does not test it directly.

## 2. What the paper establishes

- **Clean Ni L3 edge (A-04).** The Pr compound has no rare-earth edge on top of the Ni L3 resonance (Fig. 2a), unlike La4Ni3O10 whose La M4 peak has to be fitted and subtracted.
- **Polarization dependence (B-01 to B-04, B-06, C-01, C-02, C-04, C-06).** The sigma and pi XAS differ at both the Ni L3 and O K edges, by about 0.2-0.3 eV in the energy of the Ni L3 main peak and the O K pre-edge (the Ni L3 shoulder and high-energy side do not move) and in line shape, in total-electron and total-fluorescence yield alike, while the Ni L2 edge shows no visible shift; the RIXS dd peak is larger for pi light and the O K charge-transfer profile differs above 3 eV. Together these show that the unoccupied in-plane and out-of-plane Ni-O states are spectroscopically distinct. (Strength of the hybridization in each channel is not quantified.)
- **Dispersive, softening excitations (D-01, D-03, D-04).** Low-energy excitations disperse over about 45-85 meV along (H,H) and (H,0); along (H,H) the energy falls from about 83 to about 60 meV toward H = -0.31 while the near-elastic weight rises about eightfold, at the diffraction wave vector of this compound (0.309 from Ref. 12 in the paper's notation). The raw spectra and complete fit decompositions are shown (Figs. S10, S14-S17).
- **A sizable interlayer coupling (E-02, E-05, E-09).** In three spin-model classes the effective coupling between the outer layers is 14.8-21.4 meV, of the size of the nearest-neighbour in-plane coupling (16-19 meV) and larger than J3 (4.5-10 meV); the data respond visibly to Jz (Fig. S20). The constraint that fixes the SDW vector is correctly derived and places the classical minimum at (0.31,0.31); the limits of the spin-wave approach near intermediate coupling are stated.
- **Similarity to La4Ni3O10 (F-01, F-02, F-04).** The like-for-like comparisons agree within the stated uncertainties: LSWT 15.8 against 22.3 +/- 5.5 meV (Ref. 34), stripe-dimer 21.4 against 22(1) meV (Ref. 31), with in-plane J1 and J3 close as well. "Similar" holds to roughly 30%.
- **Methods done well.** Polarization sweeps in two detection channels at two edges; the full set of raw spectra and fit decompositions; an independently integrated quasi-elastic intensity (Fig. S12); several spin-model classes with limitations stated; the La M4 subtraction and its imperfection openly described; the supplement is complete.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Layer architecture as a "key" or "primary" control knob rests on other studies' values (F-05)

The abstract states that the results "identify the multilayer architecture, rather than rare-earth substitution alone, as a key control knob", and the conclusions call it "a primary control parameter of the magnetic-interaction hierarchy in RP nickelates". The paper itself measures one compound, Pr4Ni3O10. The contrast is built from La4Ni3O10 values (Refs. 31, 34, 35) and bilayer La3Ni2O7 values (Refs. 5, 31, 46, 47) from other groups, techniques and models (RIXS and neutron; spin-wave, dimer and stripe models; different temperatures and resolutions). Two points follow. First, the bilayer scale is quoted as "approximately 50-70 meV", while one of the cited sources (Ref. 47, preferred model) gives about 40 meV (F-03); the contrast with the 15-22 meV trilayer values stands either way. Second, the data do not separate layer architecture from other differences between bilayer and trilayer compounds: Ni filling, oxygen stoichiometry and vacancies, structural distortion, polymorph, and the model used. The companion paper, Ref. 31, gives a partial answer: LNO-1313 and the bilayer LNO-2222 have the same nominal filling (d7.5) and different interlayer coupling (22(1) against 52.6(6) meV; the trilayer value is a fit with La4Ni3O10 as the representative case, not a separate fit to LNO-1313), while La4Ni3O10 (d7.33) resembles LNO-1313; that supports an architectural origin, but it is evidence from another paper (opened in this run), and only for La. No other rare earth, no other layer number, and no pressure dependence is measured here. The abstract's "a key control knob" is also weaker than the conclusions' "a primary control parameter". What stands: the interlayer scale of the La and Pr trilayers is similar and about two to three times smaller than that of the La bilayer in the cited literature. What would resolve it: the same method and analysis applied to several members of the series with filling and stoichiometry known, or, within the present data, a table of like-for-like parameters (same model class) for La and Pr trilayers and the La bilayer with uncertainties.

## 4. Minor and cosmetic points

Minor (Partially Supported or Unsupported claims at Minor severity):

- A-02 The sample's thermal history is not stated; Ref. 12 reports that the Ni SDW is irreversibly changed on cooling through about 26 K, which sits 4 K below the measurement temperature.
- B-03 The Ni L3 main peak and leading edge shift by 0.2-0.3 eV, but the shoulder near 857 eV and the high-energy side coincide for sigma and pi (Figs. 2a, S2a,d), so "two broad spectral components ... displaced together" is not what the figures show; this also argues against a rigid energy offset between the two settings.
- B-05 The attribution of the broader pi XAS profiles to interlayer-hybridized molecular orbitals is not discriminated from simpler explanations.
- C-03 The pi enhancement of the dd peak is not quantified, and its assignment to 3dz2-r2 character is not tested; the 1 eV peak has "minimal polarization dependence" in bilayer La3Ni2O7 and weak orbital polarization in La4Ni3O10 in Ref. 31, and the text calls the Pr response "similar" to La.
- C-05 and C-07 The "La-hybridized charge-transfer" label for the 3-6 eV feature and the molecular-subband reading of the O K response are unverified inferences (C-05 rests on a reference I did not open).
- D-02 The cited polarimetric support concerns other modes (the 100 and 200 meV modes in Ref. 35) or the quasi-elastic SDW peak (Ref. 34); for the 60 meV mode it is indirect. The assignment is credible from D-03 and D-07, but a temperature dependence across the transition or polarization analysis on this crystal would settle it.
- D-08 The exclusion of an inner-layer moment is borrowed from La4Ni3O10 and not shown for these data; the L range covers 1.85-3.6 only.
- E-01 Equal twin populations are assumed; the (H,-H,L) plane was not measured to test it (it was for LNO-1313 in Ref. 31).
- E-03, E-04 The quoted errors are statistical only (the paper says so), J3 is constrained, the J1-J2 covariance is not shown (the quoted +/- 0.1 on J3 is smaller than independent errors would give), and the agreement between model and data in Fig. 4 is judged by eye, with different colour scales.
- E-06 "Slightly larger than J1" is not established: Jz - J1 = 0.1 +/- 0.7 meV, and the sign differs between models.
- E-07, E-08 The link between Jz and the 3dz2-r2-O 2pz hybridization, and the argument from R4Ni3O8 (where the small interlayer coupling is assumed and the filling differs), are plausible and untested.
- E-10 The three alternative descriptions are not independent, and the 13x13 result is the best of three trial values, not a fit.
- F-03 Ref. 47 gives about 40 meV for the bilayer, outside "50-70 meV".
- G-01 The data statement points to a placeholder reference (Ref. 54) and the ESRF data are embargoed for three years; no fitting code is mentioned.

Cosmetic:

- The Ni L3 peak shift is described as "approximately 0.2 eV"; the main peaks in Fig. 2a are about 0.3 eV apart (the leading edge about 0.2 eV).
- The J3 value for J2 = 0 is printed as 10.189 meV in Figs. S18 and S20, while the other entries of Fig. S19 follow from 10.187 meV.
- Fig. 3c,f have no tick labels on the intensity axis; the main-text Fig. 2 does not state TEY or TFY.
- The footnote to the Supplemental Material has a blank URL; Ref. 7 has the online year (2025) in Crossref against 2026 in the paper.
- The abstract says "a key control knob", the conclusions "a primary control parameter".

## 5. Concerns raised at intake

Not applicable: standard review, no concerns were given.

## 6. References

Opened in full (Phase 4): Ref. 31 (He et al.), Ref. 34 (Chen et al.), Ref. 35 (Chan et al.), Ref. 12 (Samarakoon et al., preprint version), Ref. 43 (Jiang et al.), Ref. 28 (Lin et al., preprint version) and Ref. 47 (L. Chen et al., v1 and v2). All have records that match the paper's citation.

- Ref. 34: Supports. La4Ni3O10 values SJz = 22.3 +/- 5.5 meV from the same model class.
- Ref. 31: Supports in part. Values and the L-periodicity statement are as cited; they concern La4Ni3O10 with a different model; equal twin populations were tested there but not for Pr.
- Ref. 35: Supports in part. Exchange values as cited; polarimetric RIXS exists but covers the 100 and 200 meV modes.
- Ref. 12: Supports in part. Wave vector, 26 K transition and the outer-layer/node picture are in the source; the node is a favoured model bounded at about 60% of the outer moment; an irreversible change of the Ni SDW below 26 K is reported.
- Ref. 43: Supports. Two orthogonal domains are shown; populations are not.
- Ref. 28: Supports in part. In-plane dominance in R4Ni3O8; the small interlayer coupling is anticipated, not measured.
- Ref. 47: Supports in part. The preferred bilayer SJc is about 40 meV.

Not read: Refs. 5 (record and correction notice only; the correction adds a funding sentence), 13, 14, 30, 44, 45, 46, 57 and the bilayer values they carry; the background references 1-4, 6-10, 15-27, 29, 32, 33, 36-42, 48-53, 55, 56 were checked for their records only. Records for 57 entries were looked up and match, except for a print-versus-online year difference in Ref. 7.

## 7. Methods

Crystal growth and Laue check are standard but the sample is not further characterized (Topic 1). The XAS is done in two detection channels and agrees, with no explicit energy-scale check between polarization settings (Topic 2). The RIXS maps support qualitative polarization statements and need quantification (Topic 3). The spectral fits are well documented with raw data shown; the energy definition and number-of-mode rule need stating (Topic 4). The spin-wave modelling is competently built (the SDW constraint is correct) with statistical-only errors and an assumed twin weighting (Topic 5). The alternative models are an honest robustness exercise but not independent (Topic 6). The La comparison is supported when done like for like (Topic 7). Controls for the magnetic assignment and the orbital interpretations are by argument (Topic 8). One crystal; no uncertainty budget (Topic 9). Data not yet available (Topic 10).

## 8. What would settle the open questions

Smallest set for the one Major finding (F-05): a table of like-for-like exchange parameters (same model class and analysis) for La and Pr trilayers and a La bilayer with uncertainties; a statement of the claim as "in La/Pr trilayers versus La bilayers" with the controlled variables listed.

Others, most decisive first:

1. A temperature dependence of the (H,H) scan across the density-wave transition, or outgoing-polarization analysis, on this crystal (D-02).
2. A refit with the twin fraction free, and a (H,-H,L) scan (E-01).
3. The fit covariance, residuals and the one-/two-mode and fit-window sensitivity; energies in a table with their definition (E-03, E-04, D-01).
4. The three spin models fitted with free parameters and a common figure of merit, with the spread of Jz given as a systematic uncertainty (E-10).
5. An energy-scale reference for sigma and pi and the detection mode of Fig. 2 (B-04).
6. Calculations of the polarization-dependent XAS/RIXS and of the interlayer superexchange (B-05, C-03, C-07, E-07).
7. The cooling history of the sample, the spot size and the repository DOI (A-02, E-01, G-01).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-04: absence of an overlapping rare-earth resonance gives direct access to the Ni L3 edge | established |
| B-06: polarization-dependent XAS/RIXS resolve distinct planar and out-of-plane Ni-O hybridization channels | established |
| D-01: dispersive low-energy excitations, 20-85 meV | established |
| D-03: softening toward H = -0.31 with weight accumulating near zero loss | established |
| E-05: a sizable interlayer exchange comparable to the leading in-plane interactions | established |
| F-04: robust against rare-earth substitution | established |
| F-05: multilayer architecture as a key control knob | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Crystal growth | 1 | Supported | none | Medium |
| A-02 | Measured at 30 K, probing the Ni-sublattice density wave | 2 | Partially Supported | Minor | Medium |
| A-03 | Energy resolution | 1 | Supported | none | High |
| A-04 | No overlapping rare-earth resonance at the Ni L3 edge | 1 | Supported | none | High |
| A-05 | La and Pr Ni L3 line shapes similar after subtraction | 1 | Supported | none | Medium |
| B-01 | Polarization geometry | 1 | Supported | none | High |
| B-02 | O K pre-edge shift of about 0.2 eV | 1 | Supported | none | Medium |
| B-03 | Ni L3 shift of about 0.2 eV, two components displaced together | 1 | Partially Supported | Minor | Medium |
| B-04 | Common anisotropy of the hybridized Ni-O states | 2 | Supported | none | Medium |
| B-05 | Broader pi profiles and interlayer-hybridized molecular orbitals | 2 | Partially Supported | Minor | Low |
| B-06 | Polarization dependence resolves distinct planar and out-of-plane Ni-O hybridization channels | 2 | Supported | none | Medium |
| C-01 | Resonant incident energy shifts lower for pi | 1 | Supported | none | Medium |
| C-02 | dd manifold enhanced for pi polarization | 1 | Supported | none | Medium |
| C-03 | Larger 3dz2-r2 contribution to the orbital excitations | 2 | Partially Supported | Minor | Medium |
| C-04 | Pr dd response broader; no 3-6 eV La-hybridized feature | 1 | Supported | none | Medium |
| C-05 | La-hybridized charge-transfer assignment of the 3-6 eV feature | 2 | Partially Supported | Minor | Low |
| C-06 | O K charge-transfer line shape differs between polarizations | 1 | Supported | none | Medium |
| C-07 | Molecular-subband interpretation of the broader pi O K response | 2 | Partially Supported | Minor | Low |
| C-08 | A 50 meV excitation at the O K pre-edge consistent with a phonon | 1 | Supported | none | Medium |
| D-01 | Dispersive low-energy excitations, 20-85 meV | 2 | Supported | none | Medium |
| D-02 | Magnetic assignment supported by polarimetric RIXS on related nickelates | 2 | Partially Supported | Minor | Medium |
| D-03 | Softening toward H = -0.31 with weight accumulating at zero loss | 2 | Supported | none | Medium |
| D-04 | The softening coincides with the diffraction SDW vector | 2 | Supported | none | Medium |
| D-05 | MIR continuum resonates at Ni L3, varies weakly with momentum | 1 | Supported | none | Medium |
| D-06 | Weaker MIR intensity in Pr than in La4Ni3O10 | 1 | Supported | none | Medium |
| D-07 | Pronounced L modulation of the weight; energies vary more modestly | 1 | Supported | none | Medium |
| D-08 | L periodicity consistent with a node on the inner layer | 2 | Partially Supported | Minor | Medium |
| E-01 | Twin domains averaged with equal weight | 2 | Partially Supported | Minor | Medium |
| E-02 | J3 constrained to keep the SDW wave vector at 0.31 | 1 | Supported | none | High |
| E-03 | Fitted J1, J2, J3 and Jz | 2 | Partially Supported | Minor | Medium |
| E-04 | The calculation reproduces dispersion and relative intensities | 2 | Partially Supported | Minor | Medium |
| E-05 | A sizable interlayer exchange comparable to the leading in-plane interactions | 2 | Supported | none | Medium |
| E-06 | Jz comparable to, and slightly larger than, J1 | 1 | Partially Supported | Minor | High |
| E-07 | Large Jz consistent with the 3dz2-r2 - O 2pz hybridization seen in XAS | 2 | Partially Supported | Minor | Medium |
| E-08 | Comparison with square-planar R4Ni3O8 | 2 | Partially Supported | Minor | Medium |
| E-09 | Intermediate-coupling regime | 1 | Supported | none | Medium |
| E-10 | Alternative descriptions give Jz of about 15-21 meV | 2 | Partially Supported | Minor | Medium |
| F-01 | La4Ni3O10 interaction scales from the literature | 1 | Supported | none | High |
| F-02 | Interlayer interaction similar between Pr and La trilayers | 2 | Supported | none | Medium |
| F-03 | Bilayer La3Ni2O7 interlayer scale of 50-70 meV | 1 | Partially Supported | Minor | Medium |
| F-04 | Robust against rare-earth substitution | 2 | Supported | none | Medium |
| F-05 | Multilayer architecture as a key control knob | 3 | Partially Supported | Major | Medium |
| F-06 | An ambient-pressure reference for the pressure evolution | 1 | Supported | none | Medium |
| G-01 | Supporting data openly available from Zenodo | 1 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | W. He et al., Layer architecture shapes electronic, magnetic, and lattice interactions in Ruddlesden-Popper nickelates, arXiv:2609.04532 (2026) (paper Ref. 31); arXiv:2609.04532; https://arxiv.org/abs/2609.04532 | full_text | confirmed |
| C-002 | X. Chen et al., Dissecting superconductivity in the Ruddlesden-Popper nickelates: the role of electron correlation and interlayer magnetic exchange, arXiv:2604.01902 (2026) (paper Ref. 34); arXiv:2604.01902; https://arxiv.org/abs/2604.01902 | full_text | confirmed |
| C-003 | Y. Chan et al., Collective spin excitations in trilayer nickelate La4Ni3O10, arXiv:2604.04643 (2026) (paper Ref. 35); arXiv:2604.04643; https://arxiv.org/abs/2604.04643 | full_text | confirmed |
| C-004 | A. M. Samarakoon et al., Bootstrapped dimensional crossover of a spin density wave, Phys. Rev. X 13, 041018 (2023) (paper Ref. 12); read as arXiv:2208.08424; doi:10.1103/PhysRevX.13.041018; https://arxiv.org/abs/2208.08424 | full_text | confirmed |
| C-005 | Z. Jiang et al., Direct observation of unidirectional density wave and band splitting in a single-domain trilayer nickelate Pr4Ni3O10, arXiv:2602.02127 (2026) (paper Ref. 43); arXiv:2602.02127; https://arxiv.org/abs/2602.02127 | full_text | confirmed |
| C-006 | L. Chen et al., Nature of magnetism in bilayer nickelate La3Ni2O7 single crystals, arXiv:2605.03448v1 (2026) (paper Ref. 47); arXiv:2605.03448v1; https://arxiv.org/abs/2605.03448v1 | full_text | confirmed |
| C-007 | J. Q. Lin et al., Strong superexchange in a d9-delta nickelate revealed by resonant inelastic x-ray scattering, Phys. Rev. Lett. 126, 087001 (2021) (paper Ref. 28); read as arXiv:2008.08209; doi:10.1103/PhysRevLett.126.087001; https://arxiv.org/abs/2008.08209 | full_text | confirmed |
| C-008 | J. Ament et al., Resonant inelastic x-ray scattering studies of elementary excitations, Rev. Mod. Phys. 83, 705 (2011); read as arXiv:1009.3630; doi:10.1103/RevModPhys.83.705; https://arxiv.org/abs/1009.3630 | full_text | confirmed |
| C-009 | S. Toth and B. Lake, Linear spin wave theory for single-Q incommensurate magnetic structures, J. Phys.: Condens. Matter 27, 166002 (2015); read as arXiv:1402.6069; doi:10.1088/0953-8984/27/16/166002; https://arxiv.org/abs/1402.6069 | full_text | confirmed |
| C-010 | S. Lamsal and W. Montfrooij, Extracting paramagnon excitations from resonant inelastic x-ray scattering experiments, Phys. Rev. B 93, 214513 (2016); read as arXiv:1603.08805; doi:10.1103/PhysRevB.93.214513; https://arxiv.org/abs/1603.08805 | full_text | confirmed |
| C-011 | A. J. Achkar et al., Bulk sensitive x-ray absorption spectroscopy free of self-absorption effects, Phys. Rev. B 83, 081106(R) (2011); read as arXiv:1104.0259 (arXiv title: "Determination of total x-ray absorption coefficient using non-resonant x-ray emission"); doi:10.1103/PhysRevB.83.081106; https://arxiv.org/abs/1104.0259 | full_text | corrected |
| C-012 | X. Chen et al., Author Correction: Electronic and magnetic excitations in La3Ni2O7, Nat. Commun. 15, 10522 (2024); doi:10.1038/s41467-024-54993-6; https://www.nature.com/articles/s41467-024-54993-6 | full_text | confirmed |
| C-013 | X. Chen et al., Electronic and magnetic excitations in La3Ni2O7, Nat. Commun. 15, 9597 (2024) (paper Ref. 5); doi:10.1038/s41467-024-53863-5; https://doi.org/10.1038/s41467-024-53863-5 | metadata | unverified |
| C-014 | T. Xie et al., Strong interlayer magnetic exchange coupling in La3Ni2O7-δ revealed by inelastic neutron scattering, Science Bulletin 69, 3221 (2024) (paper Ref. 46); doi:10.1016/j.scib.2024.07.030; https://doi.org/10.1016/j.scib.2024.07.030 | metadata | unverified |
| C-015 | H. LaBollita et al., Electronic structure and magnetic tendencies of trilayer La4Ni3O10 under pressure, Phys. Rev. B 109, 195151 (2024) (paper Ref. 13); doi:10.1103/PhysRevB.109.195151; https://doi.org/10.1103/PhysRevB.109.195151 | metadata | unverified |
| C-016 | G. Fabbris et al., Resonant inelastic X-ray scattering data for Ruddlesden-Popper and reduced Ruddlesden-Popper nickelates, Sci. Data 10, 174 (2023) (paper Ref. 57; Ref. 10 of the Supplemental Material); doi:10.1038/s41597-023-02079-1; https://doi.org/10.1038/s41597-023-02079-1 | metadata | unverified |

Statuses are those set in Phase 7 (a separate agent opened each source again, checked its record and the statement it is cited for, and wrote `citations.json`). C-013 to C-016 are sources cited by the paper on which statements of the review lean; they were not opened beyond their bibliographic records and stay unverified, so the statements about the bilayer values (F-03, F-05), the molecular-orbital picture (B-05, C-07) and the incident-energy dependence of the 3-6 eV feature (C-05) rest partly on sources that were not read. C-011 was corrected: the review had given the arXiv title with the published venue.

## Appendix C: Limits of this review

- References 5, 13, 14, 30, 44, 45, 46 and 57 and the other background references were not opened beyond their bibliographic records; claims whose verdict leans on their content (B-05, C-05, C-07, E-09, F-03) are marked with Low or Medium confidence for that reason.
- The published (PRX, PRL) versions of Refs. 12 and 28 were not opened; preprint versions were read.
- No raw data were available to test the fits (the Zenodo reference is a placeholder and the ESRF data are embargoed); all numerical readings from plots are mine, from enlarged panels, with the uncertainties stated.
- No independent calculation of the spin-wave spectra was made; the checks I did were the derivation of the SDW constraint and of the minimum of the exchange energy, the geometry of polarization and the arithmetic on quoted numbers.
- Ni L2 and L3 absolute energy scales, the illuminated spot size, thermal history and the beamline's polarization-setting calibration are not stated in the paper and could not be checked.
- Phase 7 was done by a separate agent that had the files of the review but not the reasoning behind it; its log is `07_verification.md`.
