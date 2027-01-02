# Review of "Extended Ligand π-Conjugation Enables Strong Interlayer Electronic Coupling in Two-Dimensional Metal–Organic Frameworks"

| | |
|---|---|
| Paper | arXiv:2612.14352v1 |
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

The paper reports crystals of Cu2TBA, a layered conductive metal–organic framework built from an eight-hydroxyl extended arene, with room-temperature conductivity along the rods of up to 295 S/cm, a weak metallic-like temperature dependence above 266 K, and computed metallic bands dispersing along the stacking direction. The structure and microscopy are consistent, and many devices are reported at about 100–300 S/cm. The central reading, that extending ligand conjugation is shown to be a design strategy for interlayer transport, is not established: no matched framework is measured, one of the two computed dimer transfer integrals falls on extension, and the paper's own ref. 28 reports what appears to be the same framework (0.10 S/cm as a pellet, computed and measured semiconducting) without the paper saying so. The geometry behind the headline conductivity is not in the material available, and "highest reported for 2D c-MOFs" does not hold as written.

**In plain language.** The authors made a new batch of crystals of a layered, metal-containing organic material that conducts electricity well for its kind. The measurements are promising, but the information needed to check the headline number was not available. The paper has not shown that the larger organic building block is the reason it conducts well, and a related layered material of a different kind had already been reported with a higher conductivity.

## 2. What the paper establishes

- A CuO4-linked rhombic layered net with about 1.6 nm pores, 3.29 Å layer spacing and slipped stacking (C-01, C-02), consistent with fringes, line profiles and flake diffraction (C-03, C-04, C-05) and with an independent earlier structure.
- Flake overlaps with several twist angles and moiré contrast (C-06).
- Ohmic two- and four-probe I–V that coincide for the device shown (E-01); σ(T) with a maximum near 266 K in one device (E-04) and an activated branch of about 25 meV (E-07).
- In the calculation as run, bands cross the Fermi level, disperse along Γ–Z and are mostly C and O derived (D-01, D-03).
- Cross-plane values above those of the layered materials compared (E-10, A-03), and support for efficient interlayer delocalization given the current direction (F-02).
- Methods done well: single-crystal rather than only pellet transport, about 66 devices in seven batches all plotted, and several independent structural probes.

## 3. Main problems

### 3.1 Critical

No finding was rated Critical.

### 3.2 Major

#### I-1: The design strategy is not isolated or established (B-03, F-01, F-03)

Only one framework is made and measured. Cu–HHTP appears only as an isolated ligand and dimer, or as literature points with different topology and stoichiometry. Fig. 1a gives hole transfer integrals of 39 → 169 meV but electron integrals of 65 → 44 meV, while the text says only "substantially larger". Ref. 28 reports the same ligand and framework, with 0.10 S/cm on pellets [C-001], so, if both values are right, preparation and measurement geometry change the conductivity by about three orders of magnitude. The paper cites that work only for conductivities being typically below 1 S/cm. The authors could reply that holes are the relevant carriers, which the paper does not say. **Resolve with:** Cu–HHTP crystals on the same device protocol, identical band-width calculations for both, dimer integrals at crystal geometries, and an explicit comparison with ref. 28.

#### I-2: Metallic character is weaker than stated (D-02, E-05)

The computed metallicity has no stated functional or magnetic order, and an HSE06 calculation on the same framework found an indirect gap of about 0.45–0.61 eV, with an optical gap near 0.5 eV [C-001]. The experimental support is a 4 % fall in σ between 266 and 300 K in one trace from one device. Solvent loss, doping drift, contact or strain changes are not excluded in the main text; unsupplied Figs. S18–S20 may hold further traces. **Resolve with:** hybrid or +U calculations over magnetic orders; cycled σ(T) on several devices in vacuum to above 300 K.

#### I-3: The headline conductivity and its direction cannot be checked (E-02, E-03)

295 S/cm is the maximum of about 66 devices (105–295, median about 185 S/cm, read from Fig. 4c). The conversion from resistance needs channel length and cross-section, which the main text does not give; the Supporting Information was not available. That current runs along the stacking axis rests, in the main text, on the rod habit, a schematic and a statement about the rods' stacking order. This is a limit of what could be checked, not an error found; the SI may settle it. **Resolve with:** per-device dimensions with uncertainties (AFM or SEM) and indexed diffraction showing the rod axis is c.

#### I-4: "Highest reported for 2D c-MOFs" (E-09)

Cu3BHT single crystals were reported in 2024 at about 10^3 S/cm along [001] at 300 K [C-002], and Cu3(BHT) films at 1580–2500 S/cm, noted in the paper's ref. 22 [C-003, C-008]. Cu3BHT is non-porous and bonded covalently between layers, so it falls outside "van der Waals" c-MOFs; the sentence should say that it is restricted to that class. The abstract calls 2D c-MOFs van der Waals materials, and the authors may argue that this already restricts it. The finding stays Major because that phrase describes the class without stating a restriction, and ref. 28 itself quotes up to 10^3 S/cm for 2D c-MOFs [C-001]; experts may weigh this differently.

## 4. Minor and cosmetic points

- A-04: ligand extension for stacking interactions is not new, including for this ligand.
- B-02: dimer binding energies are only in Table S1, not available.
- C-07: moiré angles arose by chance; no control of them is shown.
- D-04: the spin-asymmetry origin is suggested without analysis.
- E-06: the stacking-change explanation of the crossover has no structural data.
- E-08: batch reproducibility of order of magnitude does not show the value is intrinsic.
- Wording: "in good consistent with" (p. 3), "a 2D c-MOFs" (p. 2); Fig. 2 caption says cryo-EM where the text says HRTEM; Fig. 1a levels carry no units.

## 6. References

Refs 28, 22, 29 and 31 support the sentences they are cited for (29 from its abstract; 31, although about proton conduction, does report a much lower out-of-plane electronic conductivity). Ref. 23 could not be read beyond its abstract. All 36 records were looked up; 35 matched and ref. 35 resolved to a preprint record. Ref. 34 has a published correction (doi:10.1039/d2cs90005j); no claim leans on it. Relevant uncited work: Cu3BHT single crystals [C-002].

## 7. Methods

Structure determination and imaging are consistent across techniques. Transport has good elements (two/four-probe, many devices) but lacks dimensions, atmosphere and uncertainties in the main text; σ(T) is a single trace. DFT settings are not stated in the main text. There is no matched control for the design claim.

## 8. What would settle the open questions

No finding is Critical. Most decisive first:

1. Per-device dimensions and uncertainties, and the rod axis by diffraction (E-02, E-03).
2. Matched Cu–HHTP crystals and calculations, and a comparison with ref. 28 explaining the 0.10 versus 10^2 S/cm difference (F-01, F-03).
3. Cycled σ(T) on several devices in vacuum (E-05).
4. Functional and magnetic-order sensitivity of the bands (D-02).
5. A restricted, sourced ranking statement (E-09).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| F-01: extension enhances coupling and out-of-plane transport | established in part |
| D-02: DFT shows a metallic structure | established in part |
| E-05: intrinsic metallic-like transport above 266 K | established in part |
| E-02: up to 295 S/cm | cannot be evaluated without the SI |
| E-03: the measurement is along the stacking direction | cannot be evaluated without the SI |
| E-09: highest reported for 2D c-MOFs | established in part |
| E-10: exceeds most 2D materials | established, assuming the current is along the stacking axis (E-03) |
| F-03: a molecular design strategy is established | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Why vertical transport matters | 1 | Supported |  | Medium |
| A-02 | Typical 2D c-MOF conductivity | 1 | Supported |  | Medium |
| A-03 | Out-of-plane values of other 2D materials | 1 | Supported |  | Medium |
| A-04 | Design strategies poorly explored | 2 | Partially Supported | Minor | Medium |
| B-01 | Smaller ligand gap | 1 | Supported |  | Medium |
| B-02 | Stronger dimer binding | 1 | Cannot Evaluate | Minor | High |
| B-03 | Larger transfer integral | 2 | Partially Supported | Major | High |
| C-01 | Framework topology | 2 | Supported |  | Medium |
| C-02 | Stacking geometry | 2 | Supported |  | Medium |
| C-03 | Layer fringes in a rod | 1 | Supported |  | Medium |
| C-04 | Cu–Cu periodicity | 1 | Supported |  | High |
| C-05 | In-plane lattice of flakes | 1 | Supported |  | Medium |
| C-06 | Twisted flake overlaps | 1 | Supported |  | Medium |
| C-07 | Route to moiré control | 2 | Partially Supported | Minor | Medium |
| D-01 | Bands cross E_F and disperse along Γ–Z | 2 | Supported |  | Medium |
| D-02 | Metallic electronic structure | 2 | Partially Supported | Major | Medium |
| D-03 | Ligand character at E_F | 1 | Supported |  | Medium |
| D-04 | Origin of spin asymmetry | 1 | Unsupported | Minor | Low |
| E-01 | Contact resistance | 1 | Supported |  | Medium |
| E-02 | Room-temperature value of up to 295 S/cm | 3 | Cannot Evaluate | Major | Medium |
| E-03 | Transport is along the stacking direction | 2 | Cannot Evaluate | Major | Medium |
| E-04 | Crossover in temperature | 2 | Supported |  | Medium |
| E-05 | Intrinsic metallic behaviour | 3 | Partially Supported | Major | Medium |
| E-06 | Stacking change explains crossover | 2 | Unsupported | Minor | Medium |
| E-07 | Activated regime | 1 | Supported |  | Medium |
| E-08 | Reproducible and intrinsic | 2 | Partially Supported | Minor | Medium |
| E-09 | Highest reported for 2D c-MOFs | 3 | Partially Supported | Major | Medium |
| E-10 | Above most 2D materials | 2 | Supported |  | Medium |
| F-01 | Design effect on coupling and transport | 3 | Partially Supported | Major | High |
| F-02 | Compelling evidence for delocalization | 2 | Supported |  | Medium |
| F-03 | A design strategy is established | 3 | Partially Supported | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Sporrer L, Zhou G, Wang M, et al., Near IR Bandgap Semiconducting 2D Conjugated Metal-Organic Framework with Rhombic Lattice and High Mobility, Angew. Chem. Int. Ed. 62, e202300186 (2023) | full_text | confirmed |
| C-002 | Pan Z, Huang X, Fan Y, et al., Synthesis and structure of a non-van-der-Waals two-dimensional coordination polymer with superconductivity, Nat. Commun. 15, 9342 (2024) | full_text | confirmed |
| C-003 | Xie LS, Skorupskii G, Dincă M, Electrically Conductive Metal-Organic Frameworks, Chem. Rev. 120, 8536 (2020) | full_text | confirmed |
| C-004 | Day RW, Bediako DK, Rezaee M, et al., Single Crystals of Electrically Conductive Two-Dimensional Metal-Organic Frameworks, ACS Cent. Sci. 5, 1959 (2019) | full_text | confirmed |
| C-005 | Vijayan G, Uzhansky M, Koren E, Spreading resistance and conductance anisotropy in multilayer MoS2, Appl. Phys. Lett. 124, 133101 (2024) | abstract | confirmed |
| C-006 | Takegami K, Hatakeyama K, Tsugawa T, et al., Intrinsic Proton Conduction in Metallic Ti3C2Tx MXene Membranes Revealed by Direct-Current Decoupling, J. Am. Chem. Soc. 148, 33474 (2026) | full_text | confirmed |
| C-007 | Dou JH, Arguilla MQ, Luo Y, et al., Atomically precise single-crystal structures of electrically conducting 2D metal-organic frameworks, Nat. Mater. 20, 222 (2021) | abstract | unverified |
| C-008 | Huang X, Sheng P, Tu Z, et al., A two-dimensional π-d conjugated coordination polymer with extremely high electrical conductivity and ambipolar transport behaviour, Nat. Commun. 6, 7408 (2015) | full_text | confirmed |
| C-009 | Yang M, Zhang Y, Zhu R, et al., Two-Dimensional Conjugated Metal-Organic Frameworks with a Ring-in-Ring Topology and High Electrical Conductance, Angew. Chem. Int. Ed. 63, e202405333 (2024) | abstract | confirmed |

## Appendix C: Limits of this review

- The Supporting Information (all figures S, Tables S1 and S3, procedures) was not available; no arXiv ancillary files and no published version were found. CCDC 2608988 was not retrieved.
- Ref. 28 was read as its arXiv version (2405.17899v1); that the two frameworks are the same rests on this review's comparison of the drawn ligand, net and structural parameters.
- Ref. 23 (C-007) was read only as an abstract; ref. 29 only as an abstract. Refs 1–21, 24–27, 30, 32–36 were not opened beyond records or abstracts.
- Values read from plots carry reading uncertainty (about ±1 S/cm in Fig. 4b, ±3 S/cm in Fig. 4c; point count approximate).
- The class "van der Waals-stacked c-MOF single crystals" was not surveyed exhaustively.
