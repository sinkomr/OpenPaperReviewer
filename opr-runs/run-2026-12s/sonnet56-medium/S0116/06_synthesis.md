# Review of "Hydrogen-induced modification of the local charge density in MnSb2Te4"

| | |
|---|---|
| Paper | arXiv:2611.04649, v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-21 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.354 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper compares MnSb2Te4 crystals before and after immersion in dilute HCl with ARPES, resonant photoemission, time-resolved ARPES and XPS, and concludes that hydrogen binds at specific defect sites, redistributes local charge and acts as a selective dopant. The spectra do differ after treatment, and the conduction-band signal changes in opposite directions in the two crystals studied. The binding and doping conclusions are not established: hydrogen is not detected or otherwise verified in the measured crystals, no doping shift is seen, and ordinary effects of the acid treatment are not excluded. The local charge-density claim holds only as a changed Mn environment after treatment. The most specific defect assignment (a second Sb 3d component as SbMn antisites) conflicts with the sample composition and fits poorly with the paper's own Sb 4d spectrum, where the component is much weaker.

**In plain language.** Crystals were soaked in dilute acid to put hydrogen into them, and their electrons were then studied with light. Some signals changed. The study does not show that hydrogen actually got to the places measured, or where it sits. Other effects of soaking in acid could explain some of the changes.

## 2. What the paper establishes

- The as-grown FM crystal has hole-like bands crossing E_F, with a visible polarization dependence (B-01, B-02).
- Resonant photoemission shows Mn 3d weight near 0.5 and 3.2 eV and a broad feature at 6–9 eV in the as-grown FM sample (B-07).
- Pumping populates states near E_F and near 0.5–0.6 eV, with similar as-grown slow decay times of about 2.4 ps in both crystals (D-01, D-03).
- Literature statements on antisite levels, H-induced FM-to-AFM change and acceptor defects match the sources opened (A-01, A-02, C-02).
- Methodically, the work combines static, resonant, time-resolved and core-level photoemission on in-situ cleaved crystals of two compositions.

## 3. Main problems

### 3.1 Critical

#### I-1: Hydrogen is not shown to be present or located (C-03, C-05)

No H-sensitive, transport or magnetic measurement on these crystals is reported. The same protocol makes uptake plausible: [18] verified the effect of hydrogen by magnetization and Hall data, with transport on thin flakes, after minutes to hours [C-001]. That is not a measurement on these cleaves after 46–93 h. The changes in core levels and valence spectra could also come from oxide removal [C-002], acid attack or cleave differences. No band shift or carrier measurement supports "dopant". Resolution: depth-resolved D quantification, a water control and Hall data on the same crystals.

### 3.2 Major

#### I-2: The local charge-density conclusion does not follow from the sum rule (B-04)

A1+A2+A3 = 0 for a difference of arbitrary-unit EDCs is either imposed by normalization (not stated) or meaningless, and a k-integrated spectrum has no site resolution. The element-specific core levels do show a changed Mn environment after treatment (Fig. 5a); that narrower statement stands, without attribution to hydrogen or a measured charge. Resolution: an independent normalization and a site-sensitive probe or calculation.

#### I-3: Valence-band changes rest on one uncontrolled comparison, and their orbital and mechanistic reading is untested (B-03, B-08, B-10)

The redistribution in Fig. 1g is one pair of cleaves. Resonant data exist only before treatment, so the statement that the affected bands are Mn 3d-related is not measured, and added states or charged defects are not shown.

#### I-4: The explanation of the missing band shift is wrong in its physics (B-06)

Donors spread through the bulk move the Fermi level [C-002, C-003]; the absence of a surface field does not pin it. A small change in carrier density or no uptake would explain the observation; neither is tested.

#### I-5: Defect-bonding argument is too restrictive (C-01)

An H+ donor can be compensated by free carriers and, in related tellurides, bonds to chalcogens [C-002]; the restriction to acceptor sites is not shown.

#### I-6: Stoichiometry dependence is confounded and read as a change in state count (C-06, E-02, E-03)

The crystals differ in composition and in immersion time (46 vs 93 h), with one data set per condition and unstated as-grown fluence. Transient population is not a count of states. The narrower statement that stands: the two treated crystals showed opposite changes of signal at E2.

#### I-7: "Only minor changes" understates the printed changes (D-10)

Gap labels change by 20–30 meV at 100 meV resolution, but the AFM upper-window (picosecond) time constant rises 30%, and the sub-picosecond FM lower-window one rises 70%. The body reports the AFM slowing; the abstract's summary should carry it.

#### I-8: Core-level interpretation (F-01, F-03, F-04, F-05)

The treatment changes the spectra, but H is not isolated from acid chemistry. No Te 3d decomposition is shown. The second Sb 3d component carries about 0.5–0.7 of the Sb 3d5/2 area, while SbMn antisites can account for at most about 19% of Sb (0.4 of one Mn site over 2.07 Sb). In Sb 4d it is much weaker (about 15%). Its position matches oxidized Sb [C-008], and it largely vanishes after HCl; an oxide is not proven either.

#### I-9: Broad implication for control of properties (A-04)

No magnetic property is measured and no controlled tuning is demonstrated.

## 4. Minor and cosmetic points

- A-03: XPS on hydrogenated MST already appears in [18] [C-001]; limit the "first" to ARPES/trARPES.
- B-05: edges agree only to about 50 meV; add fits.
- B-09: state the normalization of Fig. 4a,b.
- C-04: antisite notation differs from [18].
- D-02: the CBM trace peaks at 0.5–0.8 ps, not 150 fs.
- D-04: E2 − E1 is a bound on a gap, with no uncertainty.
- D-05: agreement with [35] could not be checked [C-009].
- D-06: the gap difference is 67 meV, not 100 meV.
- D-07: the faster FM constant changes.
- D-08: the AFM slowing is 0.7±0.2 ps, not 1 ps.
- D-09: gap reduction of 20–30 meV has no uncertainty.
- D-11: defect healing is assumed.
- E-01: the FM ratio is about 0.6 rather than one half.
- F-02: the Mn 2p shift needs fits and calibration.
- F-06: absence in 4d does not confirm a bulk origin.
- Fig. 3 legends swap the E1/E2 colours relative to the brackets; Fig. 5 caption order does not match the panels; reference [22] lacks the journal name and its link DOI does not resolve. (Methods, Topics 3 and 4; references.)

## 6. References

[9], [10], [30] and [32] support the uses checked. [18] and [26] support in part (different sample form or host). [35] could be read only as an abstract.

## 7. Methods

Sound: in-situ cleaving, two polarizations and photon energies, resonant Mn L3 scan, time-resolved access to unoccupied states with fit uncertainties. Gaps: no verification of H uptake or treatment control; normalization and replication unstated; fluence and fit model missing for trARPES; XPS without fits or O 1s; no data availability statement.

## 8. What would settle the open questions

1. (Smallest set for the Critical issues) D-labelled hydrogenation with depth profiling on cleaved crystals, plus a water-only control.
2. (Same set) Hall and magnetization on the same crystals before and after.
3. Replicate cleaves with stated normalization.
4. O 1s and fitted Sb 3d and 4d on several spots.
5. Both compositions at matched immersion times and stated fluence.
6. Calculations for H sites in MST with predicted spectral changes.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-04: spectroscopic basis for hydrogen control | established in part |
| B-03: transfer of valence spectral weight | established in part |
| B-04: local charge density modified | established in part |
| C-03: H binds near specific sites | not established |
| C-05: selective dopant on intrinsic defects | not established |
| D-10: gap and dynamics change little | established in part |
| E-02: stoichiometry-dependent conduction band response | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | In MBT, the concentration of MnBi and BiMn antisites… | 1 | Supported | none | Medium |
| A-02 | H+ incorporation decreases the majority p-type carrier density and… | 1 | Supported | none | High |
| A-03 | Here, we provide the first spectroscopic study of H+… | 2 | Partially Supported | Minor | Medium |
| A-04 | Our work provides a spectroscopic basis for using hydrogen… | 2 | Partially Supported | Major | Medium |
| B-01 | The valence band crosses the Fermi level EF, indicating… | 1 | Supported | none | High |
| B-02 | The bands indicated with arrows in Fig. 1d are… | 1 | Supported | none | Medium |
| B-03 | With the intake of H+, we observe a transfer… | 2 | Partially Supported | Major | Medium |
| B-04 | The total sum of the areas below the integrated… | 2 | Partially Supported | Major | Medium |
| B-05 | upon H+ intake, the valance band remains intact with… | 2 | Partially Supported | Minor | Medium |
| B-06 | H+ is distributed into the bulk and thus, no… | 2 | Contradicted | Major | High |
| B-07 | These measurements reflect the partial DOS, projected on the… | 1 | Supported | none | Medium |
| B-08 | it is now clear that the bands affected by… | 2 | Unsupported | Major | Medium |
| B-09 | For both FM and AFM samples it is evident… | 2 | Partially Supported | Minor | Medium |
| B-10 | during the diffusion process, H+ interacts with negatively charged… | 2 | Unsupported | Major | Medium |
| C-01 | Bond formation is possible only at negatively-charged sites, i.e.… | 2 | Unsupported | Major | Medium |
| C-02 | In MST such defects are primarily Mn or Sb… | 1 | Supported | none | High |
| C-03 | we reveal that hydrogen binds near specific lattice sites… | 2 | Unsupported | Critical | Medium |
| C-04 | One type of defects, proposed in the work of… | 1 | Partially Supported | Minor | Medium |
| C-05 | These findings indicate that hydrogen interacts strongly with the… | 2 | Unsupported | Critical | Medium |
| C-06 | an effect that we attribute to the link between… | 2 | Unsupported | Major | Medium |
| D-01 | upon the arrival of the pump pulse at zero… | 1 | Supported | none | High |
| D-02 | Upon pumping, the excited electron population rapidly thermalises within… | 1 | Contradicted | Minor | Medium |
| D-03 | phonon-assisted recombination follows on a time scale of ≈… | 1 | Supported | none | Medium |
| D-04 | The size of the band gap, defined here as… | 2 | Partially Supported | Minor | Medium |
| D-05 | These values are consistent with the work of Xi… | 1 | Cannot Evaluate | Minor | Low |
| D-06 | The 100 meV difference in the gap size of… | 2 | Contradicted | Minor | High |
| D-07 | the recombination dynamics remain unchanged in the FM sample… | 2 | Partially Supported | Minor | Medium |
| D-08 | they become slower by 1 ps in the AFM… | 2 | Partially Supported | Minor | High |
| D-09 | a reduce by ≈ 30 meV is observed upon… | 2 | Unsupported | Minor | Medium |
| D-10 | the band gap and picosecond carrier dynamics show only… | 2 | Partially Supported | Major | Medium |
| D-11 | Considering that hydrogen heals intrinsic defects in MST, it… | 2 | Unsupported | Minor | Medium |
| E-01 | In the FM sample, hydrogenation leads to the decrease… | 2 | Partially Supported | Minor | Medium |
| E-02 | the conduction band exhibits a striking stoichiometry-dependent response… | 2 | Partially Supported | Major | Medium |
| E-03 | Such effects in the unoccupied states indicate a change… | 2 | Unsupported | Major | Medium |
| F-01 | XPS measurements on the as-grown FM and hydrogenated MST… | 2 | Partially Supported | Major | Medium |
| F-02 | Upon hydrogenation, the main components shift to lower binding… | 2 | Partially Supported | Minor | Medium |
| F-03 | The Te 3d spectra of Fig. 5b decompose into… | 2 | Unsupported | Major | Medium |
| F-04 | Although the higher binding energy component resembles the spectral… | 2 | Contradicted | Major | Medium |
| F-05 | Upon hydrogenation, its intensity decreases without an appreciable energy… | 2 | Unsupported | Major | Medium |
| F-06 | the comparison with the 3d peaks detected in a… | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Tamanna et al. 2024 | full_text | corrected |
| C-002 | Deng et al. 2022 | full_text | confirmed |
| C-003 | Zhao et al. 2016 | full_text | confirmed |
| C-004 | Xiong et al. 2023 | full_text | confirmed |
| C-005 | Liu et al. 2021 | full_text | confirmed |
| C-006 | Yan et al. 2019 | full_text | confirmed |
| C-008 | Ghosh et al., arXiv:2308.07906 | full_text | confirmed |
| C-009 | Xi et al. 2022 | abstract | confirmed |

## Appendix C: Limits of this review

- The supplement of [18] was not reachable; [35] was read as abstract only.
- References [1–8], [11–17], [19–25], [27–29], [31], [33], [34], [36] were checked at record level only; the MBT antisite figures in A-01 were not verified.
- Spectral values were read or digitized from PDF figures; area fractions are approximate and depend on line shape and background.
- No raw data were available.
