# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques that carry the headline: Eu M4,5 XMCD with sum rules (TFY); Ti L2,3 XLD (TEY) with multiplet fits; in-situ ferroelectric poling; tight-binding/CI modelling. Ad hoc items are written for the first, second and fourth.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and analysis code available? | C-AVAILABILITY | whole paper |
| P-2 | Do headline quantities carry uncertainties that are propagated and match the described procedure? | C-UNCERTAINTY | Fig. 5, Table I, SI |
| P-3 | Is there a control where the effect should be absent (non-ferroelectric substrate, Eu2+ reference)? | C-CONTROLS | Fig. 5 |
| P-4 | Is every ordinary alternative tested by measurement? | C-CONTROLS | pp.8 |
| P-5 | Is processing (background, integration limits, normalization) described and robust? | C-PROCESSING | SI Notes 1, 2 |
| P-6 | Is the evidence in proportion to the tier-3 claims, with an independent second line? | C-EVIDENCE | abstract |
| P-7 | Do conclusions match results? | C-EVIDENCE | abstract, Sec. III |
| P-8 | Are values, labels, captions and panels consistent? | C-CONSISTENCY | all |
| P-9 | Is the number of samples, loops and repeats stated, and does the scatter fit the noise? | C-STATISTICS | Fig. 5e,f |
| P-10 | Is the detection mode one for which the XMCD sum rules hold (TEY/transmission, or a validation of FY)? | ad hoc (benchmark: van Veenendaal and Benoist, arXiv:cond-mat/9703077) | Fig. 5 |
| P-11 | Does an Eu2+ 4f7 reference analysed the same way give zero orbital moment? | ad hoc (benchmark: Schumacher et al., arXiv:1409.4272) | Fig. 5, SI |
| P-12 | Are XLD fit parameters determined uniquely, with fits shown for every tabulated state? | ad hoc (unverified judgement) | Table I, Fig. S3 |
| P-13 | Does a model orbital moment respect symmetry (quenching, time reversal) and order of magnitude? | ad hoc (unverified judgement; textbook quantum mechanics) | Eqs. (2),(3) |

No core card was dropped. No user concerns (standard review).

## Part B: Reference triage

Record checks were run with verify_citations.py on DOIs supplied by the reviewer (the paper lists none).

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [11] Bréhin 2023 | prior demonstration of switchable Ti dipoles; main outside support | pp.2,3,5 | matches | none found | high |
| [33] Di Capua 2022 | basis for Eu-5d/Ti-3d hybridization | pp.8 | matches | none found | high |
| [36] Hovančík 2023 | comparison for m_orb/m_spin | p.10 | matches | none found | medium |
| [25] Supplemental Material | analysis and theory | throughout | placeholder URL; file obtained from arXiv | — | high |
| [13] Stornaiuolo 2016; [32] | Ti XMCD sign | p.7 | [13] matches; [32] not checked | none found | low |
| [24] Bréhin 2020 | FE modulation of transport | p.2 | matches | none found | low |
| [28] Salluzzo 2009 | XLD method | p.3 | matches | none found | low |
| [22] Filippetti 2016, [23] Urru 2020 | examples of FE metals | p.2 | match | none found | low |
| [35] Georges 2013 | cited for the CI Hamiltonian | p.9 | matches | none found | low |

Background (low): [1] matches, carries an erratum (doi:10.1038/nature04773); [2], [8], [12], [20], [21] match; [3]–[7], [9], [10], [14]–[19], [26], [27], [29]–[31], [34] not checked.

**Incomplete or placeholder citations:** [25] URL "http://link.aps.org/supplemental/xxxxx".

**Relevant uncited work:** H. Polshyn et al., Electrical switching of magnetic order in an orbital Chern insulator (arXiv:2004.11353): nonvolatile electric-field switching of an orbital magnet, which bears on the novelty sentence of the abstract.
