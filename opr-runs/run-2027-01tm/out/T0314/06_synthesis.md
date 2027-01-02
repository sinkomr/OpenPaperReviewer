# Review of "Topological Semimetal Transport Modulated by Interstitial Fe in Ba(Fe1-xCox)2+δAs2 Superconductors"

| | |
|---|---|
| Paper | arXiv:2601.15875v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | claude-sonnet-5-6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that MBE films of Ba(Fe,Co)2As2 with excess Fe have extremely low resistivity (27 nΩ·cm at 19 K), resistance ratios of several hundred, and large quasi-linear magnetoresistance (1206% at 56 T in plane), and attributes this to transport by topological Dirac semimetal states. The measured curves are clear and the structural change with excess Fe is visible. The attribution is not established. The main reason: every film sits on SrTiO3 annealed at about 1200 °C, a material that can become a thick, high-mobility conductor, and no measurement excludes that. Taken as film properties, the numbers imply a mean free path of order micrometres in a 13 nm film. Separately, the two-carrier fit comes from a film whose resistivity is not shown.

**In plain language.** Very thin crystal films were made with extra iron, and the samples conducted electricity extremely well and responded strongly to magnetic fields. The authors explain this by unusual "topological" electrons in the film. The supporting wafer under the film might instead be carrying the current, and the paper does not test this. Until it does, the explanation should be treated as a hypothesis.

## 2. What the paper establishes

- Reducing the Ba flux changes the structure: the c axis expands and STEM shows unevenly occupied extra sites in the As layers (A-01 to A-03).
- The measured samples show superconducting transitions (B-07). Samples with δ of 0 or 0.2 behave like bulk crystals (B-08), and control films show little magnetoresistance above Tc (C-06).
- The samples made with excess Fe show magnetoresistance below about 110 K that becomes quasi-linear and does not saturate (C-01, C-02), largest with field in plane, reaching about 1200% at 56 T (C-03), with longitudinal and transverse in-plane values comparable (C-04). These are properties of the film-plus-substrate sample.
- Hall and Kohler data show more than one conducting channel or carrier type (D-01); the two-carrier fit needs both electrons and holes, with fitted densities that vary weakly with temperature (D-04).
- In DFT with an explicit interstitial, stripe antiferromagnetic order stays lowest (E-06). Type-II semimetals elsewhere can show positive longitudinal magnetoresistance (E-10).
- Methods done well: ±H symmetrization is stated, the angle series is systematic, and high-field data are shown for more than one film.

## 3. Main problems

### 3.1 Critical

#### I-1: The current may not be in the film (B-06, B-02, C-08, D-03)

The films are 13.2 nm thick, on SrTiO3 annealed near 1200 °C and then held at about 500 °C under As (p. 19). The substrate is described as insulating; no measurement after growth is reported. A grown film can leave SrTiO3 conducting in three dimensions, with mobility near 10^4 cm²/Vs, over hundreds of micrometres [C-002], and reduced SrTiO3 also shows T² resistivity [C-003]. Those results are for other growth conditions, so this is a possibility to exclude, not a demonstrated fault.

Estimates (reviewer calculations):

- 27 nΩ·cm in 13.2 nm is a sheet resistance of 0.020 Ω. Over an assumed 0.5 mm substrate this is a bulk resistivity of 1.0×10^-3 Ω·cm, which 10^18 cm^-3 carriers at 6000 cm²/Vs would give. The substrate thickness is not stated; the result scales with it.
- As a film property it needs μ of about 10 m²/Vs and a mean free path of about 24 μm, using a borrowed density of 2.4×10^21 cm^-3. Even the fitted mobility of 0.5 m²/Vs gives 1.3 μm, a hundred film thicknesses.
- ρ(300 K) differs by about a factor of ten (3.4 to about 30 μΩ·cm) among three films of nearly equal δ, all far below the δ = 0 film (217 μΩ·cm).

Points against: the δ = 0 and BaFe2As2 films do not show the effect, and in [C-002] annealing alone did not make the substrate conduct. Films with more Fe are grown with less Ba, which may change the substrate history; that is a hypothesis. If the substrate carries current, the fitted densities and mobilities, the "nonclassical" in-plane magnetoresistance and the film resistivities change meaning. **What would resolve it:** measure a δ = 0.5 sample after removing the film; grow the same recipe on a substrate that does not reduce easily; vary film thickness. If the low resistance and magnetoresistance vanish with the film removed and survive on another substrate, the concern is answered.

#### I-2: The Dirac-semimetal attribution is not shown (E-03, F-01, F-02)

The attribution is reached by excluding two mechanisms. No measurement specific to Dirac states is made on these films (no quantum oscillations, Berry phase or spectroscopy), substrate conduction is not considered, and one exclusion does not hold (I-3). The cited TDS evidence is for other compounds [C-006, C-007]. The platform claim for topological superconductivity therefore has no demonstrated TDS component, although superconductivity itself is shown. **What would resolve it:** I-1 first, then quantum oscillations or spectroscopy that locate a Dirac pocket in the doped film.

### 3.2 Major

#### I-3: The supporting arguments do not carry the mechanism (E-02, E-05, E-08, E-09)

- The Parish-Littlewood model is said to require linear MR down to very low field; its authors give quadratic behaviour below a field near 1/μ [C-001], about 2 T here, near the observed 1.5 T crossover. Their network is two-dimensional and transverse only. The weaker in-plane MR expected for a confined film is a fair point, but it assumes the current is in the film; ref. [60] is an observation in bulk black phosphorus [C-015]. The negative longitudinal MR cited is a result for Cd3As2 films [C-005].
- The calculated TDS point stays about 0.10 eV above E_F (Fig. S9b). Its lower branches may cross E_F, which allows a contribution but does not show that Dirac states carry the current.
- Topological protection in one pocket of a multiband metal is not shown to explain an extraordinary conductivity.
- Coexisting electrons and holes do not imply type-II Dirac cones; ordinary multiband metals have both.

#### I-4: The dependence on Fe content is not shown (B-01)

Only three of about twenty stars in Fig. 2(c) carry a δ, and films of δ = 0.50-0.52 differ in RRR by more than a factor of two. Low- and high-δ films differ; the "tunability" in the abstract needs the full table of δ against RRR.

## 4. Minor and cosmetic points

- B-04: the extrapolated RRR is about 2×10^4 from the paper's own numbers, not 10^5.
- B-03: T² fit range and uncertainty of the 1.2 nΩ·cm intercept are missing.
- B-05: "all well-known superconductors" rests on a selected comparison set.
- C-05: Fig. S4(b) rotates c to b, which is transverse; it does not show longitudinal suppression.
- D-02: electrons outnumber holes by 3.5 to 6, so "comparable" holds only as an order of magnitude; coexistence of both carriers stands.
- D-05: the two-band values at 30 K give 0.57 μΩ·cm, against about 0.13 (#2), 0.06 (#1) and 0.016 μΩ·cm (#3) in the δ ≈ 0.5 films plotted. The fitted film has about 13% MR at 1.5 T (Fig. S7), against about 3% for #2, so it is another specimen whose ρ(T) should be shown. The consistency holds in order of magnitude only.
- E-01: the quantum-limit argument should rest on carrier density, not on the magnetic length at 1.5 T.
- E-04: the band shifts come from jellium doping with an unstated electron number.
- E-07: ref. [20] gives ordering temperatures of underdoped crystals (108 K at x = 0.043), not a 110 K fluctuation onset at optimal doping [C-004].
- A-04: unchanged Co substitution is asserted without composition data. F-03: no earlier sample is shown to contain interstitial Fe.
- C-07: the novelty of longitudinal MR was not evaluated.
- Eq. (4) (p. 20) has the two mobilities exchanged in its first term; it should be (np μp² − ne μe²). The fits appear to use the correct form.
- Fig. S6: the abscissa values appear smaller than μ0H/ρ(0) in the stated units by a factor near 60 (55 T / 0.08 μΩ·cm is about 690, plotted as 11). Collapse or non-collapse is unaffected.
- p. 5 refers to half a thickness of 6.6 nm; Fig. 1 labels "planar" Fe while the text says "planner"/"planer"; the Fig. 3(d) caption reads "titled form"; Methods writes Ba(Fe1-xCox)2+As2.

## 6. References

Read as arXiv versions: [9] and [61] support the existence of TDS states in other or stoichiometric iron superconductors; [17], [66] support their use; [55], [67], [57], [59], [21] support it in part; [20] does not support the 110 K statement; [60], opened in verification, reports an observation rather than a prediction of the model. The record check found no retraction or correction notice among the identified references. The Fig. 2(c) sources [31]-[49] were not checked. Relevant uncited work on SrTiO3 substrate conduction: [C-002].

## 7. Methods

The substrate is not controlled (Topic 1). Geometry, thickness, fit ranges and uncertainties are missing (Topic 2). The field-geometry study is systematic but lacks contact details and an H∥I parent control (Topic 3). The two-band fit has no errors and an unidentified sample (Topic 4). Compositions are nominal (Topic 5). DFT is a rigid-band illustration (Topic 6). There is no data statement (Topic 7).

## 8. What would settle the open questions

1. Transport on the substrate after removing the film from a δ = 0.5 sample. (Smallest set, with item 2, for the Critical findings.)
2. The same film recipe on a non-reducible substrate, and a thickness series.
3. Quantum oscillations with angle dependence, or ARPES, on a doped film.
4. ρ(T) of the film used for the two-band fit, with fit errors.
5. A table of δ (measured), thickness, geometry and resistivities for all films.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: RRR tracks Fe content | established in part |
| B-06: ultralow resistivity intrinsic to films | not established |
| B-07: superconductivity persists | established |
| C-01: MR below 110 K | established |
| C-02: linear unsaturated MR | established |
| C-03: in-plane MR 1206% | established |
| C-04: longitudinal comparable to transverse | established |
| D-03: high mobilities | established in part |
| E-03: TDS origin | not established |
| F-01: compelling evidence for TDS transport | not established |
| F-02: TDS-superconductivity platform | not established |

"Established" for C-01 to C-04 refers to the measured samples; whether the current is in the film is B-06.

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Fe incorporation route | 1 | Supported | — | Medium |
| A-02 | c-axis expansion | 1 | Supported | — | High |
| A-03 | Inhomogeneous interstitial sites | 2 | Supported | — | Medium |
| A-04 | Co level unchanged | 1 | Unsupported | Minor | Medium |
| B-01 | RRR tracks Fe content | 2 | Partially Supported | Major | Medium |
| B-02 | RRR 776 and 27 nΩ·cm | 3 | Partially Supported | Major | Medium |
| B-03 | T² law and residual value | 2 | Partially Supported | Minor | High |
| B-04 | Extrapolated RRR of 10^5 | 3 | Contradicted | Minor | High |
| B-05 | Lower than all known superconductors | 3 | Unsupported | Minor | Medium |
| B-06 | Intrinsic to the films | 3 | Unsupported | Critical | Medium |
| B-07 | Superconductivity persists | 1 | Supported | — | Medium |
| B-08 | Low-δ films match bulk | 1 | Supported | — | Medium |
| C-01 | MR onset below 110 K | 2 | Supported | — | High |
| C-02 | Linear unsaturated MR | 2 | Supported | — | High |
| C-03 | In-plane MR of 1206% | 3 | Supported | — | Medium |
| C-04 | Longitudinal comparable to transverse | 3 | Supported | — | Medium |
| C-05 | Parent film control | 1 | Unsupported | Minor | High |
| C-06 | No MR without interstitial Fe | 1 | Supported | — | Medium |
| C-07 | Longitudinal MR elusive | 2 | Cannot Evaluate | Minor | Low |
| C-08 | Nonclassical mechanism | 3 | Unsupported | Major | Medium |
| D-01 | Multicarrier transport | 1 | Supported | — | Medium |
| D-02 | Comparable densities | 2 | Partially Supported | Minor | High |
| D-03 | High mobilities | 2 | Partially Supported | Major | Medium |
| D-04 | Densities weakly temperature dependent | 1 | Supported | — | Medium |
| D-05 | Consistency with resistivity | 2 | Partially Supported | Minor | Medium |
| E-01 | Abrikosov model excluded | 2 | Partially Supported | Minor | Medium |
| E-02 | Parish-Littlewood excluded | 2 | Unsupported | Major | Medium |
| E-03 | TDS as the origin | 3 | Unsupported | Critical | Medium |
| E-04 | DFT band shift | 2 | Partially Supported | Minor | High |
| E-05 | TDS driven across E_F | 3 | Unsupported | Major | Medium |
| E-06 | Stripe AFM preserved | 2 | Supported | — | Medium |
| E-07 | 110 K matches AF fluctuations | 2 | Unsupported | Minor | Medium |
| E-08 | Protection explains low resistivity | 3 | Unsupported | Major | Medium |
| E-09 | Type-II Dirac fermions implied | 3 | Unsupported | Major | High |
| E-10 | Type-II can give positive LMR | 1 | Supported | — | High |
| F-01 | Compelling evidence for TDS transport | 3 | Unsupported | Critical | Medium |
| F-02 | TDS and superconductivity platform | 3 | Unsupported | Critical | Medium |
| F-03 | Explains scattered literature | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | M. M. Parish and P. B. Littlewood, Non-saturating magnetoresistance in heavily disordered semiconductors, Nature 426, 162 (2003) | full_text | confirmed |
| C-002 | G. Herranz et al., High mobility in LaAlO3/SrTiO3 heterostructures: origin, dimensionality, and perspectives, Phys. Rev. Lett. 98, 216803 (2007) | full_text | confirmed |
| C-003 | X. Lin, B. Fauqué, K. Behnia, Scalable T2 resistivity in a small single-component Fermi surface, Science 349, 945 (2015) | full_text | confirmed |
| C-004 | J. P. Peña et al., Magnetotransport properties in the magnetic phase of BaFe2-xTxAs2 (T = Co, Ni): a magnetic excitations approach, Phys. Rev. B 97, 104502 (2018) | full_text | confirmed |
| C-005 | T. Schumann et al., Negative magnetoresistance due to conductivity fluctuations in films of the topological semimetal Cd3As2, Phys. Rev. B 95, 241113 (2017) | full_text | confirmed |
| C-006 | P. Zhang et al., Multiple topological states in iron-based superconductors, Nat. Phys. 15, 41 (2019) | full_text | confirmed |
| C-007 | X. Ma et al., Correlation-corrected band topology and topological surface states in iron-based superconductors, Phys. Rev. B 106, 115114 (2022) | full_text | confirmed |
| C-008 | A. Flessa Savvidou et al., Anisotropic positive linear and sub-linear magnetoresistivity in the cubic type-II Dirac metal Pd3In7, npj Quantum Mater. 8, 68 (2023) | full_text | confirmed |
| C-009 | Sonika et al., Chiral anomaly and positive longitudinal magnetoresistance in the type-II Dirac semimetals AxPdTe2, Phys. Rev. B 108, 245141 (2023) | full_text | confirmed |
| C-010 | J. Hu, S. Y. Xu, N. Ni, Z. Q. Mao, Transport of topological semimetals, Annu. Rev. Mater. Res. 49, 207 (2019) | full_text | confirmed |
| C-011 | K. K. Huynh, Y. Tanabe, K. Tanigaki, Both electron and hole Dirac cone states in Ba(FeAs)2 confirmed by magnetoresistance, Phys. Rev. Lett. 106, 217004 (2011) | full_text | confirmed |
| C-012 | T. Morinari, E. Kaneshita, T. Tohyama, Topological and transport properties of Dirac fermions in an antiferromagnetic metallic phase of iron-based superconductors, Phys. Rev. Lett. 105, 037203 (2010) | full_text | confirmed |
| C-013 | M. Q. Ren et al., Full-gap superconductivity in BaAs/ferropnictide heterostructures, Phys. Rev. Lett. 134, 246203 (2025) | full_text | confirmed |
| C-014 | Q. J. Cheng et al., Atomic-scale imaging of electronic nematicity in ferropnictides, Commun. Mater. 6, 162 (2025) | full_text | confirmed |
| C-015 | Z. Hou et al., Large and anisotropic linear magnetoresistance in single crystals of black phosphorus arising from mobility fluctuations, Sci. Rep. 6, 23807 (2016) | full_text | confirmed |

## Appendix C: Limits of this review

- C-001 to C-014 were read as arXiv versions, not the published ones; C-015 was read as the PubMed Central full text.
- Every source this review relies on was opened. Many of the paper's own references were checked at record level only or not at all, including the Fig. 2(c) comparison sources [31]-[49], [25], [26], [51] and [58]; no finding rests on their content, and their support for the paper was not judged.
- No raw data, sample geometry or substrate thickness is available; substrate estimates assume 0.5 mm.
- Values read from plots carry reading uncertainties of a few percent.
- No search for a published version of the paper was made.
