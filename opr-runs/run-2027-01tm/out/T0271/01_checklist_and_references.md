# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards (all seven apply).

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data available in a usable form? | C-AVAILABILITY | p. 12 |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY | Figs. 2-4 |
| P-3 | Do headline quantities carry uncertainties, propagated? | C-UNCERTAINTY | Table 1, Figs. 2-4 |
| P-4 | Are calibrations described (moment, contact geometry)? | C-UNCERTAINTY | p. 4 |
| P-5 | Is there a comparison in which the effect should be absent? | C-CONTROLS | end members |
| P-6 | Are ordinary alternatives to each headline reading tested by measurement? | C-CONTROLS | Secs. 4A, 5 |
| P-7 | Are processing steps (OHE subtraction, fits, symmetrization) described? | C-PROCESSING | Figs. 2e, 3 |
| P-8 | Do conclusions survive other processing choices? | C-PROCESSING | Figs. 2e, 3 |
| P-9 | Is evidence in proportion to each claim, with independent lines? | C-EVIDENCE | abstract |
| P-10 | Does each concluding statement trace to a result with the same scope? | C-EVIDENCE | Sec. 5 |
| P-11 | Do values lie beyond established limits or others' values unremarked? | C-EVIDENCE | Figs. S2, S6 |
| P-12 | Same samples and values everywhere? | C-CONSISTENCY | whole paper |
| P-13 | Can derived numbers be recomputed? | C-CONSISTENCY | Table 1, Eqs. 3-4 |
| P-14 | Do figures show what the text says? | C-CONSISTENCY | all figures |
| P-15 | Do separate measurements show separate data? | C-CONSISTENCY | Figs. 2-4, S |
| P-16 | Number of independent samples stated? | C-STATISTICS | p. 4 |
| P-17 | Is scatter consistent with the measurement? | C-STATISTICS | Figs. 2e, S6 |

Dropped: the blinding part of the controls card (not meaningful here); effect-size/threshold and stopping-rule parts of the statistics card.

Techniques used: powder XRD with Rietveld refinement, SQUID-type magnetometry, resistivity/MR, Hall effect, DFT. Ad hoc items were written for XRD/sample, magnetometry, and Hall/AHE.

| Item | Question | Source | Benchmark |
|---|---|---|---|
| P-18 | Is the composition measured and In/Sn order determined by a method that can separate In from Sn (neutron or Mössbauer)? | ad hoc | Corps et al. 2015 [C-002] |
| P-19 | Is a ferromagnetic secondary phase excluded (high-field subtraction, M(T) above 300 K, microscopy)? | ad hoc | unverified judgement |
| P-20 | Is "antiferromagnetic" or "glassy" established by AC susceptibility, Curie-Weiss analysis or a microscopic probe? | ad hoc | Guguchia et al. 2021 used µSR [C-003] |
| P-21 | Is the AHE mechanism assigned from a σxy-σxx scaling with the regime boundaries of the review literature? | ad hoc | Nagaosa et al. 2010 [C-005] |
| P-22 | Is the data compared with earlier measurements on the same composition? | ad hoc | Zhou et al. 2020 [C-001] |

## Part B: Reference triage

The paper gives no DOIs or arXiv identifiers. Main list [1]-[28], supplementary list (1)-(8).

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [6] Liu et al. 2018 | comparison values (AHE angle 20 %, Co3Sn2S2) | pp. 2, 9 | matches (doi:10.1038/s41567-018-0234-5) | none found | high |
| [19] Guguchia et al. 2021 (also [7]) | x = 1 ground state; agreement claim | pp. 3, 6 | matches (doi:10.1038/s41535-021-00352-3); the list gives volume/article as "50, 6" in [7] and "6, 50" in [19] | none found | high |
| [26] Takahashi et al. 2018 | sole support for impurity-scattering attribution | p. 9 | matches (doi:10.1126/sciadv.aar7880) | none found | high |
| [25] Nagaosa et al. 2010 | AHE framework | pp. 7-8 | matches (doi:10.1103/RevModPhys.82.1539) | none found | high |
| [27] Saadi et al. 2020 | DFT agreement; Co3In2S2 | p. 9 | matches (doi:10.1140/epjb/e2020-10253-8) | none found | medium |
| [28] Woods-Robinson dataset | DFT agreement | p. 9 | not checked | not checked | medium |
| [18] Thakur et al. 2020 | Ni-substitution background | p. 3 | matches (doi:10.1021/acs.chemmater.9b05009) | none found | low |
| [23] Kar & Thirupathaiah 2022 | form of Eq. (1) | p. 7 | DOI found by title: 10.1016/j.matpr.2022.04.887 | not checked | low |
| [24] Xu et al. 2021 | Kohler-rule remark | p. 7 | matches (doi:10.1103/PhysRevX.11.041029) | none found | low |

Background, low priority, not checked (no identifier given): [1]-[5], [8]-[17], [20]-[22], supplementary (1)-(8) other than repeats of the above. [7] and [19] are the same work listed twice.

Incomplete citations: none found as placeholders. Reference [28] is a dataset on optical properties of many semiconductors, cited for a band-structure result.

Relevant work not cited:

- Corps et al., Chem. Mater. 27, 3946 (2015), doi:10.1021/acs.chemmater.5b00801 [C-002]: neutron diffraction and Mössbauer on the same series, reporting In site preference and a metal-semiconductor-metal transition.
- Zhou et al., arXiv:2003.02412 [C-001]: magnetization, resistivity and AHE of Co3Sn2-xInxS2 single crystals up to x = 1.
