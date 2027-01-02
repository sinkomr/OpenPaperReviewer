# Phase 1: checklist and reference triage

## Part A: checklist

Techniques behind the headline: instrumented 90° peel with side imaging; uniaxial large-strain rheology feeding a cohesive-zone model; in-situ microscopy. Ad hoc items were written for all three.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data, and a way to get them, stated? | C-AVAILABILITY | p.14 |
| P-2 | Is the analysis (image metrics, EFM integration) described well enough to redo? | C-AVAILABILITY, C-PROCESSING | pp.7–10 |
| P-3 | Do headline quantities carry stated uncertainties, propagated into Γ_EFM and fit exponents? | C-UNCERTAINTY | Figs. 11, 15, 17 |
| P-4 | Are force, scale and strain calibrations described? | C-UNCERTAINTY | §4.1 |
| P-5 | Is there a control without the claimed mechanism (unfilled matrix)? | C-CONTROLS | §2–3, §5 |
| P-6 | Are alternatives to each interpretation tested? | C-CONTROLS, C-EVIDENCE | §3, §6 |
| P-7 | Does more than one independent line support each headline claim? | C-EVIDENCE | all |
| P-8 | Are conclusions stated no more strongly than the results? | C-EVIDENCE | abstract, §7 |
| P-9 | Do values agree across text, figures and equations; can derived numbers be recomputed? | C-CONSISTENCY | all |
| P-10 | Are numbers of specimens and replicates stated, and does scatter fit the error bars? | C-STATISTICS | Figs. 11, 15, 17–19 |
| P-11 | Is the energy dissipated in the peel arm shown to be negligible, or subtracted? | ad hoc (peel): Kim & Aravas 1988, doi:10.1016/0020-7683(88)90071-6 (record only; unverified); Padhye et al., arXiv:1511.06472 | Eq. 4, §2.3 |
| P-12 | Does the stress–strain input cover the strains and strain rates to which the model is applied? | ad hoc (rheology/CZM): Chopin et al., arXiv:1807.11312 | §5 |
| P-13 | Is the model's prefactor or free parameter stated? | ad hoc (rheology/CZM): Chopin et al., arXiv:1807.11312 | §5 |
| P-14 | Is volume change measured when compressibility is claimed? | ad hoc (mechanics of voiding): unverified judgement | §3, §6 |
| P-15 | Are surface-only microscopy observations checked in the bulk? | ad hoc (microscopy): unverified judgement | §3 |

C-CONTROLS question 2 (blinding, randomisation) was dropped as not applicable in the usual sense; image metrics drawn by hand would benefit from it, noted under P-2.

## Part B: reference triage

Record checks by Crossref through `verify_citations.py`; no correction or retraction notice was reported for any matched record.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 9 Chopin 2018 | theoretical basis of Eq. 7; prefactor five | §2.2, §4, §5, §7 | matches | high (arXiv:1807.11312 read) |
| 11 Fleury thesis | sole source for morphology, DMA, rate scaling, backing elasticity, EDX | §2, §3 | not checked | high (not found) |
| 8 Villey 2017 | basis of the fibril geometry; thin-tape rate trend; V ∝ strain rate | §4–5 | matches | medium (not reachable) |
| 7 Villey 2015 | thin-tape comparison; energy-loss hypothesis | §1, §4 | matches | medium (arXiv:1505.05399 read in part) |
| 2 Creton & Ciccotti 2016 | background; thin-tape properties | §1–2 | matches | medium (not read) |
| 18 Kendall 1975 | Γ = F/b | §4.1 | matches | low |
| 26 Barquins & Ciccotti 1997 | stick-slip criterion | §5 | matches | low |
| 29 Roman 2013 | elasto-flexo-adhesive length | §6.3 | matches | low |
| 24 Barenblatt, 23 Gent–Petrich, 22 Kaelble | theoretical background | §4–5 | 23, 24 match; 22 not checked (title search returned another Kaelble paper) | low |
| 28 Barrios 2018 | definition of α | §6.1 | not checked | low |
| 27 Patel thesis, 12 Choqueuse thesis | support for confinement, syntactic foam | §2, §5 | not checked | low |

Background, low priority: 1, 3, 4, 5, 6, 10, 13, 14, 15, 16, 17, 19, 20, 21, 25, 30. Matched: 4, 5, 10, 14–17, 19–21, 25, 30. Refs 1, 3, 6, 13 returned a different or differently dated record from the title search (no identifier is printed in the paper), so they are treated as not checked, not as errors.

Placeholder or incomplete citations: the article header carries placeholder DOI and dates (template); ref. 12 and 27 are theses without identifiers; "ESI" is cited repeatedly and not part of this version.

Work not cited that a reader would expect: elastic–plastic analysis of the peel test (Kim & Aravas 1988, doi:10.1016/0020-7683(88)90071-6; Kinloch, Lau & Williams 1994, doi:10.1007/bf00012635), because the backing is strained well beyond the elastic range of aluminium (see C-01). Records confirmed; contents not opened.
