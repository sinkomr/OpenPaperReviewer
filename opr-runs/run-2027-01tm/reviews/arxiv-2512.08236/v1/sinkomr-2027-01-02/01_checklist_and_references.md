# Phase 1: Checklist and reference triage

## A. Checklist

Core cards: all seven apply. Dropped: C-CONTROLS 2 (blinding/randomization) as not applicable to magnetotransport; C-AVAILABILITY 2 applies only to the fitting detail.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data available or only on request? | C-AVAILABILITY | p. 9 |
| P-2 | Is the analysis (ρ→σ, Hall subtraction, fits) described well enough to repeat? | C-AVAILABILITY, C-PROCESSING | Figs. 3, 5 |
| P-3 | Do derived quantities carry propagated uncertainties? | C-UNCERTAINTY | Figs. 3c, 4b, 5b |
| P-4 | Is there a control where each effect should be absent? | C-CONTROLS | AHE, NMR |
| P-5 | Are the ordinary alternatives tested by measurement? | C-CONTROLS | AHE, NMR, high-field fall |
| P-6 | Are raw data shown beside processed data? | C-PROCESSING | Fig. 3b |
| P-7 | Do fitted parameters survive other reasonable fit choices? | C-PROCESSING | Eqs. 1, 3 |
| P-8 | Is the evidence strong enough for the tier-3 claims? | C-EVIDENCE | abstract |
| P-9 | Do independent measurements support each headline? | C-EVIDENCE | all |
| P-10 | Do values agree across figures, text and methods? | C-CONSISTENCY | all |
| P-11 | Can quoted numbers be recomputed? | C-CONSISTENCY | pp. 4-9 |
| P-12 | Number of crystals behind each result stated? | C-STATISTICS | all |
| P-13 | Longitudinal NMR: are current jetting and inhomogeneity excluded (squeeze test, contact geometry)? Benchmark: Liang et al. 2018 (arXiv:1802.01544); Arnold et al. 2016 (arXiv:1506.06577). | ad hoc (magnetotransport) | Figs. 4a, 5a |
| P-14 | Is the chiral-anomaly field dependence the expected one for the regime (B² semiclassical, B quantum limit)? Benchmark: Son & Spivak 2013 (ref. 9). | ad hoc (magnetotransport) | Fig. 5a |
| P-15 | Is a field-induced gap obtained from temperature dependence at fixed field? Benchmark: Ramshaw et al. 2018 (ref. 20); Zhang et al. 2017 (ref. 18). | ad hoc (high-field transport) | Fig. 5b |
| P-16 | Is AHE scaling analysed with enough range to fix exponent and intercept? Benchmark: Onoda et al. 2006 (ref. 41); Miyasato et al. 2007 (ref. 42). | ad hoc (anomalous Hall) | Fig. 3c |
| P-17 | Is the SdH frequency consistent with the Fermi surface from ARPES and calculation? Benchmark: Onsager relation (textbook). | ad hoc (quantum oscillations), benchmark unverified judgement | Fig. 4b |
| P-18 | Are the topological charges assigned to nodes consistent with their dimensionality? Benchmark: Fang et al. 2016 (arXiv:1609.05414); Burkov et al. 2011 (arXiv:1110.1089). | ad hoc (topological band theory) | Figs. 4c-e |

Techniques with ad hoc items: magnetoresistance, high-field transport, anomalous Hall scaling, quantum oscillations, topological band theory. None for ARPES, STEM, XRD, KPFM.

## B. Reference triage

Record check: `verify_citations.py` on the 58 references that carry a DOI on the publisher's page (DOIs taken from that page): all 58 match, no notices reported. Refs. 12, 30 and 36 had no DOI there: not checked.

| Ref | Role | Where cited | Priority |
|---|---|---|---|
| 18 Zhang, TaP tunnelling | basis of magnetic-tunnelling criterion | pp. 2, 7 | high |
| 19 Kim, Ryoo, Park | theory: anomaly with B ⊥ Δk; 1/lB criterion | pp. 6, 7 | high |
| 20 Ramshaw, TaAs | source of Eq. (3) and criterion | p. 7 | high |
| 21 Zhong, Bi4(Br1-xIx)4 phases | sole outside support for the critical composition | pp. 2, 3 | high |
| 10 Vu, Bi-Sb | comparison g = 77.5 | p. 9 | medium |
| 41, 42 Onoda; Miyasato | basis of 1.6 scaling | p. 4 | high |
| 43 Ma, WTe2 nonlinear Hall | support for 0.5-intercept convention; nonlinear Hall | p. 5, p. 8 | medium |
| 9 Son & Spivak | basis of Eq. (2) | p. 6 | high |
| 54 Breunig | support: charge-puddle NMR is isotropic | p. 6 | medium |
| 7 Liang, ZrTe5; 13 Tang | background/comparison | pp. 2, 5 | medium |

Background, low priority (records match unless noted): 1-6, 8, 11, 14-17, 22-35, 37-40, 44-53, 55-61; 12, 30, 36 not checked.

Incomplete or placeholder citations: none found.

Relevant work not cited: Arnold et al., Nat. Commun. 7, 11615 (2016), and Liang et al., Phys. Rev. X 8, 031002 (2018), on current jetting in longitudinal magnetoresistance; a reader would expect the test to be addressed for any longitudinal NMR claim.
