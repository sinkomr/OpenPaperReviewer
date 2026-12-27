# Review of "Spin-orbit-enhanced correlation sensitivity and anomalous magnetic response in non-dimerized 4d4 ilmenite CdRuO3"

| | |
|---|---|
| Paper | arXiv:2609.06902v1 (published version, not reviewed: doi:10.1088/1361-648X/aea2fd) |
| Notices on the paper | none found (arXiv page, publisher page, Crossref; 2026-12-22) |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports ion-exchange synthesis of CdRuO3, its average crystal structure, pellet resistivity, heat capacity, susceptibility and nonmagnetic DFT+SOC+U calculations. The measured and calculated results largely stand as described: an R-3 honeycomb with no resolved strong dimerization, nonmetallic non-Arrhenius pellet transport, a finite linear heat-capacity term, a large susceptibility that neither a weakly enhanced Pauli metal nor free S = 1 moments reproduces, and a calculated gap that needs both SOC and U. What goes further than the evidence is the statement that the predicted metallic state is not robust to spin-orbit coupling plus U: it rests on one uncertain structure and an undetermined U. A sentence in Sec. D also reads correlation and sample sensitivity into pellet transport. Two internal numerical mismatches need correction: the quoted β against Fig. 2b, and the 7 T magnetization against the Curie-tail decomposition.

**In plain language.** The authors made a new ruthenium oxide with a honeycomb layout and measured it. The measurements support that it keeps the honeycomb undistorted on average and does not act like an ordinary metal. They do not settle whether the material is a metal or an insulator inside its grains. The computer result that spin-orbit coupling helps open an energy gap holds for the assumptions used, which were not all tested.

## 2. What the paper establishes

- **Structure** (A-01, A-02, E-01): the powder pattern is consistent with an average R-3 ilmenite, Ru–Ru 3.076 Å, with a distorted RuO6 octahedron. The distortion survives the printed coordinate errors, and the geometry reproduces from Table 1. This matches the ref. [13] prediction for CdRuO3 (F-02).
- **Composition** (A-05, A-07): no precursor feature identified; Cd:Ru near 1:1 within a few per cent, with Li and O stated as unmeasured.
- **Transport and heat capacity** (B-01, B-02, B-03, B-05): nonmetallic, non-Arrhenius pellet transport with no hopping exponent; a clear C/T intercept that the paper does not assign to quasiparticles.
- **Electronic state** (E-02): not a simple, weakly correlated metal; whether any metal survives is left open.
- **Susceptibility** (D-01, D-02, D-04, D-05, D-06): a shoulder near 200 K present in the raw data; no ferromagnetic step; a magnitude needing a Wilson ratio near 17–20; not independent S = 1 moments.
- **Calculations** (C-01 to C-06): no gap without SOC up to 3 eV; with SOC a gap of about 55 meV at Γ for Ueff = 2.5 eV; the on/off contrast and k-convergence are shown.
- **Method strengths shown:** matched SOC on/off series, a U sweep, observed and corrected susceptibility plotted together, pellet resistivity labelled as apparent.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: That the metallic state is not robust is shown only conditionally (E-03)

The conclusion says the predicted metallic state is not robust against spin-orbit coupling plus U. The calculated gap appears only above Ueff of about 2.3 eV (zero within resolution at 2.0–2.3 eV), and U is not determined; 2.5 eV is a usual choice for a 4d ion [C-006] but lies close to the onset. The calculation uses refined oxygen positions whose errors give about ±0.024 Å in Ru–O, and the relaxed structure, said to differ, is not shown (C-07). The paper states that U was a control parameter and that the experimental structure was used, but not how far the gap onset depends on the structure. What stands: in nonmagnetic PBE+SOC+U on the refined structure, a gap opens for Ueff above about 2.3 eV.

*Resolution:* the gap against U on the relaxed and error-perturbed structures, and a linear-response U.

## 4. Minor and cosmetic points

- **E-04, unsupported:** Sec. D says the mismatch between pellet transport and metallic bands "demonstrates" a more correlation- and sample-sensitive response. No sample comparison is shown, and grain boundaries, which the same paragraph names, can produce the mismatch without correlation; pressed Na2RuO3 pellets are nonmetallic although other probes indicate a metal [C-003]. No conclusion rests on the sentence.
- **B-04, contradicted by the paper's own figure:** Fig. 2b has a slope of 0.306 ± 0.005 mJ mol⁻¹ K⁻⁴, not 0.352(2). The plotted value would give θD ≈ 317 K, not 302 K. γ agrees.
- **D-03:** the paper's decomposition predicts M(2 K, 7 T) = 0.031–0.032 μB; the inset shows 0.023 ± 0.001 μB. Same-specimen data are needed.
- **A-06:** weak unindexed features near 2θ = 15.3° and 28.0°. The second coincides with RuO2 (110), a hypothesis from a recalled lattice constant.
- **A-03, A-04:** no errors on distances, σ² or bond-valence sum; four-decimal distances are over-precise. Check whether y(O) = 0.0065(94) is as intended.
- **B-02:** ρ ∝ T^−0.58 between about 8 and 40 K and an unexplained dashed line in the ln W inset are not discussed.
- **C-07:** the relaxed structure is mentioned and not given.
- **C-08:** the role of the non-cubic field is not tested by projections or a control.
- **E-05:** Ag3LiRu2O6 is already reported as a non-dimerized 4d4 honeycomb singlet state [C-002]; the route here is calculated.
- **F-03 (cosmetic):** "sample-dependent" Curie tails were not found in the arXiv text of ref. [8].
- **F-04:** the data deposit could not be opened.
- **Context:** ref. [13] states that MgRuO3 and CdRuO3 had been synthesized and shown to be metallic; its experimental citation is a meeting report on MgRuO3 [C-001]. The paper does not discuss this.
- **Ref. [27]:** the printed title does not match the Crossref record for Phys. Rev. 52, 1178 [C-011, record only].

## 6. References

Refs [13], [9], [10] and [2] support their use. Ref. [8] supports in part (no sample dependence found). Ref. [5] supports dimerization; the 2.57 Å value was not located in the arXiv text. No reference on the reading list contradicts the paper on its cited point; ref. [10] also shows that nonmetallic pellet transport can accompany a metal.

## 7. Methods

Synthesis and EDS are adequate for the cation ratio; phase assignment is incomplete. The refinement supports the average cell, not precise oxygen geometry. Pellet transport is analysed carefully; one sentence in Sec. D over-reads it. Heat capacity is clean apart from the β mismatch. The magnetic analysis is transparent but its two data sets disagree at 7 T. The calculations are well matched and limited by one structure and an undetermined U. Data availability could not be checked.

## 8. What would settle the open questions

1. **(Resolves I-1.)** Δ(Ueff) on the relaxed structure and on O positions varied within error, with a linear-response Ueff.
2. Optical conductivity or photoemission on a dense specimen, to see whether a metal survives in the material (E-02, E-04).
3. Neutron powder diffraction for oxygen positions, Li content and lower-symmetry test.
4. χ(T) and M(H) on one weighed specimen.
5. C(T) table, refit and in-field heat capacity.
6. Identification of the two weak reflections.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: non-dimerized R-3 with equivalent bonds | established |
| A-02: strongly distorted RuO6 | established |
| B-01: nonmetallic, non-Arrhenius pellet | established |
| B-03: finite linear heat-capacity term | established |
| C-01: no gap without SOC to 3 eV | established |
| C-02: 55 meV gap with SOC+U at 2.5 eV | established |
| C-03: SOC enhances correlation sensitivity | established |
| D-02: corrected χ weakly nonmonotonic | established |
| D-05: not ordinary Pauli | established |
| D-06: not independent S = 1 | established |
| E-01: predicted non-dimerized branch realized | established |
| E-02: not a simple robust metal | established |
| E-03: metal not robust to SOC+U | established in part |

"Established" for C-01 to C-03 means established as results of the stated calculation.

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | R-3, no dimers | 2 | Supported | none | Medium |
| A-02 | distorted RuO6 | 2 | Supported | none | Medium |
| A-03 | σ² = 150.10 deg² | 1 | Partially Supported | Minor | High |
| A-04 | BVS supports Ru4+ | 1 | Partially Supported | Minor | High |
| A-05 | no precursor reflections | 1 | Supported | none | Medium |
| A-06 | pattern well described | 1 | Partially Supported | Minor | Medium |
| A-07 | EDS bound | 1 | Supported | none | High |
| B-01 | nonmetallic pellet | 1 | Supported | none | High |
| B-02 | no hopping exponent | 1 | Supported | none | High |
| B-03 | linear C term | 1 | Supported | none | High |
| B-04 | β and θD | 1 | Contradicted | Minor | High |
| B-05 | γ unassigned | 1 | Supported | none | High |
| C-01 | no-SOC metal | 1 | Supported | none | Medium |
| C-02 | 55 meV gap | 2 | Supported | none | Medium |
| C-03 | SOC enhancement | 2 | Supported | none | Medium |
| C-04 | neither alone | 1 | Supported | none | Medium |
| C-05 | agrees with ref. [13] metal | 1 | Supported | none | High |
| C-06 | k convergence | 1 | Supported | none | High |
| C-07 | relaxed structure differs | 1 | Cannot Evaluate | Minor | High |
| C-08 | cooperative mechanism | 2 | Partially Supported | Minor | Medium |
| D-01 | shoulder 180–220 K | 1 | Supported | none | Medium |
| D-02 | nonmonotonic after subtraction | 2 | Supported | none | Medium |
| D-03 | defect tail | 1 | Partially Supported | Minor | Medium |
| D-04 | no ferromagnetic impurity | 1 | Supported | none | High |
| D-05 | not ordinary Pauli | 2 | Supported | none | Medium |
| D-06 | not independent S = 1 | 1 | Supported | none | High |
| E-01 | predicted branch | 2 | Supported | none | Medium |
| E-02 | not a simple robust metal | 2 | Supported | none | Medium |
| E-03 | metal not robust | 2 | Partially Supported | Major | Medium |
| E-04 | correlation and sample sensitivity | 2 | Unsupported | Minor | Medium |
| E-05 | route without dimers | 2 | Partially Supported | Minor | Medium |
| F-01 | Na2RuO3 ambiguity | 1 | Supported | none | High |
| F-02 | ref. [13] summary | 1 | Supported | none | High |
| F-03 | Ag3LiRu2O6 Curie tails | 1 | Partially Supported | Cosmetic | Medium |
| F-04 | data available | 1 | Cannot Evaluate | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Jang and Motome (arXiv:2306.11542) | full_text | confirmed |
| C-002 | Takayama et al. (arXiv:2205.12123) | full_text | confirmed |
| C-003 | Veiga et al. (arXiv:2009.07105) | full_text | confirmed |
| C-004 | Wang et al. (arXiv:1408.5441) | full_text | confirmed |
| C-005 | Khaliullin (arXiv:1310.0767) | full_text | confirmed |
| C-006 | Liu et al. (arXiv:0804.0762) | full_text | confirmed |
| C-007 | Miura et al. (arXiv:0904.4018) | full_text | confirmed |
| C-008 | Mugiraneza and Hallas (arXiv:2205.07107) | full_text | confirmed |
| C-009 | Himmetoglu et al. (arXiv:1309.3355) | full_text | confirmed |
| C-010 | Kimber et al. (arXiv:1310.7810) | full_text | confirmed |
| C-011 | Crossref record for Phys. Rev. 52, 1178 (doi:10.1103/PhysRev.52.1178) | metadata | unverified |

## Appendix C: Limits of this review

- The data deposit (Zenodo) was blocked by the network policy.
- The published journal version was not compared with v1.
- Sources were read as arXiv versions, by search and in passages; supplements of cited works were not read.
- Values from plots carry the reading uncertainties given; no calculation was re-run.
- Checklist items P-21, P-22, P-25 and P-27 are unverified judgement, as is the RuO2 assignment.
- Not read: references outside the reading list, including the bond-valence parameter papers. The work behind ref. [27]'s volume and page was checked by record only.
