# Review of "Study on Thickness and Temperature Dependence of Thermoelectric Properties in SnS Nanofilms"

| | |
|---|---|
| Paper | arXiv:2609.08734, v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-21 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.354 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports S, sigma (ZEM-3) and kappa (TDTR) from 300 to 600 K for four sputtered SnS films labelled 82-813 nm, and concludes that all beat bulk SnS, reaching ZT 1.01 at 550 K, because of quantum confinement, energy filtering and phonon scattering. The measured trends are reported consistently: PF and ZT recompute from S, sigma and kappa. The headline conclusions are not established. The main reason: ZT multiplies in-plane electrical data by a thermal conductivity that TDTR measures mainly through the plane, on films with columnar grains of a strongly anisotropic material. In addition, the bulk comparator is hole-doped single crystals, the thinnest film is not distinguishably better than it, and no measurement supports the proposed mechanisms.

**In plain language.** The authors measured how well thin tin sulfide films turn heat into electricity. The measurements show real differences between the films. But the key score combines measurements taken in different directions, and the comparison with ordinary material is not like for like. The explanations offered for the improvement were not tested.

## 2. What the paper establishes

- Four sputtered films containing Sn and S were measured from 300 to 600 K. All show positive Seebeck coefficients (B-01) that rise overall with temperature (B-07), and conductivity that falls (C-03).
- In the plotted values S is higher in thicker films, saturating above 616 nm (B-04, B-11), and above the cited comparator for most film and temperature points (B-02). Conductivity is below the comparator (C-01).
- PF is arithmetically consistent with S and sigma, and the quoted values match the figures (C-06, C-07, C-08).
- Thermal conductivity falls with temperature in every film (D-05), consistent with phonon-phonon scattering (D-06). The electronic part is small, about 6-14% on a Wiedemann-Franz estimate (D-02).
- In-plane power factor of the 616 and 813 nm films is nominally above the cited crystal curve at all seven temperatures (E-05, in that narrower form).
- ZT as plotted rises with temperature and differs between films (E-08, E-09). These are nominal values (see I-1).
- TDTR is a suitable technique for thin films (A-05), and fits to the two thicker films follow the data closely.
- Background: Eq. (4) direction of the trend (B-06) and SnS as a promising thermoelectric (F-04) stand.

## 3. Main problems

### 3.1 Critical

#### I-1: ZT combines transport along different directions (E-06, E-10)

ZEM-3 probes sit on the film, so S and sigma are in-plane (Sec. 2). TDTR with usual spot sizes is mainly sensitive to through-plane kappa [C-004]. Fig. 1c,d show columnar grains, and calculated SnS lattice kappa differs by 40-60% between the crystal's layer-normal and in-layer directions [C-003]. The paper states no direction and shows no evidence of isotropy. Calculation: ZT(in-plane) = ZT(reported) x kappa_through/kappa_in. Speculative example: if in-plane kappa were 1.5 times larger, 1.01 would become 0.67. If the films are isotropic, nothing changes; the result is linear in that ratio. Columnar grains could also make in-plane kappa lower than through-plane, so that ZT is underestimated: the sign of the bias is unknown. Severity is Critical because the reported ZT, including 1.01 and "1.5-fold", is not established as a property of the film in any direction. Settled by in-plane kappa on the same films (beam-offset TDTR or 3-omega) plus XRD texture.

#### I-2: The comparison with bulk does not show a low-dimensional gain (E-07; also E-05 and B-03, both Major)

The comparator [32] is hole-doped SnS crystals [C-001], not the "undoped bulk SnS" of Sec. 3. Against it, the 82 nm film has 14-26% lower PF at every temperature and ZT only 2-16% higher, within the roughly 10% kappa error bars at most points. The 199 nm film is 15-33% higher in ZT from 300 to 500 K but only 4-8% at 550-600 K, with PF below the curve at 300, 550 and 600 K. The 616 and 813 nm films are above it at every temperature (ZT 10-53%, PF about 9-47%, nominal). So "All four ... markedly superior" holds only in the narrower form that the two thickest films have a higher PF than this crystal curve (E-05, Major). The causal statement that low-dimensionalization boosts performance is not shown: within the paper's own series, thinner films do not perform better (82 nm has the lowest PF, and the thickest two have the highest ZT at 500-600 K), and no matched thick or bulk reference exists. Resolved by such a reference measured the same way, with uncertainties.

#### I-3: The mechanisms are asserted, not tested (E-01, E-02, B-10; also C-10, B-05, C-02, Major)

No carrier concentration, mobility, grain size, band gap, DOS or barrier measurement is reported. Quantum confinement: the paper's reference [18] finds power-factor enhancement only when the confining length is below the thermal de Broglie wavelength [C-002], about 4-10 nm for m* of 0.2-1 m0 at 300 K (calculation), against films of 82-813 nm. Energy filtering: no barrier, grain-size or mobility data are given, and the bulk crystal's S rises with T more steeply than any film, so the rise needs no filtering. A lower hole concentration in the films than in the doped crystal would give both higher S and lower sigma (speculation; Hall data would falsify it if n is equal or higher in the films). The same missing data leave the explanations for S(thickness), low sigma and the "break the trade-off" statement untested. Quantum-dot-like localized states (F-03, Minor) have no source or measurement.

### 3.2 Major

#### I-4: Film thickness and identity are not secured (A-01, A-03)

In Fig. 1 the drawn 100 nm scale bars disagree with the dimension labels: measured on the embedded image, the bars give about 106, 158, 550 and 830 nm for films labelled 82, 199, 616 and 813 nm (about 5% reading uncertainty). Panels (a) and (b) have equal-length bars but labels implying scales 1.6 apart. Within each panel the labels agree with one another, so the bars may be the error; the paper does not let a reader tell. The thickness also sets the Al transducer and film inputs to TDTR. No XRD, Raman, composition ratio, substrate or deposition recipe is given, so the SnS phase is assumed. Original SEM data and phase identification would settle both.

#### I-5: The thermal interpretation goes beyond the data (D-03, D-04, D-07, D-08, E-03)

Thin films do have lower kappa at 300 K than the comparator, but the thick films match it from 500 K, and the directions differ. The mean-free-path spectrum quoted (10-300 nm, peaks 50-150 nm) from [56], which could not be read, conflicts with a first-principles study finding 1-30 nm for SnS [C-003]; if the latter is right, film boundaries at 82 nm remove little heat conduction. Grain size, texture and interface resistance are unmeasured, so the cause of the thickness trend is open. The added phonon scattering named in the abstract is plausible but untested.

#### I-6: The TDTR fits alone do not validate kappa (D-01)

Modulation frequency, spot size, layer properties, fitted parameters and sensitivities are not given; only four of seven temperatures are shown, and the thin-film data are noisy. A close fit does not show that kappa is uniquely determined.

## 4. Minor and cosmetic points

- B-08: the text says the 82 nm rise slows and the 199 nm film declines after 550 K. In Fig. 3 the 82 nm film rises fastest from 550 to 600 K (13 uV/K against 4-6 before), and the 199 nm film dips from 500 to 550 K and rises again. Sec. 4 states only that S rises with T, which stands.
- B-09: the bipolar explanation addresses a trend that is not there, and the roughly 1.2 eV gap [C-006] argues against it at 600 K. It should be withdrawn.
- F-03: quantum-dot-like localized states have no source or measurement.
- A-02: EDS maps only; no spectrum or Sn:S ratio.
- A-04: Eq. (3) lacks division by the sensitivity to kappa and gives no inputs.
- A-06: ZEM-3 performance on these films cannot be judged.
- B-12: the thick films resemble each other, not the bulk comparator.
- C-04: phonon-limited mobility is plausible but n(T) is unmeasured.
- C-05: the 616 nm film's sensitivity to T is nearly tied with 199 and 813 nm.
- C-09: the 199 nm PF is below the comparator at 300, 550 and 600 K.
- D-09: thick films are 12-15% below the comparator at 300 K.
- E-04: the factor T, which doubles over the range, is left out of the ZT explanation.
- E-11: no theory or framework is developed.
- F-01: the cited source could not be checked. F-02: the source concerns microcrystalline silicon. F-05: background without a source.
- Sec. 3 calls the 813 nm film "800 nm". The footnote and DOI line print different DOIs.
- Eq. (4) is a degenerate-limit formula; S above about 172 uV/K suggests it should not be used quantitatively here.

## 6. References

[32] supplies the comparator but describes hole-doped crystals [C-001]. [18] does not support confinement at these thicknesses [C-002]. [56], the sole source of the mean-free-path spectrum, could not be read [C-009]. [31] concerns YbB6 [C-007] and [45] cold metals [C-016]; neither says anything about SnS films. [37] supports the grain-boundary state statement only for microcrystalline silicon [C-015]. [8] supports the SnS promise statement [C-006]. [9], on SnTe films, has an abstract that does not settle the filtering point [C-008]. Several further references concern other materials by title ([35], [38], [41], [53], [55], [57], [59]); they were not read. Record lookup found year differences for [6] and [7], an article-number difference for [45], [1] not found, and a published correction on [16] that no claim depends on. No retraction was found.

## 7. Methods

Sound: PF and ZT arithmetic; TDTR is an appropriate technique; kappa carries error bars; fits are good for thick films. Gaps: transport direction (the largest), TDTR inputs, film phase and thickness, substrate control, carrier data, a matched comparator, replication and uncertainty on S, sigma, PF and ZT. With assumed 5% on S and sigma and 9% on kappa, ZT uncertainty is about 14% (calculation; 10-18% for S and sigma of 2-7%). No data statement is given.

## 8. What would settle the open questions

The smallest set for the Critical findings is items 1-3.

1. In-plane kappa (or through-plane S and sigma) on the same films, with XRD texture.
2. A matched bulk or thick reference measured the same way, and repeat films with an uncertainty budget.
3. Hall n and mobility against T for all films, with a Pisarenko analysis, to test filtering and the thickness trend.
4. Original SEM files or profilometry, and XRD or Raman with a Sn:S ratio.
5. TDTR parameter table, sensitivities and fitted interface conductances.
6. Grain-size statistics, compared with a phonon accumulation function for SnS.
7. Correct the Sec. 3 description of Fig. 3 and the comparator.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: thicknesses 82, 199, 616, 813 nm | established in part |
| A-03: SnS films prepared by sputtering | established in part |
| B-10: S rises due to energy filtering | not established |
| E-01: enhancement from quantum confinement | not established |
| E-02: enhancement from energy filtering | not established |
| E-03: enhancement from intensified phonon scattering | established in part |
| E-05: all four films markedly beat bulk | established in part (two thickest films, PF, against doped crystals) |
| E-06: ZT 1.01 at 550 K, 1.5 times bulk | not established |
| E-07: low dimensionality boosts performance | not established |
| E-08: ZT depends on thickness and temperature | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Film thicknesses | 1 | Partially Supported | Major | Medium |
| A-02 | EDS composition | 1 | Partially Supported | Minor | High |
| A-03 | SnS films by sputtering | 2 | Partially Supported | Major | High |
| A-04 | TDTR error formula | 1 | Partially Supported | Minor | Medium |
| A-05 | TDTR capability | 1 | Supported | none | Medium |
| A-06 | ZEM-3 precision | 1 | Cannot Evaluate | Minor | Medium |
| B-01 | p-type conduction | 1 | Supported | none | Medium |
| B-02 | Films above bulk S | 2 | Supported | none | Medium |
| B-03 | Comparator is undoped bulk | 1 | Contradicted | Major | High |
| B-04 | S rises with thickness | 2 | Supported | none | Medium |
| B-05 | Carrier concentration explains S(d) | 2 | Unsupported | Major | High |
| B-06 | S falls with n | 1 | Supported | none | High |
| B-07 | S rises with T | 1 | Supported | none | High |
| B-08 | 82 slows, 199 declines after 550 K | 1 | Contradicted | Minor | High |
| B-09 | Bipolar effect | 2 | Unsupported | Minor | High |
| B-10 | S rise due to energy filtering | 2 | Unsupported | Critical | High |
| B-11 | 616 nm maximum | 1 | Supported | none | High |
| B-12 | Thick films like bulk | 2 | Unsupported | Minor | High |
| C-01 | sigma below bulk | 1 | Supported | none | High |
| C-02 | Cause of low sigma | 2 | Unsupported | Major | High |
| C-03 | Metal-like sigma(T) | 1 | Supported | none | High |
| C-04 | Phonon scattering lowers mobility | 1 | Partially Supported | Minor | Medium |
| C-05 | 616 most sensitive | 1 | Partially Supported | Minor | High |
| C-06 | 82 and 199 PF minima | 1 | Supported | none | High |
| C-07 | 800 nm PF at 500 K | 1 | Supported | none | High |
| C-08 | PF non-monotonicity | 1 | Supported | none | Medium |
| C-09 | PF above bulk | 2 | Partially Supported | Minor | High |
| C-10 | Filtering breaks trade-off | 3 | Unsupported | Major | High |
| D-01 | TDTR fits | 2 | Partially Supported | Major | Medium |
| D-02 | Small electronic kappa | 1 | Supported | none | Medium |
| D-03 | kappa below bulk, falls with d | 2 | Partially Supported | Major | High |
| D-04 | Phonon size effect | 2 | Unsupported | Major | Medium |
| D-05 | kappa falls with T | 1 | Supported | none | High |
| D-06 | Phonon-phonon scattering | 1 | Supported | none | Medium |
| D-07 | Literature MFP spectrum | 2 | Contradicted | Major | Medium |
| D-08 | Truncation at 82 nm | 2 | Unsupported | Major | Medium |
| D-09 | Thick films near bulk | 1 | Partially Supported | Minor | Medium |
| E-01 | Quantum confinement | 3 | Unsupported | Critical | High |
| E-02 | Energy filtering | 2 | Unsupported | Critical | High |
| E-03 | Intensified phonon scattering | 2 | Partially Supported | Major | Medium |
| E-04 | kappa decline drives ZT | 1 | Partially Supported | Minor | High |
| E-05 | All four beat bulk | 3 | Partially Supported | Major | High |
| E-06 | ZT 1.01 and 1.5 times bulk | 3 | Unsupported | Critical | Medium |
| E-07 | Low dimensionality boosts ZT | 3 | Unsupported | Critical | High |
| E-08 | ZT depends on d and T | 1 | Supported | none | Medium |
| E-09 | ZT rises with T | 1 | Supported | none | High |
| E-10 | ZT about 0.9 at high T | 2 | Partially Supported | Major | Medium |
| E-11 | Theory and framework | 2 | Unsupported | Minor | High |
| F-01 | Microstructure and DOS | 1 | Cannot Evaluate | Minor | Low |
| F-02 | Boundary disorder shifts DOS | 1 | Partially Supported | Minor | Medium |
| F-03 | Localized states act as quantum dots | 3 | Unsupported | Minor | High |
| F-04 | SnS intrinsic promise | 1 | Supported | none | Medium |
| F-05 | Bulk limits | 1 | Cannot Evaluate | Minor | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | He W K et al., High thermoelectric performance in low-cost SnS0.91Se0.09 crystals, Science 365, 1418 (2019) | abstract | confirmed |
| C-002 | Hung N T, Hasdeo E H, Nugraha A R T, Dresselhaus M S, Saito R, Quantum Effects in the Thermoelectric Power Factor of Low-Dimensional Semiconductors, Phys. Rev. Lett. 117, 036602 (2016) | full_text | confirmed |
| C-003 | Guo R, Wang X, Kuang Y, Huang B, First-principles study of anisotropic thermoelectric transport properties of IV-VI semiconductor compounds SnSe and SnS, arXiv:1505.02601 (2015) | full_text | confirmed |
| C-004 | Jiang P, Qian X, Yang R, Tutorial: Time-domain thermoreflectance (TDTR) for thermal property characterization of bulk and thin film materials, arXiv:1807.01258 (2018) | full_text | confirmed |
| C-005 | Kim H S, Gibbs Z M, Tang Y, Wang H, Snyder G J, Characterization of Lorenz number with Seebeck coefficient measurement, APL Materials 3, 041506 (2015) | abstract | confirmed |
| C-006 | Tan Q, Zhao L D, Li J F, Wu C F, Wei T R, Xing Z B, Kanatzidis M G, Thermoelectrics with earth abundant elements: low thermal conductivity and high thermopower in doped SnS, J. Mater. Chem. A 2, 17302 (2014) | abstract | confirmed |
| C-007 | Kaymura K, Takeda M, Thermoelectric and electrical properties of p-type YbB6, IOP Conf. Ser. Mater. Sci. Eng. 20, 012007 (2011) | abstract | confirmed |
| C-008 | Zhu J, Fan X H, Zhang K W, Zhou J, Tang D W, Thermoelectric performance of SnTe nano-films depending on thickness, doping concentration and temperature, Mater. Res. Lett. 12, 140 (2024) | abstract | confirmed |
| C-009 | Li W T, Yang C X, Suppressed thermal conductivity of bilayer SnS: A comparative study among the monolayer, bilayer and bulk SnS, Physica E 145, 115521 (2023) | metadata | unverified |
| C-010 | Meng X F et al., Grain Boundary Engineering for Achieving High Thermoelectric Performance in n-Type Skutterudites, Adv. Energy Mater. 7, 1602582 (2017) | abstract | confirmed |
| C-011 | Kulovits A, Zhong R, Wiezorek J M K, Leonard J P, Electron microscopy of geometrically confined copper thin films after rapid lateral solidification, Thin Solid Films 517, 3629 (2009) | metadata | unverified |
| C-012 | Ding Y W et al., Effect of lattice defects on electronic structure and thermoelectric properties of two-dimensional WS2 materials, Mater. Today Commun. 37, 107449 (2023) | metadata | unverified |
| C-013 | Gong J J et al., Investigation of the bipolar effect in the thermoelectric material CaMg2Bi2 using a first-principles study, Phys. Chem. Chem. Phys. 18, 16566 (2016) | abstract | confirmed |
| C-014 | Selestina A et al., Enhanced thermoelectric power factor of Se-doped SnS nanostructures for flexible thermoelectric applications, J. Mater. Sci. Mater. Electron. 34, 255 (2023) | metadata | unverified |
| C-015 | Peng W B et al., Gap states and microstructure of microcrystalline silicon thin films, Acta Phys. Sin. 58, 5716 (2009) | abstract | confirmed |
| C-016 | Zhang L, Liu F, High-throughput approach to explore cold metals for electronic and thermoelectric devices, npj Comput. Mater. 10 (2024) | abstract | confirmed |

## Appendix C: Limits of this review

- He et al. [32] was read only as an abstract; its crystal direction and data values were not checked against the plotted curve.
- [56], [35], [41] and [30] were confirmed only as records. Publisher sites, SSRN and PubMed were blocked. Most other references were checked as records only.
- The journal (Chinese) version was not compared with this translation.
- Values were read from figure images; no data files exist. Scale-bar measurements assume the bars are drawn to mark 100 nm.
- The anisotropy and mean-free-path benchmarks are calculations, not measurements on these films.
