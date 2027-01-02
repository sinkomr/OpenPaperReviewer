# Review of "Electrically tunable interfacial thermal conduction via electronic structure engineering in Au/Bi1-xSbx topological insulators"

| | |
|---|---|
| Paper | arXiv:2607.02899v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports the thermal conductance G of Au / Bi1-xSbx junctions against temperature and bias current, and attributes percent-level features to topological interface states. The measurements show small features in the x = 11% and 13% samples that two control samples do not show, and they are worth following up. The attribution does not hold. The x = 3% control is expected to carry nearly the same surface bands as the other crystals. An oxide layer that blocks electrons barely lowers G and at high temperature raises it. The paper's model equations do not reproduce the temperature or current behaviour.

**In plain language.** The authors measured how easily heat crosses from a gold film into a special crystal, and found that it changes slightly with temperature and electric current. The changes are a few percent and were seen once per sample. The explanation offered, that unusual electron states at the boundary cause them, is not demonstrated.

## 2. What the paper establishes

- The crystals have the expected transport and surface-band behaviour (A-01, A-02, A-05, B-01, B-03).
- FDTR phase signals repeat well at fixed conditions (C-01), and bulk Joule power is too small to produce a peaked current response (C-04).
- G(j) is flat at high temperature (F-10) and no current dependence was found in the x = 3% crystal. Below about 110 K, single sweeps on the x = 11% and 13% junctions show a peaked, roughly even dependence on current of 1-5% (F-01).
- G(T) of those junctions shows a local dip of 2-3% near 120-130 K (D-01). Neither control shows it; both rise monotonically (D-04).

## 3. Main problems

### 3.1 Critical

#### I-1: The controls do not isolate topological interface states (D-06, F-08, D-05)

Ref. 47, cited by the paper, finds the Bi(111) surface bands almost unchanged from x = 0 to 0.16 [C-001], and pure Bi has such a surface Fermi surface [C-013]. The x = 3% "trivial" control therefore differs in topology and bulk properties but not, as far as the literature shows, in the surface bands the model uses. The 10 nm oxide changes bonding, growth and phonon matching as well as electron transfer. No current sweep is shown on the oxide sample. A composition series at matched bulk properties, or surface-state removal at fixed composition, would decide.

#### I-2: Direct evidence for interface states is not provided (G-01)

The interface states are not observed; photoemission is on a bare cleaved surface. The inference runs through the controls of I-1 and the mechanisms of I-3 and I-4. Theory the paper cites indicates that a good metal contact replaces the Dirac cone with a continuum [C-003].

#### I-3: The thermal mechanism does not follow from the paper's numbers (E-04)

Eqs. (2)-(4) are linear in T and predict a 33% rise from 90 to 120 K, against about -1% and +4% measured. The band-edge occupation changes smoothly (9.5% to 18%). The x = 13% gap is a third smaller than that of x = 11%, yet its dip is not at lower temperature. A calculated G(T) for both compositions would be needed.

#### I-4: The electrical mechanism cannot give the observed response (F-06, F-07, F-05)

A quasi-Fermi shift changes sign with current, so to first order it changes G oddly in j, while the data are roughly even. From the paper's own Eqs. (3)-(4) and masses, the S1' change is 0.82 MW m-2 K-1 (not 0.34) and S2 gives -1.48, a net -0.66 against +0.118 observed. The WKB probability is 18.5% at zero bias and 21% at the peak, so it provides no threshold, and needs an unstated mass of about 1.2 me. A calculation of G(j,T) that is even in j and peaks where observed is needed.

### 3.2 Major

#### I-5: Transport is not shown to be electron-dominated (E-01)

With the oxide, G is 0.91 of the bare value at 91 K and 1.06 at 270 K (Fig. 4B-C). A series electron-blocking layer cannot raise G if electrons carried most of it and nothing else changed. A phonon calculation and interlayer series would settle the split.

#### I-6: The model and its inputs (E-02, E-03, E-05, E-06)

Surface pockets are given a 3D bulk density of states (E-02). The predicted parallel channels total about 23 MW m-2 K-1 against 7.5-8.5 measured (E-03). The T-band explanation above 220 K has no estimate, and the x = 3% control also steepens there (E-05). The cited Au/Bi2Se3 study does not support using bare meV-scale parameters at this buried contact (E-06) [C-004].

#### I-7: Small features, limited replication and uncertainty (C-02, D-01, F-01, F-02)

The features are 1-5% with one film per crystal. Repeatability at fixed conditions does not show that input errors cancel across temperature (C-02). The dip is visible but unreplicated (D-01). The current response is from single sweeps with sparse error bars and one asymmetric curve (F-01), and reversibility is not tested (F-02).

![Fig. 4B and 4C of the paper](figures/fig4bc.png)

*What to look at: the oxide-interlayer sample (C, red) lies above the bare x = 13% junction (B, blue) at high temperature; dips in B are small. From Fig. 4 of Kim et al., arXiv:2607.02899v1; cropped from the page, no other change.*

#### I-8: Application outlook (G-04)

A 1-5% effect below about 110 K, not shown reversible, is a weak basis for thermal management. Bias tuning of interfacial G by up to about 19% at 300 K has been reported in another junction type [C-010].

## 4. Minor and cosmetic points

- Gap values are quoted without fit range or uncertainty (A-03).
- Effective masses are quoted to 0.6-1.6% with no fits shown (B-02).
- The voltage used for qV spans the junction, but its junction share is not separated from film, spreading and contact drops (F-04).
- The composition uniformity rests on ref. 55, which could not be read (A-04).
- Fig. S5 sensitivity crosses zero near 3.4 MHz, contrary to the text (C-03).
- The caption's "2% larger below 120 K" is contradicted by Fig. 4B; the averages are about 1% lower (D-02).
- The two TI curves are similar in outline, not nearly identical (D-03).
- The shift of the peak with temperature is not strictly systematic for x = 13% (F-03).
- Fig. 7A mobility is ten times below Fig. 2A (F-09).
- Fig. 7 panels C and D are swapped relative to the caption (F-10); Fig. 2D's unit should be W m-1 K-1 (A-05).
- Graphene papers are cited for topological surface conduction (G-02), and a 1961 Wiedemann-Franz theory paper for thin TI films (G-03).

## 6. References

Refs. 45 and 47 support their use; 47 also undercuts the x = 3% control. Refs. 53 and 65 support only a narrower statement. Ref. 38 does not support its use; ref. 40 does not belong. Refs. 55 and 63 could be read only as abstracts. Ref. 3 carries a published correction [C-017]; its abstract reports typographical errors in a value for Ta, which nothing here uses.

## 7. Methods

Sound: fixed-condition repeatability, bulk characterization, null sweeps at high temperature. Gaps: FDTR heating and uncertainty budget, junction-voltage measurement, controls and replication, undisplayed ARPES fits, Fig. 6 readability.

## 8. What would settle the open questions

Smallest set for the Critical findings: (1) and (2), with (3).

1. A composition series across x = 4% at matched bulk properties, or surface-state removal at fixed x, with replicate films.
2. Repeated, randomised, cycled current sweeps with a true cross-junction voltage measurement.
3. A quantitative model of G(T, j) with 2D densities of states, all inputs listed, compared with the data.
4. Interlayer thickness series with a phonon estimate.
5. FDTR heating estimate and full uncertainty budget.
6. Data deposit and 2D replots of Fig. 6.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| G-01: direct evidence for topological interface states | not established |
| F-02: reversible current modulation | established in part |
| D-01: non-monotonic G(T) | established in part |
| F-01: symmetric, peaked G(j) | established in part |
| E-04: thermal crossover mechanism | not established |
| F-06: both responses from carrier redistribution | not established |
| D-06: controls confirm topological specificity | not established |
| G-04: route to active thermal management | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | mobility | 1 | Supported | none | Medium |
| A-02 | trivial and topological compositions | 1 | Supported | none | High |
| A-03 | Arrhenius gaps | 1 | Partially Supported | Minor | Medium |
| A-04 | composition uniformity | 1 | Cannot Evaluate | Minor | High |
| A-05 | bulk thermal conductivity trend | 1 | Supported | none | High |
| B-01 | surface states in x = 11% | 1 | Supported | none | Medium |
| B-02 | effective masses | 2 | Unsupported | Minor | Medium |
| B-03 | x = 13% surface states | 1 | Supported | none | High |
| C-01 | phase repeatability | 1 | Supported | none | Medium |
| C-02 | uncertainty of relative changes | 2 | Partially Supported | Major | Medium |
| C-03 | sensitivity of the phase to G | 1 | Partially Supported | Minor | High |
| C-04 | Joule heating | 1 | Supported | none | Medium |
| D-01 | shape of G(T) | 2 | Partially Supported | Major | Medium |
| D-02 | "2% larger below 120 K" | 1 | Contradicted | Minor | High |
| D-03 | "nearly identical behaviour" | 2 | Partially Supported | Minor | Medium |
| D-04 | controls are smooth and monotonic | 2 | Supported | none | High |
| D-05 | Al2O3 points to an electronic channel | 2 | Unsupported | Major | Medium |
| D-06 | controls confirm topological specificity | 3 | Unsupported | Critical | High |
| E-01 | electrons as primary carriers | 2 | Unsupported | Major | Medium |
| E-02 | eDMM expressions | 2 | Unsupported | Major | Medium |
| E-03 | parabolic pockets are the primary channels | 3 | Unsupported | Major | High |
| E-04 | thermal crossover mechanism | 3 | Unsupported | Critical | High |
| E-05 | T-band above 220 K | 2 | Unsupported | Major | Medium |
| E-06 | bare-surface parameters under Au | 2 | Partially Supported | Major | High |
| F-01 | symmetric, peaked G(j) | 2 | Partially Supported | Major | Medium |
| F-02 | reversible modulation | 3 | Partially Supported | Major | High |
| F-03 | peak moves with temperature | 2 | Partially Supported | Minor | Medium |
| F-04 | qV across the interface | 2 | Partially Supported | Minor | Medium |
| F-05 | predicted size of the conductance change | 2 | Contradicted | Major | High |
| F-06 | mechanism of both responses | 3 | Unsupported | Critical | High |
| F-07 | WKB probability | 2 | Unsupported | Major | High |
| F-08 | control shows TIS are required | 3 | Unsupported | Major | High |
| F-09 | bulk transport unaffected by current | 1 | Partially Supported | Minor | High |
| F-10 | flat at high temperature | 1 | Supported | none | High |
| G-01 | direct evidence for interface states | 3 | Unsupported | Critical | High |
| G-02 | graphene references for surface conduction | 1 | Unsupported | Minor | Medium |
| G-03 | thin-film enhancement | 1 | Partially Supported | Minor | Medium |
| G-04 | route to active thermal management | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Benia et al. 2015, arXiv:1412.4596 | full_text | confirmed |
| C-002 | Hsieh et al. 2008, arXiv:0902.1356 | full_text | confirmed |
| C-003 | Zhao et al. 2010, arXiv:1005.3064 | full_text | confirmed |
| C-004 | Fanetti et al. 2019, arXiv:1903.04491 | full_text | confirmed |
| C-005 | Geim and Novoselov 2007 | full_text | confirmed |
| C-006 | Gundrum et al. 2005 | abstract | confirmed |
| C-007 | Kang et al. 2023 | abstract | unverified |
| C-008 | Luo et al. 2018 | abstract | confirmed |
| C-009 | Chester and Thellung 1961 | abstract | confirmed |
| C-010 | Liu and Sun 2025, arXiv:2511.12604 | full_text | confirmed |
| C-011 | Issi 1979 | abstract | unverified |
| C-012 | Jiang, Qian, Yang 2018, arXiv:1807.01258 | full_text | confirmed |
| C-013 | Ast and Hochst 2001 | abstract | confirmed |
| C-014 | Lu et al. 2016, arXiv:1507.05745 | abstract | confirmed |
| C-015 | Baringthon et al. 2022 | abstract | unverified |
| C-016 | Pulizzi et al. 2019 | metadata | unverified |
| C-017 | Oommen and Pisana 2021, corrigendum | abstract | confirmed |

## Appendix C: Limits of this review

- The published Science Advances version was not opened; only arXiv v1 was reviewed.
- Refs. 55, 63, 40 and 64 were read only as abstracts; refs. 39, 46 (abstract only; HAL host unreachable), 67 and 69 were not read in full. Most background references were not checked.
- Refs. 45, 47, 53, 65, 38, 41 and 18 were read as preprints.
- Fig. 6 readings assume each curve's zero is the midpoint of its range. Plot readings are about +/-0.03 MW m-2 K-1 and +/-0.3 kA m-2.
- Raw data were not available.
- The review found no text in the paper addressed to a reviewer or AI system.
