# Review of "Anisotropic thermoelectric transport in the Sr2RuO4-Ru eutectic system"

| | |
|---|---|
| Paper | arXiv:2610.30547, v1 (Ito, Yoshida, Yaguchi, Okazaki) |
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

The paper measures the in-plane thermopower of one Sr2RuO4–Ru eutectic crystal along and across its Ru lamellae, with a pure crystal as control, and models it with strain-dependent DFT–Boltzmann transport and a plane elastic model. Below about 200 K the eutectic anisotropy is well beyond what the control shows; that observation is the paper's solid result. One sentence says it exceeds the control's "in the measured temperature range", which the data contradict above about 220 K. The strain model has the observed sign below about 250 K and is closer to the data there than unstrained mixing, but gives only about a third of the excess at 100 K and does not produce the measured suppression of the across-lamella component. Strain is a reasonable candidate, not an explanation shown to be sufficient or necessary. The abstract and summary are largely hedged accordingly; the introduction goes further.

**In plain language.** A crystal containing thin metal plates turns heat into voltage differently along the plates than across them, mostly when cold. The authors propose that the plates squeeze the surrounding crystal. Their calculation points the right way over part of the temperature range but is too weak, and it does not predict the behaviour of the individual directions well, so other causes remain open.

## 2. What the paper establishes

- One eutectic crystal shows S_y > S_x by a factor of about 1.3 at 100 K and more on cooling, against about 1.06 in a pure crystal (B-01, B-03, B-05, B-06).
- Within constant-relaxation-time DFT–Boltzmann theory, uniaxial strain of −0.62 % gives a large in-plane anisotropy, at a critical strain consistent with experiment (C-01, C-02, C-03).
- A plane thermal-mismatch model gives compression beside the long lamella faces and a small anisotropy of the observed sign, closer to the data below about 240 K than unstrained mixing (D-03, D-04, D-05, E-01).
- Simple geometric mixing of unstrained matrix and Ru gives under 1 % anisotropy; an independent estimate here gives 0.994 (D-06). This is a useful null.
- The paper states that other mechanisms are not excluded (E-06).
- Done well: calibration against a standard reference; a pure-crystal control measured the same way; a shown sensitivity study; computational settings and elastic constants given.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The two directions do not behave as the strain model predicts (E-02, E-03)

[calc, from Fig. 1(f) at about 100 K, ±0.005 µV/K² per reading] Relative to the mean of the pure crystal's two directions, the eutectic S_x is 0.68 and S_y is 0.87. The strain model, relative to unstrained, gives 0.94 and about 1.02. Data: mainly a loss of S_x, with S_y also below the pure value. Model: a slight shift of each in opposite directions. Uniform −0.62 % strain would raise S_y by about 50 %. [calc, Fig. 8] In the within-crystal ratio the model supplies about a third of the excess at 100 K (1.097 against 1.30), or about 60 % in the paper's 4 % variant (1.18). The component comparison crosses two crystals, and the paper notes a considerable sample dependence of S, so each factor is uncertain by perhaps 0.1; the gap for S_x exceeds that.

The paper's reply is partly on the page: the abstract says other contributions cannot be excluded, and Sec. IV that strain is not uniquely separated. A statement of same sign and partial size stands; "a substantial contribution" and "qualitatively explained" need more.

[speculation] Something that lowers S_x specifically, such as Ru or interface phases connected across the current path (three-dimensional shunting or series thermal effects), may be involved. Assumption: the pure crystal represents the matrix. It would be falsified if ρ_x and ρ_y of the same crystal are isotropic and match the pure crystal and local strain maps account for S_x. **Resolution:** resistivity and S along x and y on one crystal, plus strain mapping.

#### I-2: Thermopower is not established as a strain probe (E-05)

[fact] No strain was measured, so there is no known relation between S and interfacial strain to probe with. [calc] The modelled anisotropy excess (about 0.04–0.10) is comparable to the pure crystal's apparent one (about 0.04–0.06 from 100 to 300 K, Fig. 4(b)), which the paper attributes to experimental uncertainty. No calculation exists below 100 K (stated in Sec. II), where the effect is largest. **Resolution:** measure S of Sr2RuO4 under applied uniaxial strain and map local strain. The related wording "essential" (E-04) is Minor, since Sec. IV states it correctly.

## 4. Minor and cosmetic points

- B-02 (Contradicted): [fact] Table I at 300 K: eutectic y/x = 24.5/25.5, pure b/a = 27.5/26.5. [calc] 0.961 and 1.038, both about 4 % from 1. [fact, Fig. 4(b), ±0.02] The two ratios cross near 220–230 K. [calc] Eutectic divided by pure: about 1.2 at 100 K, 1.05 at 200 K, 0.92 at 300 K. "Considerably larger … in the measured temperature range" should read "below about 200 K". The paper itself notes the reversal near room temperature (Sec. III, p. 4).
- E-04: "essential" goes beyond Sec. IV, which calls strain an important factor not uniquely separated.
- A-02: alignment along [100] is shown for one field; [18] found no preferred orientation over its own eutectic sample.
- A-04: the 1:10 aspect ratio has no data shown.
- B-04: one remount of a differently shaped crystal is not a bound on systematic error.
- B-07: S_x/T is about half the pure value at 10 K and peaks near 30 K; this is not discussed.
- D-01: expansions "from 2000 K to 3 K" rest on sources covering much lower temperatures (the title of [56] says 77–300 K); extrapolation not described; strains scale with this mismatch.
- D-02: the compression sign comes from elasticity, not from the thermopower trend.
- D-07: the calculated temperature change is far smaller than observed.
- B-01 and E-01 stand as written, with limits: one crystal, no error bars, a control of different shape; the model is farther from the data than unstrained mixing near 250–300 K.
- F-01: not checked (full text of [15] not reached). F-06: not checked ([66] not reached).
- F-03: eutectic growth as a strain route is a suggestion; no strain measured.
- F-04: the abstract of [63] says the composite's thermal conductivity follows that of PbTe; it does not there state suppression.
- F-05: the data show lower, not higher, thermopower than the pure crystal; thermal conductivity was not measured.
- Cosmetic, not tied to a claim: the room-temperature reduction "discussed later" is not discussed; PBE in Sec. II but "local-density approximation" in Sec. III; λ is called a "coefficient" though it is a strain; [28] is dated 2014 (record 2015); the DOI link for [31] ends 32144-5, Crossref gives 10.1038/s41467-022-32177-4.
- Method note: ε[001] is taken from a uniaxial-stress relation in a non-uniaxial strain state.

## 6. References

Read and consistent with their use: [29], [30], [46]–[49], [52], [54], [55] (arXiv versions, or abstract for [46]). Supported in part: [15] (3-K phase yes; resistivity comparison not checkable), [16] (c-axis conduction yes; strain model not in abstract), [18], [51] (mainly La-doped; it also reports that constant-τ theory fails near the van Hove point, which bears on the calculations), [63]. Not readable: [53] values, [56], [60], [66]; [65] (abstract only, does not mention the circuit model). All 66 records were looked up; none carries a retraction.

## 7. Methods

Measurement: calibrated and controlled, but no uncertainties and an unmatched control shape. Microstructure: one field. Transport theory: fully specified, constant-τ approximation with known limits. Strain model: transparent, but mismatch not varied and out-of-plane condition inconsistent. Composite average: the two-component limit checks out; combination order not stated. Data on request only.

## 8. What would settle the open questions

1. (Smallest set for I-1 and I-2) ρ and S along x and y on the same eutectic crystal, and S of pure Sr2RuO4 under applied uniaxial strain.
2. Local strain mapping near lamellae (micro-XRD, Raman or EBSD).
3. Repeated mounts, or equal-shape x and y bars and a matching control, with error bars (B-01, B-02).
4. A second eutectic crystal.
5. FEM with λ varied and a consistent plane condition; calculation extended below 100 K.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: pronounced in-plane anisotropy | established |
| C-01: compression gives sizable calculated anisotropy | established |
| E-01: strain model reproduces better than two-component | established |
| E-02: consistent with substantial strain contribution | established in part |
| E-03: anisotropy qualitatively explained by strain | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | 3-K phase | 1 | Supported | none | Medium |
| A-02 | Lamellae aligned | 1 | Partially Supported | Minor | Medium |
| A-03 | Area fraction 2 % | 1 | Supported | none | Medium |
| A-04 | Aspect 1:10 | 1 | Cannot Evaluate | Minor | Medium |
| B-01 | Pronounced in-plane anisotropy | 2 | Supported | none | Medium |
| B-02 | Larger than control at all T | 2 | Contradicted | Minor | High |
| B-03 | Not sample-to-sample | 1 | Supported | none | High |
| B-04 | Control estimates systematic | 1 | Partially Supported | Minor | Medium |
| B-05 | Pure values match literature | 1 | Supported | none | High |
| B-06 | Eutectic S lower at 300 K | 1 | Supported | none | High |
| B-07 | Similar to pure crystals | 1 | Partially Supported | Minor | Medium |
| C-01 | Calculated anisotropy under strain | 1 | Supported | none | Medium |
| C-02 | Critical strain | 1 | Supported | none | High |
| C-03 | Correlations matter | 1 | Supported | none | High |
| D-01 | Thermal expansions | 1 | Cannot Evaluate | Minor | Medium |
| D-02 | Trend implies compression | 2 | Partially Supported | Minor | Medium |
| D-03 | FEM compression | 1 | Supported | none | High |
| D-04 | FEM anisotropy | 1 | Supported | none | High |
| D-05 | Sensitivity | 1 | Supported | none | High |
| D-06 | Two-component model | 1 | Supported | none | High |
| D-07 | T dependence consistent | 1 | Partially Supported | Minor | High |
| E-01 | Strain model reproduces better | 2 | Supported | none | Medium |
| E-02 | Substantial strain contribution | 2 | Partially Supported | Major | Medium |
| E-03 | Qualitatively explained | 2 | Partially Supported | Major | Medium |
| E-04 | Local strain essential | 2 | Unsupported | Minor | High |
| E-05 | Probe established | 2 | Unsupported | Major | High |
| E-06 | Other factors not excluded | 1 | Supported | none | High |
| F-01 | ρab unaffected | 1 | Cannot Evaluate | Minor | Medium |
| F-02 | c-axis metallic | 1 | Supported | none | Medium |
| F-03 | Eutectic growth induces strain | 2 | Unsupported | Minor | Medium |
| F-04 | Eutectics suppress κ | 1 | Partially Supported | Minor | Medium |
| F-05 | Route to higher thermopower | 2 | Unsupported | Minor | High |
| F-06 | Ru S matches experiment | 1 | Cannot Evaluate | Minor | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Maeno et al. 1998 (doi:10.1103/PhysRevLett.81.3765) | abstract | confirmed |
| C-002 | Ando et al. 1999 (doi:10.1143/JPSJ.68.1651) | abstract | confirmed |
| C-003 | Yaguchi et al. 2003 (doi:10.1103/PhysRevB.67.214519) | full_text | confirmed |
| C-004 | Steppke et al. 2017 (doi:10.1126/science.aaf9398) | full_text | confirmed |
| C-005 | Sunko et al. 2019 (doi:10.1038/s41535-019-0185-9) | full_text | confirmed |
| C-006 | Xu et al. 2008 (doi:10.1103/PhysRevLett.101.057002) | full_text | confirmed |
| C-007 | Yamanaka et al. 2022 (doi:10.1103/PhysRevB.105.184507) | full_text | confirmed |
| C-008 | Daou et al. 2023 (doi:10.1103/PhysRevB.108.L121106) | full_text | confirmed |
| C-009 | Nishinakayama et al. 2024 (doi:10.1103/PhysRevResearch.6.023222) | full_text | confirmed |
| C-010 | Paglione et al. 2002 (doi:10.1103/PhysRevB.65.220506) | full_text | confirmed |
| C-011 | Chmaissem et al. 1998 (doi:10.1103/PhysRevB.57.5067) | abstract | confirmed |
| C-012 | Mravlje and Georges 2016 (doi:10.1103/PhysRevLett.117.036401) | full_text | confirmed |
| C-013 | Herman et al. 2019 (doi:10.1103/PhysRevB.99.184107) | full_text | confirmed |
| C-014 | Finkel et al. 1971 (no identifier) | none | unverified |
| C-015 | Sootsman et al. 2010 (doi:10.1021/cm9016672) | abstract | confirmed |
| C-016 | Murakami et al. 2021 (doi:10.1016/j.jcrysgro.2021.126256) | metadata | unverified |
| C-017 | Yoshino et al. 1996 (doi:10.1143/JPSJ.65.1548) | abstract | confirmed |
| C-018 | Shklovskii and Efros  (no identifier) | none | unverified |
| C-019 | Lemal et al. 2017 (doi:10.1103/PhysRevB.95.075205) | abstract | confirmed |
| C-021 | Martin et al. 2010 (doi:10.1063/1.3503505) | abstract | corrected |
| C-022 | Jerzembeck et al. 2022 (doi:10.1038/s41467-022-32177-4) | abstract | confirmed |
| C-023 | Benhabib et al. 2020 (doi:10.1038/s41567-020-01090-2) | metadata | unverified |

## Appendix C: Limits of this review

- Values from Figs. 1, 4 and 8 were read from rendered figures; no raw data are public.
- [15], [16], [46], [53], [63], [65] read as abstracts; [56], [60], [66] not read. Open copies were searched with OpenAlex and arXiv title search.
- Other sources were read as arXiv versions, not the published ones.
- The DFT and FEM calculations were not rerun. The two-component estimate is the only independent recomputation of a model.
- References not listed in section 6 were checked for record only.
