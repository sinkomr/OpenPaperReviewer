# Phase 1: Checklist and reference triage

## A. Checklist

Core cards (all seven apply; "protection against expectation" is kept, blinding being relevant to hand-picked buckles and envelope fits).

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and analysis code available? | C-AVAILABILITY | whole paper |
| P-2 | Do reported quantities carry defined, propagated uncertainties and calibration? | C-UNCERTAINTY | Tables 1, 2; APT; EDS |
| P-3 | Are there controls, and are alternatives tested by measurement? | C-CONTROLS | interface chemistry; buckles |
| P-4 | Are processing steps described and robust? | C-PROCESSING | EDS, EELS, APT, R(ε) derivative, envelope fits |
| P-5 | Is evidence in proportion, with independent lines and matched conclusions? | C-EVIDENCE | abstract, conclusion |
| P-6 | Do values agree across text, tables, figures and SI, and can derived numbers be recomputed? | C-CONSISTENCY | Tables 2, S1; Figs. 8, 11, S2 |
| P-7 | Are sample sizes and the unit of replication right, and tests valid? | C-STATISTICS | buckle statistics, τ |

Techniques: (S)TEM-EDS, EELS, APT, fragmentation/shear-lag, buckle-based adhesion energy, in-situ resistance. Ad hoc items were written for EELS, APT, fragmentation and buckling analysis.

| Item | Question | Source | Benchmark |
|---|---|---|---|
| P-8 | APT of compound phases: is measured composition compared with a reference stoichiometry and species loss assessed? | ad hoc | Kim et al., arXiv:2401.12784 [C-007] |
| P-9 | EELS phase identification: is each candidate phase's reference spectrum, including the matrix, compared? | ad hoc | unverified judgement |
| P-10 | Fragmentation shear-lag: are spacings of through-thickness cracks at saturation used, with count stated? | ad hoc | Agrawal and Raj 1989 [C-009]; AFM crack criterion, Cordill and Marx 2013 [C-010] (benchmark content not verified beyond abstract) |
| P-11 | Buckle-based Γ: are model assumptions met (elastic buckle, adhesive interface failure) and the fit rule objective? | ad hoc | Cordill et al. 2010 [C-008] (unverified judgement) |

## B. Reference triage

Record checks were run on the references with a DOI found or an arXiv id (`verify_citations.py`). The paper prints few identifiers; DOIs were located through Crossref.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 40 | σmax values, crack lengths, DBT transition, upper bound | Table 2, Discussion | matches | none found | high |
| 36 | prior 5 nm result; hybrid ALD–PVD method | Intro, Methods | matches (journal article record) | none found | high |
| 61 | coalescence ~20 cycles; coverage 30–40 % | Discussion | matches | none found | high |
| 69 | island-growth model | Discussion, SI | matches (SSRN preprint; paper cites Acta Mater. 2026, not confirmed) | none found | medium |
| 35 | reference Γ = 12±3 J/m² | Discussion | matches | erratum doi:10.1002/sia.6578 (corresponding author only) | medium |
| 68 | APT O content of ALD layers | Discussion | matches (SSRN preprint; paper cites Mater. Des. 2026) | none found | medium |
| 85 | shear banding and interlayer behaviour | Discussion | matches | none found | medium |
| 42 | TID model | Methods | matches (doi:10.1016/j.actamat.2010.06.032) | none found | high |
| 77 | shear-strength equation | Methods | matches | none found | medium |
| 94 | through-thickness criterion | Methods | matches | none found | medium |
| 84 | polyimide yield strength | Discussion | matches | none found | low |
| 33 | native interlayer, dislocation annihilation | Intro, Discussion | matches | none found | low |
| 52 | 22 eV AlOxHy plasmon | Results | matches | none found | medium |
| 80 | Wasserstein distance | Discussion | mismatch: cited year 1973, record 2003 | none found | low |

Background references with identifiers checked and matching: 39, 43, 60 (record lookup inconclusive, not relied upon), 66, 67, 87, 96. All other references: background or method support, no DOI printed, not checked.

**Incomplete citations.** Ref. 12 lacks venue and year; ref. 24 lacks venue; ref. 45 lacks venue; ref. 3 repeats authors and title; ref. 95 lacks venue.

**Uncited work.** None named: no specific source was verified that a reader would clearly expect.
