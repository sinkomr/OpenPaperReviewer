# Review of "Structural Anisotropy in Bi2Se3/λ-(BETS)2GaCl4 Topological Insulator/Superconductor Bilayer"

| | |
|---|---|
| Paper | arXiv:2611.33869v1 |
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

The paper coats faces of λ-(BETS)2GaCl4 crystals with a Bi2Se3 target by room-temperature pulsed-laser deposition, refines the crystal structure after 30 s, 4 min and 8 min, and runs band calculations on the refined structures. The table of refinements is arithmetically sound and shows that the ab-coated crystals at 4 and 8 min have larger cells than the pristine crystal, while the other coated crystals barely differ. It does not show that deposition caused this or that it depends reproducibly on face and time: each condition is a single refinement with no repeat or blank, and the 0.9% volume change is far larger than an order-of-magnitude film-stress estimate allows for the assumed crystal thickness. The calculations take these structures as input, so their agreement with them is not independent support.

**In plain language.** The authors put a thin coating on small organic crystals and saw that two of the coated crystals had slightly stretched internal structures. Because only one crystal was measured in each case, it is not yet clear that the coating did this. The computer results follow from the same measurements. The coating's identity on the crystal is also not shown here.

## 2. What the paper establishes

- A layer is clearly visible on SiO2 and a boundary region on λ-Ga after 8 min (C-01, C-02 in narrowed form).
- All coated crystals remain single crystals that refine in P-1 (D-01); the ac-coated cells stay within 0.08% of pristine (D-02); the table's volumes are self-consistent (D-03); the (001) position is stable (D-06).
- On the refined structures, calculated bands differ most for the 4-min ab model and keep the same topology (E-02, E-03, E-05, E-06, D-07).
- Film reflectivity on SiO2 changes with deposition time (B-04, B-08); the negative 30-s conductivity is openly set aside (B-07).
- The paper itself states that the layer's stoichiometry, the depth of the modification and the mechanism are undetermined.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: One refinement per condition cannot establish a deposition-induced, face-dependent response (D-04, F-01, F-02, F-03)

Table I gives one crystal refinement per condition. The headline pattern is carried mainly by the 4-min ab entry (V = 1802.8(8) Å^3, +0.94%), with 8-min ab (+0.43%) second. The 4-min ab refinement also has uncertainties about eight times those of the pristine one. No crystal was refined before and after coating, no sham deposition was made, and crystal-to-crystal scatter is not reported. A rough estimate of strain from film stress (σf = 0.1-1 GPa, film 0.11 μm, organic modulus about 15 GPa, crystal 20-100 μm thick, all assumed) gives 10^-5 to 4 x 10^-4, against 5 x 10^-3 seen in a. It scales linearly with stress and film thickness and inversely with crystal thickness; a crystal only about 1 μm thick would remove the discrepancy, and the paper gives no thickness. Heating, surface reaction, damage or an unrepresentative crystal remain open. The ab crystals at both 4 and 8 min are larger than any ac one, but they are different doses, not replicates, and no scatter among uncoated crystals is given to judge them against. The "intermediate regime" rests on three times with one crystal each and on a thickness from an unpublished manuscript. What would resolve it: the same crystals refined before and after coating, replicates, and sham depositions.

#### I-2: The deposit on λ-Ga is not identified, and no TI/superconductor property is measured (A-01, C-01, C-03)

On SiO2 the FIB image shows a bright band. On λ-Ga it shows only a faint wavy band darker than both neighbours, which could be a gap, a damaged surface or a thin deposit. The composition evidence is in Ref. [11], which could not be obtained. The paper does say the stoichiometry is undetermined (Sec. 3.2), but its title and abstract still name a Bi2Se3 layer and a TI/superconductor bilayer. No phase identification, ARPES, transport or magnetization of the coated crystal is given, so "topological insulator/superconductor bilayer" describes an intended structure. What would resolve it: an EDS line scan and phase identification on a coated crystal, and magnetization or transport after coating.

![FIB contrast on the two substrates](figures/fig2_contrast.png)

*What to look at: bright layer on SiO2 (left) against a dark band on λ-Ga (right; the short yellow bar at the right edge of the left panel is part of the embedded image). From Fig. 2 of Santana et al., arXiv:2611.33869v1; enlarged crops of the embedded images, side by side.*

## 4. Minor and cosmetic points

- A-04: In Table I's axes a = 6.61 Å is the needle axis, so BETS stacking is along b, not a. In the usual literature cell, a is the stacking axis, c the needle and b the interlayer direction [C-001, C-002]. The paper's ab face is therefore the conducting plane and its ac face a side face. State this; readers used to the literature's "conducting ac plane" will otherwise invert the result.
- B-02: Fig. 1(a) labels the broad 3000-5000 cm^-1 maximum E ⊥ ab. For E ∥ ab, the polarization the text names, there is only a broad minimum.
- B-06: 1163 and 3526 cm^-1 lie in or near broad noisy tops but are not maxima of the plotted curves (read from the vector graphics), and "P1" is undefined.

![Fig. 1(c) with the two quoted positions marked](figures/fig1c_marked.png)

*What to look at: the dashed lines (added) at 1163 and 3526 cm^-1 against the 5-min and 2-min curves. From Fig. 1(c) of Santana et al., arXiv:2611.33869v1; cropped, lines added.*

- B-05: σ1 comes from a half-space Kramers-Kronig transform of film-on-substrate reflectance with shared extrapolations; it is an effective conductivity, not the film's [C-004]. The part below 800 cm^-1 is extrapolation.
- E-04: The DOS has zeros inside continuous bands, a sign of an unconverged k sum; its peak heights near EF should not be compared.
- E-01: The Fig. 5 cell setting is not stated, and it appears not to be Table I's (large dispersion along both Γ-X and Γ-Z).
- E-07: The calculation uses the measured structures, so the coincidence at 4 min is by construction.
- B-03: Ref. [10] reports transfer integrals, not a dimer charge excitation; 2tA ≈ 3.8 x 10^3 cm^-1 is consistent with the feature.
- C-02: "Distinct layer on both substrates" holds clearly only on SiO2.
- C-04: The 110 nm thickness cannot be checked (Ref. [11]).
- A-02: Ref. [7]'s title concerns strain tuning; its text could not be opened. The statement itself is established for Bi2Se3 on NbSe2 [C-003].
- Ref. [4]: the printed author list from the fourth name on does not match the record (Wang, Ding, Fedorov, Yao, Li, ... Zhou) [C-008].
- No data statement, CIFs, R factors, X-ray wavelength or crystal thickness.

## 6. References

[8] and [9] support their use (abstract and preprint). [10] supports stacking and dimers in its own axis setting but reports no charge excitation. [7] could not be read. [11] is unavailable and carries thickness, deposition conditions and composition. [4] has a wrong author list. The other records match.

## 7. Methods

SC-XRD: consistent table, common space group and temperature; no replicates, controls or validation data [C-009]. Deposition: identity and thickness of the deposit on crystals not shown here. Optics: raw reflectivity shown and limits partly disclosed; KK analysis not suited to films [C-004]. DFT: parameters stated; DOS unconverged and cell setting unstated. No data availability statement.

## 8. What would settle the open questions

1. Refine the same crystals before and after coating, several per face and time, with sham depositions. (Resolves I-1.)
2. EDS line scan and phase identification of the layer on a coated 4-min crystal; magnetization or transport after coating. (Resolves I-2.) Items 1 and 2 are the smallest set; there are no Critical findings.
3. Release the CIFs, R factors, crystal dimensions and Ref. [11].
4. Dense-mesh DOS and a coordinate-uncertainty test of the bands.
5. Layered-model optical fit with measured thicknesses; state polarization geometry and axis mapping.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: TI/SC bilayer | established in part |
| C-01: Layer and interface by FIB | established in part |
| D-01: Crystal remains intact | established |
| D-02: ac plane near pristine | established |
| D-04: Orientation-dependent response | established in part |
| E-05: Electronic modification largest | established |
| F-02: Pronounced anisotropy established | established in part |
| F-03: Intermediate regime maximum | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | TI/SC bilayer | 2 | Partially Supported | Major | High |
| A-02 | Proximity on inorganic superconductors | 1 | Supported | none | Medium |
| A-03 | Molecular interfaces unexplored | 1 | Supported | none | Low |
| A-04 | BETS stacking direction | 1 | Contradicted | Minor | High |
| A-05 | Gap anisotropy and FFLO | 1 | Supported | none | Medium |
| A-06 | Orientation as a degree of freedom | 1 | Supported | none | Low |
| B-01 | Polarization dependence | 1 | Supported | none | High |
| B-02 | Broad feature polarization | 1 | Partially Supported | Minor | Medium |
| B-03 | Dimer excitation in Ref. 10 | 1 | Partially Supported | Minor | High |
| B-04 | Reflectivity changes with time | 1 | Supported | none | High |
| B-05 | KK conductivity of the films | 2 | Unsupported | Minor | High |
| B-06 | P1 peak positions | 1 | Partially Supported | Minor | Medium |
| B-07 | 30-s spectrum excluded | 1 | Supported | none | High |
| B-08 | Film response evolves | 1 | Supported | none | Medium |
| C-01 | Layer and interface by FIB | 2 | Partially Supported | Major | Medium |
| C-02 | Layer on SiO2 | 1 | Partially Supported | Minor | High |
| C-03 | Composition from EPMA/EDS | 2 | Cannot Evaluate | Major | High |
| C-04 | 110-nm regime | 2 | Cannot Evaluate | Minor | High |
| D-01 | Crystal remains intact | 1 | Supported | none | High |
| D-02 | ac plane near pristine | 1 | Supported | none | Medium |
| D-03 | ab volumes | 2 | Supported | none | Medium |
| D-04 | Orientation-dependent response | 2 | Partially Supported | Major | Medium |
| D-05 | Reflection count | 1 | Supported | none | High |
| D-06 | (001) reference stable | 1 | Supported | none | High |
| D-07 | Simulated pXRD trend | 1 | Supported | none | High |
| E-01 | DFT reflects measured changes | 1 | Partially Supported | Minor | Medium |
| E-02 | Four bands, two crossing | 1 | Supported | none | High |
| E-03 | Bands differ most at 4 min | 2 | Supported | none | High |
| E-04 | DOS differs most at 4 min | 2 | Unsupported | Minor | High |
| E-05 | Electronic modification largest | 2 | Supported | none | Medium |
| E-06 | Frontier bands intact | 1 | Supported | none | High |
| E-07 | Coincidence links | 1 | Partially Supported | Minor | High |
| F-01 | Caused by deposition | 2 | Unsupported | Major | Medium |
| F-02 | Pronounced anisotropy established | 2 | Partially Supported | Major | Medium |
| F-03 | Intermediate regime maximum | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | C. Mielke, J. Singleton et al., Superconducting properties and Fermi-surface topology of the quasi-two-dimensional organic superconductor λ-(BETS)2GaCl4, J. Phys.: Condens. Matter 13, 8325 (2001) | full_text | confirmed |
| C-002 | H. Aizawa, T. Koretsune, K. Kuroki, H. Seo, Electronic Structure Calculation and Superconductivity in λ-(BETS)2GaCl4, J. Phys. Soc. Jpn. 87, 093701 (2018) | full_text | confirmed |
| C-003 | M.-X. Wang et al., The coexistence of superconductivity and topological order in the Bi2Se3 thin films, Science 336, 52 (2012) | abstract | confirmed |
| C-004 | A. B. Kuzmenko, Kramers-Kronig constrained variational analysis of optical spectra, Rev. Sci. Instrum. 76, 083108 (2005) | full_text | confirmed |
| C-005 | Y. Liu et al., Tuning Dirac states by strain in the topological insulator Bi2Se3, Nat. Phys. 10, 294 (2014) [Ref. 7] | metadata | unverified |
| C-006 | D. P. Sari et al., Distorted superconducting nodal line on a single Fermi surface in the anisotropic organic superconductor λ-(BETS)2GaCl4, Phys. Rev. B 104, 224506 (2021) [Ref. 8] | abstract | confirmed |
| C-007 | S. Imajo et al., Thermodynamic evidence for the formation of a Fulde-Ferrell-Larkin-Ovchinnikov phase in the organic superconductor λ-(BETS)2GaCl4, Phys. Rev. B 103, L220501 (2021) [Ref. 9] | full_text | confirmed |
| C-008 | E. Wang et al., Fully gapped topological surface states in Bi2Se3 films induced by a d-wave high-temperature superconductor, Nat. Phys. 9, 621 (2013) [Ref. 4] | full_text | confirmed |
| C-009 | A. L. Spek, Structure validation in chemical crystallography, Acta Cryst. D65, 148 (2009) | abstract | confirmed |

## Appendix C: Limits of this review

- Ref. [11] (thickness, deposition, composition) was not available.
- Ref. [7] was reached only as a bibliographic record.
- [C-001], [C-002], [C-004], [C-007] and [C-008] were read as preprints; [C-003], [C-006] and [C-009] only as abstracts.
- No raw diffraction data or CIFs; refinements and calculations were not reproduced.
- The strain estimate uses assumed stress, modulus and crystal thickness.
- Two checklist items (FIB composition, DOS convergence) are unverified judgement; the DOS finding rests on the paper's own figure.
