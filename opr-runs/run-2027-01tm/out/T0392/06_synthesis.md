# Review of "Optical conductivity of layered topological semimetal TaNiTe5"

| | |
|---|---|
| Paper | arXiv:2511.11105 v2 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | claude-sonnet-5-6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary
The paper reports resistivity, Hall effect and polarized infrared reflectivity of TaNiTe5 along a and c, with DFT. It establishes that the material is an anisotropic metal along both axes, with a Drude response, one prominent phonon near 400 cm⁻¹, and an interband spectrum that band theory reproduces well. Two things do not hold as written. The conclusion that the electronic structure is three-dimensional is not demonstrated: nothing is measured along the stacking axis b, and the calculated Fermi surface shown has open warped sheets. And the statement that the optics agree with the resistivity fails quantitatively: with the paper's own fit parameters the c-axis resistivity comes out about four times below the measured one between 100 and 250 K. Several smaller errors (a phonon mode count, a proportionality, a coordination geometry, one citation used for the opposite of what its abstract reports) need correction.

**In plain language.** The authors shone infrared light on a layered metal and measured how it reflects and how it conducts electricity. The data clearly show a metal that conducts better in one direction than the other, and computer calculations reproduce much of the optical spectrum. The data do not show that electrons move freely in all three directions, because the third direction was not measured. Two of their own measurements of how easily current flows also disagree by a large factor.

## 2. What the paper establishes
- Metallic resistivity and reflectivity along a and c, ρ near linear in T above 50 K (E-01, B-01, C-01).
- The anisotropy and residual values of ρ as measured, and a positive RH at all temperatures (B-02, B-03, B-04).
- An anisotropic Drude metal with narrow response at low temperature and no flat nodal-line-like plateau in σ1 (C-08, E-04), with plasma frequencies of order 3×10⁴ and 2×10⁴ cm⁻¹ (C-04) and an anisotropy of 1/τ that shrinks on warming (C-07).
- A prominent sharp phonon near 396-400 cm⁻¹ (D-01).
- No apparent quasi-1D insulating response or sharp van Hove edge in σ1 along a or c (E-02). This does not test the b direction, and ref. [18], a one-dimensional semiconductor, gives only an example of what a 1D signature looks like [C-011].
- A DFT interband spectrum that matches peak positions and overall level (F-02), from a Fermi surface with sheets and pockets (F-01).
- In situ gold referencing (A-02), which is a good method for small cleaved crystals, and an open data deposit that made the checks below possible.
- The list of structures reported in earlier work (A-05).

## 3. Main problems

### 3.1 Critical
None.

### 3.2 Major

#### I-1: Optics and transport disagree (C-05)
Eq. (2) with ωp = 21 000 cm⁻¹ and ħ/τ = 44 meV gives ρc = 48 µΩ cm at 250 K; the measured value is 199 µΩ cm. The ratio is 1.7 at 10 K and about 4 from 100 to 250 K; along a it reaches about 2. The deposited c-axis σ1 near 60-80 cm⁻¹ is 3-4 times the dc conductivity at 100 and 250 K, which a Drude response cannot be. The data do not say which measurement is off; contact geometry, b-axis admixture, different crystals or reflectance referencing are candidates. An earlier study reports a c-axis resistivity less than half this one [C-001], which would narrow but not remove the gap. This bears on the scattering rates and on ρa/ρc, not on the metallic character.

*What would resolve it:* both measurements on the same crystal, a geometry-controlled ρc, and σ1(ω→0) plotted against 1/ρdc.

#### I-2: Dimensionality is concluded more firmly than it is shown (F-03, F-04, F-05)
Only a and c are probed, so the measurements cannot distinguish a 3D metal from a layered one. The a and c spectra show no apparent quasi-1D signature, and the calculation has 3D pockets and open orbits along b, but no test shows that the spectra would differ if the coupling along b were weak. The calculated "strongly warped 2D sheets" that the paper links to the chains along a are the usual mark of quasi-one-dimensional bands, so "neither in the calculation" goes too far. Published work on this compound is divided: 3D pockets from quantum oscillations [C-005]; quasi-1D character from three-axis resistivity with ρa:ρb:ρc ≈ 1:16:7 and from band dispersion [C-001, C-003]. The narrower statement that stands: TaNiTe5 is an anisotropic metal in the a-c plane, with no quasi-1D insulating response or clear van Hove edge, and a calculated band structure, partly three-dimensional, compatible with those spectra.

*What would resolve it:* b-axis transport or reflectivity, the calculated plasma-frequency tensor including b, and a calculation showing what the a-c spectra would look like with reduced coupling.

## 4. Minor and cosmetic points
- A-06: ref. [9] is cited for three-dimensional character; its title and abstract report quasi-one-dimensional character [C-004].
- D-03: the listed modes total 66; a primitive cell holds 42 (2 formula units of 7 atoms).
- D-04: no calculated frequency is given, and a B3u mode should not appear for E∥c. D-02: "much sharper" along a is not shown; it is much stronger.
- C-03: Hagen-Rubens gives σ1 ∝ ω/(1−R)², not 1/(1−R).
- A-04: Ta is described elsewhere as bicapped trigonal prismatic, not "strongly disordered square-pyramidal" [C-001, C-003].
- B-05, B-06: single-band n and its temperature dependence are not meaningful in a compensated multiband metal, and sit uneasily with a constant ωp.
- A-03, C-02: σ1 is negative in parts of the extrapolated range; data above 15 000 cm⁻¹ are appended, not measured at each temperature; ref. [12] is not an x-ray extrapolation method.
- C-06: 1/τ(T) is only compatible with linearity within the ±5 meV bars, whose origin is not given.
- E-03: the Zr silicide paper [C-012] does not report the stated spectral-weight transfer; ref. [21] was not opened.
- E-05, E-06: the multi-Drude fits and the parallel-band assignment are asserted, not shown.
- A-01: no characterization data. F-06: 300 K c-axis spectra and fit parameters are not deposited.

## 6. References
Refs. [3], [5], [6], [8] support the sentences they are cited in (read as preprints). Ref. [9] (abstract only) points the other way for A-06. Ref. [18] (published, open) gives one example of a 1D signature in a semiconductor, which supports the expectation only in part. Ref. [11] gives the x-ray extrapolation; ref. [12] does not. Ref. [20] supports flat σ1 but not the transfer. Refs. [15] and [21] could not be read.

## 7. Methods
Referencing by gold overcoating and the open deposit are sound. Gaps: no reflectance or geometry uncertainties; no dc cross-check of the Kramers-Kronig result; negative σ1 in the extrapolated range; no fit-parameter table; single-band Hall analysis; a DFT comparison with unstated Drude inputs and no decomposition; no b-axis data.

## 8. What would settle the open questions
No finding is Critical. In order of weight:
1. Transport and reflectivity on the same crystal, with geometry-controlled ρc and σ1(ω→0) against 1/ρdc.
2. b-axis transport or optics.
3. Calculated ωp tensor and an interlayer- or interchain-decoupled comparison.
4. Corrected factor-group analysis with calculated B1u and B3u frequencies and a polarization-angle scan.
5. Two-band Hall fits; tabulated Drude-Lorentz parameters; missing data files.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| E-01: metallic along a and c | established |
| E-02: no evidence of reduced dimensionality | established (in the a and c spectra only) |
| C-08: anisotropic, conventional, low scattering rates | established |
| D-01: single sharp phonon at 396 cm⁻¹ | established |
| F-02: calculations closely match the optics | established |
| F-03: confirm a 3D electronic structure | established in part |
| F-05: behaves as a 3D anisotropic semimetal | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | The crystals were characterized by powder X-ray diffraction (PXRD), en… | 1 | Unsupported | Minor | High |
| A-02 | This method allows us to have an almost perfect reference because it t… | 1 | Supported | none | Medium |
| A-03 | At energies above that, the reflectivity can be extrapolated from X-ra… | 1 | Partially Supported | Minor | High |
| A-04 | Nickel atoms are octahedrally coordinated, and tantalum atoms are in a… | 1 | Contradicted | Minor | Medium |
| A-05 | This material was reported to host a variety of complex electronic str… | 1 | Supported | none | Medium |
| A-06 | Further studies have indicated that TaNiTe5 may exhibit a three-dimens… | 1 | Contradicted | Minor | Medium |
| B-01 | It is metallic in character along both the a and c directions, with a… | 1 | Supported | none | High |
| B-02 | We observe a noticeable anisotropy: ρa/ρc ≈ 0.08 at 1.8 K and ρa/ρc ≈… | 2 | Supported | none | Medium |
| B-03 | The residual resistivity is much larger in the c-direction, and the te… | 1 | Supported | none | High |
| B-04 | The Hall coefficient RH does not change sign in the measured temperatu… | 1 | Supported | none | High |
| B-05 | Assuming a single band, RH = 1/ne, the number of carriers is of the or… | 2 | Partially Supported | Minor | Medium |
| B-06 | The measured RH(T) implies that n decreases at low temperatures, consi… | 2 | Unsupported | Minor | Medium |
| C-01 | Despite a large anisotropy in the reflectivity, the response is metall… | 1 | Supported | none | High |
| C-02 | up to 15 000 cm−1, above which the temperature dependence is insignifi… | 1 | Partially Supported | Minor | Medium |
| C-03 | Since σ1(ω) ∝ 1/[1−R(ω)], a small uncertainty in reflectance in this r… | 1 | Contradicted | Minor | High |
| C-04 | The plasma frequency calculated from the Drude-Lorentz fit is roughly… | 2 | Supported | none | Medium |
| C-05 | The results are therefore consistent with the resistivity data.… | 2 | Contradicted | Major | High |
| C-06 | The temperature dependence of the scattering rate seems to be linear,… | 2 | Partially Supported | Minor | Medium |
| C-07 | the anisotropy can be seen between a and c directions; however, it bec… | 2 | Supported | none | Medium |
| C-08 | Optical conductivity reveals an anisotropic but conventional metallic… | 2 | Supported | none | Medium |
| D-01 | a single sharp infrared-active phonon mode at 396 cm−1(49 meV)… | 1 | Supported | none | Medium |
| D-02 | in both directions, although much sharper when light was polarized par… | 1 | Partially Supported | Minor | Medium |
| D-03 | Γirr = 10Ag +10B1g +8B2g +8B3g +9B1u +10B2u +11B3u… | 1 | Contradicted | Minor | High |
| D-04 | A calculation using an empirical model normal coordinate analysis (for… | 2 | Unsupported | Minor | Medium |
| E-01 | infrared reflectivity and electronic transport measurements along the… | 1 | Supported | none | High |
| E-02 | There are no apparent traces of low dimensionality in σ1(ω) in a and c… | 2 | Supported | none | Medium |
| E-03 | In all of these nodal line semimetals, there is a fairly flat part in… | 1 | Partially Supported | Minor | Medium |
| E-04 | No similar behavior can be seen in TaNiTe5. Instead, a strong Drude co… | 1 | Supported | none | Medium |
| E-05 | while multiple Drude components were introduced into the fits, in each… | 2 | Unsupported | Minor | Medium |
| E-06 | Many of these bands are parallel, leading to an enhanced joint density… | 2 | Unsupported | Minor | Medium |
| F-01 | the calculated Fermi surface consists of strongly warped 2D sheets, an… | 2 | Supported | none | Medium |
| F-02 | Ab initio calculations closely match the experimental optical data… | 2 | Supported | none | Medium |
| F-03 | and confirm a three-dimensional electronic structure.… | 2 | Partially Supported | Major | Medium |
| F-04 | Neither in the calculation nor in the infrared measurements can one se… | 2 | Partially Supported | Major | Medium |
| F-05 | Our results demonstrate that TaNiTe5 behaves as a three-dimensional an… | 2 | Partially Supported | Major | Medium |
| F-06 | The data that support the findings of this article are openly availabl… | 1 | Partially Supported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Xu et al. (doi:10.1021/acs.jpclett.0c02382) | full_text | confirmed |
| C-002 | Liimatta and Ibers (doi:10.1016/0022-4596(89)90122-9) | metadata | unverified |
| C-003 | Li et al. (doi:10.1103/PhysRevLett.128.106802) | full_text | confirmed |
| C-004 | Ma et al. (doi:10.1088/1674-1056/aca203) | abstract | confirmed |
| C-005 | Chen et al. (doi:10.1103/PhysRevB.103.035105) | full_text | confirmed |
| C-006 | Hao et al. (doi:10.1103/PhysRevB.104.115158) | full_text | confirmed |
| C-007 | Huang et al. (doi:10.3390/sym15101882) | abstract | confirmed |
| C-008 | Ye et al. (doi:10.1063/5.0086414) | abstract | confirmed |
| C-009 | Kuzmenko (doi:10.1063/1.1979470) | full_text | confirmed |
| C-010 | Tanner (doi:10.1103/PhysRevB.91.035123) | full_text | confirmed |
| C-011 | Homes et al. (doi:10.1038/s41598-018-29909-2) | full_text | confirmed |
| C-012 | Schilling et al. (doi:10.1103/PhysRevLett.119.187401) | full_text | confirmed |
| C-013 | Santos-Cottin et al. (doi:10.1103/PhysRevB.104.L201115) | full_text | confirmed |
| C-014 | Shao et al. (doi:10.1038/s41567-020-0859-z) | metadata | unverified |
| C-015 | Homes et al. (doi:10.1364/AO.32.002976) | abstract | confirmed |
| C-016 | Budic (doi:10.5281/zenodo.17601610) | full_text | confirmed |

## Appendix C: Limits of this review
- Refs. [15], [21] not opened (no open copy reached; the repository copy of [21] is on a host this session may not reach). Ref. [9], [4], [7], [10] read as abstracts. Refs. [3], [5], [6], [8], [11], [12], [20], [22] read as preprints.
- Values of ħ/τ and of Fig. 4 were read from figures. The deposited DFT files carry no units and were not used for any finding.
- DFT and the Kramers-Kronig analysis were not rerun.
- The factor-group decomposition for assumed Wyckoff positions is from memory of the structure; the count of 42 does not depend on it.
