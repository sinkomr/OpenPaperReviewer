# Review of "Topological Metal-Insulator Transition within the Ferromagnetic state"

| | |
|---|---|
| Paper | arXiv:2511.07625v1 |
| Notices on the paper | none found (arXiv page; publisher page of the later Nature Communications version) |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. It reviews arXiv v1. The supplement used is that of the later published article, which may differ from the v1 supplement.

## 1. Summary

The paper combines x-ray and neutron scattering on K2Cr8O16 with DFT and argues that its ferromagnetic metal-insulator transition is not a Peierls transition but a topological one, with possible axionic behaviour. The ferromagnetic order and the superlattice onset hold up. The two central conclusions do not as written. The axion argument needs Weyl points connected by the charge-density-wave vector (0.5, 0.5, 0), but the paper's own nesting vector is (0.75, 0.75, 0), which is not equivalent. The Peierls exclusion rests on not seeing a soft phonon, yet the lowest transverse branch at that wave vector was measured only at 130 K, and the supporting calculation omits the on-site interaction (U) that earlier work found necessary for the instability.

**In plain language.** This material stops conducting when cooled while staying magnetic. The paper says a new "topological" effect is responsible and rules out the usual explanation, a lattice distortion driven by the electrons. The measurements are useful, but they do not yet support either conclusion.

## 2. What the paper establishes

- Ferromagnetic k = 0 order whose moment and propagation vector show no visible change across the transition, within powder precision (A-02, narrowed).
- A superlattice intensity that appears near 102 K (E-01).
- A dominant inter-chain ferromagnetic coupling, consistent between spin-wave fits, DFT ordering and earlier theory (B-03, B-05).
- A smooth transverse acoustic branch at the measured points, with no collapsing mode seen (E-05, E-03 narrowed), and broad agreement with calculated phonons (E-07).
- Correlations are important for the insulating state, as earlier calculations showed (D-05).
- Also supported: E-11, F-01.

## 3. Main problems

### 3.1 Critical

#### I-1: Nesting at the CDW vector and the axion argument (C-05, C-06)

The paper states qCDW = (0.5, 0.5, 0) and qnest = (0.75, 0.75, 0) and calls them a close match (p. 4). Their difference, (0.25, 0.25, 0), is not a reciprocal vector of the body-centred tetragonal lattice. The inner image of the same nodes in Fig. 3b, at ±(0.125, 0.125), gives a separation of 0.25 per component, and Table S3 agrees with that image. Including the kz offset of the partners does not help. The supplement's conversion between supercell and tetragonal coordinates appears to be off by a factor of two (SM Fig. S8 caption). Read with that conversion the inner nodes would be 0.5 apart, which is probably what was meant, but it does not fit the √2 × √2 supercell or the monoclinic zone drawn in Fig. 3b. In that zone qCDW is a reciprocal vector, so it can only join nodes that fold onto the same point, and the four node clusters sit at different points. Chiralities are not given, so opposite charges within one cluster cannot be ruled out; the paper shows none. Earlier studies and SM Fig. S7 put the Fermi-surface nesting along c, not at qCDW [C-005, C-002]. Without this match there is no basis here for an axion state [C-008]. Resolution: unfolded node positions and chiralities showing k+ − k− = qCDW.

![Calculated Weyl point positions with nesting arrows](figures/fig3b_weyl_nesting.png)

*What to look at: the arrows join points at ±0.375, a separation of 0.75 per component, not 0.5. From Fig. 3b of Forslund et al., arXiv:2511.07625v1; CC BY 4.0; cropped.*

#### I-2: The transition is not shown to be topological, so neither is the claimed new class (D-02, D-06, F-02)

No measurement probes topology. In the calculation the Weyl points sit 0.1 eV above EF in a metal with other Fermi surfaces. Their removal in the insulator is asserted: no node search is shown, U changes from 0 to 4 eV together with the structure, and folding cannot annihilate nodes that are not separated by qCDW. The supplement says the computed gap was rigidly raised by 0.12 eV to reach 40 meV, which implies that the bands overlap before the shift. Resolution: both structures at matched U, without a shift, following the nodes as the distortion grows.

#### I-3: Peierls not excluded (E-04)

At q = 0.5 in transverse geometry only 130 K data exist (Fig. 4c). In the paper's favour, q = 0.45 shows no softening at any temperature (nor 0.55 at 95 K), the 130 K scan at 0.5 matches its neighbours, and the longitudinal modes at qCDW do not move. The published Peierls proposal involves dimerisation within four-chain columns with nesting along c [C-002], and a DFT+U study finds a soft mode at the point equivalent to qCDW only when U is included [C-003]; the paper does not cite that study. Charge-density waves can also form without mode softening [C-009, a different material]. What the data support: no conventional, fully softening mode at the points measured. Resolution: transverse spectra at q = 0.5 from about 150 K down to the transition, with widths and central-peak intensity.

![Transverse phonon energies versus wave vector](figures/fig4c_transverse.png)

*What to look at: at the dashed line only the orange 130 K symbols appear. From Fig. 4c of Forslund et al., arXiv:2511.07625v1; CC BY 4.0; cropped and enlarged.*

### 3.2 Major

#### I-4: "Change in band topology" is a calculated contrast only (D-01)

Supported only as: in these DFT settings the metal has band crossings above EF and the insulator has Z4 = 0.

#### I-5: Triviality from Z4 alone (D-03)

Inversion-symmetric magnetic insulators are also classified by Chern numbers and the other parity indices [C-010].

#### I-6: Gap mechanism (D-04)

Earlier work supports a gap from distortion plus U [C-002, C-003]. The orbital-degeneracy mechanism is not isolated, and the added 0.12 eV shift is not mentioned in the main text.

#### I-7: Phonon evidence on which the mechanism argument leans (E-03, E-08)

E-03: the observation must be limited to the points measured. E-08: the U = 0 metallic calculation cannot test an instability that earlier work finds only with U [C-003]; the insulating one used up to 6.4 % compression.

#### I-8: The argument about the exchange mechanism (B-04)

J ∝ t² follows from how J was computed and does not exclude double exchange. The supplement's supporting points (bond angles, equal Cr valence, unchanged J across the transition) do not decide it either; [29] finds double exchange surviving a Peierls gap [C-006].

## 4. Minor and cosmetic points

- A-01: TC = 167 K is attributed to [16], which reports 180 K.
- A-02, A-03, A-04: in-plane moment direction below TMIT unmeasured; Cm′ not excluded; 22.5° carries no uncertainty and differs from the −45° of the single-crystal refinement.
- A-05: calculated 2.1 µB not documented (SM: 1.9 µB).
- B-01, B-02: no uncertainties on J; J2 changes from 0.6 to 0.4 meV.
- C-01 to C-04: no chiralities or energies in Table S3; filling argument too strong; folded-zone degeneracy; Fig. S8 varies strongly with angle.
- B-06: [17] is indeed quasi-1D, but its 1D unit is already the four-chain column, so finding that column does not argue against it. The Peierls exclusion rests on the phonons, not on this.
- E-02: "no temperature dependence", although the peak moves by 0.35 meV (SM Fig. S2), comparable to the instrumental uncertainty (SM S1).
- E-06: longitudinal acoustic linearity rests on two points, one with a large error bar.
- E-09: the cited Fig. S11(e) shows the monoclinic phonons harder, not softer, and higher entropy favours the high-temperature phase. The sentence needs correcting; no conclusion rests on it.
- E-10: [29] predicts antiferromagnetism for strong dimerisation and itself suggests this for the pressure data, so the pressure result does not argue against a Peierls picture.
- Text gives h = 4.45 where Fig. 4a has 0.45; "DFPT" versus finite displacement; "YbPb" for YbPd.

## 6. References

[19] supports its use. [11] supports the general statement, but its conditions are not met here. [16] supports TMIT but not TC. [17] is quasi-1D as the paper says, but the inference drawn against it does not follow. [29] does not support the inference drawn. [37] supports the antiferromagnetic phase, not the inference. [38] supports the valence statement and concludes Peierls; it and [16] were read as abstracts only.

## 7. Methods

Neutron diffraction is sound for the order and moment. IXS covers both polarisations but misses the decisive points. The electronic calculations mix U values and apply a gap shift; the phonon calculations do not use the setting in which an instability was reported. Inputs and data are not deposited.

## 8. What would settle the open questions

Smallest set for the Critical findings:

1. Unfolded Weyl node positions and chiralities against qCDW.
2. Transverse IXS and central-peak intensity at q = 0.5 through the transition.
3. DFT+U phonons and bands for both structures at matched U, without a shift, with node tracking.

Also: all topological indices; a transport or spectroscopic probe of topology; uncertainties on J.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| D-01: MIT with change in band topology | established in part |
| D-02: Weyl points removed by symmetry reduction | not established |
| C-05: nodes nested by qCDW | contradicted |
| C-06: potential axionic properties | not established |
| E-04: not Peierls | not established |
| E-03: no phonon condensation at qCDW | established in part |
| D-04: degeneracy lifting opens gap | established in part |
| D-05: correlations stabilise insulator | established |
| D-06: topological MIT | not established |
| F-02: first of a new class | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | TC 167 K, TMIT 95 K | 1 | Partially Supported | Minor | High |
| A-02 | order unchanged | 2 | Partially Supported | Minor | High |
| A-03 | C2'/m' structure | 1 | Partially Supported | Minor | High |
| A-04 | 22.5° easy axis | 2 | Partially Supported | Minor | Medium |
| A-05 | Cr moments | 1 | Cannot Evaluate | Minor | High |
| B-01 | J values | 2 | Partially Supported | Minor | Medium |
| B-02 | J unchanged at MIT | 2 | Partially Supported | Minor | Medium |
| B-03 | DFT J ordering | 1 | Supported | none | High |
| B-04 | superexchange | 2 | Unsupported | Major | Medium |
| B-05 | chimney units | 1 | Supported | none | High |
| B-06 | Peierls assumed 1D | 2 | Unsupported | Minor | Medium |
| C-01 | Weyl points | 2 | Partially Supported | Minor | Medium |
| C-02 | filling argument | 1 | Unsupported | Minor | Medium |
| C-03 | nodal planes | 2 | Partially Supported | Minor | Medium |
| C-04 | robust cross | 2 | Partially Supported | Minor | Medium |
| C-05 | nesting at qCDW | 3 | Contradicted | Critical | High |
| C-06 | axionic potential | 3 | Unsupported | Critical | High |
| D-01 | topology change | 3 | Partially Supported | Major | Medium |
| D-02 | Weyl removal | 3 | Unsupported | Critical | Medium |
| D-03 | Z4 trivial | 2 | Partially Supported | Major | High |
| D-04 | gap by degeneracy | 2 | Partially Supported | Major | High |
| D-05 | correlations | 2 | Supported | none | Medium |
| D-06 | topological MIT | 3 | Unsupported | Critical | Medium |
| E-01 | superlattice onset | 1 | Supported | none | High |
| E-02 | no T dependence | 2 | Partially Supported | Minor | Medium |
| E-03 | no condensation | 2 | Partially Supported | Major | High |
| E-04 | not Peierls | 3 | Unsupported | Critical | Medium |
| E-05 | TA linear | 1 | Supported | none | High |
| E-06 | LA linear | 1 | Partially Supported | Minor | Medium |
| E-07 | calculation vs data | 1 | Supported | none | Medium |
| E-08 | calculation corroborates | 2 | Unsupported | Major | High |
| E-09 | entropy argument | 2 | Contradicted | Minor | High |
| E-10 | pressure support | 2 | Contradicted | Minor | High |
| E-11 | valence fluctuation | 1 | Supported | none | Medium |
| F-01 | motivation | 1 | Supported | none | Medium |
| F-02 | first of class | 3 | Unsupported | Critical | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Hasegawa et al. (2009) | abstract | confirmed |
| C-002 | Toriyama et al. (2011) | full_text | confirmed |
| C-003 | Kim et al. (2014) | full_text | confirmed |
| C-004 | Bhobe et al. (2015) | abstract | confirmed |
| C-005 | Zhao et al. (2020) | full_text | confirmed |
| C-006 | Nishimoto and Ohta et al. (2012) | full_text | confirmed |
| C-007 | Forslund et al. (2019) | full_text | confirmed |
| C-008 | Wang and Zhang et al. (2013) | full_text | confirmed |
| C-009 | Subires et al. (2023) | full_text | confirmed |
| C-010 | Turner et al. (2012) | full_text | confirmed |
| C-011 | Sakamaki et al. (2009) | full_text | confirmed |

## Appendix C: Limits of this review

- The v1 supplement was not available; the published article's supplement (dated after v1) was used. The publisher's peer review file was not opened.
- [16] and [38] were read as abstracts only. [3]-[10] and other background references were not checked for content.
- No DFT calculation was rerun; the nesting finding rests on the paper's stated vectors and coordinates. Node chiralities are not given.
- No raw data are available.
- The priority ("first") claim was not searched exhaustively.
