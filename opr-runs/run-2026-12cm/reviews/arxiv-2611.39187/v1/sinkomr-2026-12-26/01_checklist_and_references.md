# Phase 1: Checklist and reference triage

Techniques central to the headline: spherical (conospherical) instrumented indentation, confocal depth metrology with annealing, XRD phase quantification, DSC, porosity image analysis. Ad hoc items written for indentation, confocal recovery measurement and XRD quantification. EBSD, HSNI and TEM support side arguments and have no ad hoc items.

## Part A: checklist

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data available and where? | C-AVAILABILITY | p. 29 |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY | §2 |
| P-3 | Same samples and values everywhere? | C-CONSISTENCY | abstract, Tables, Figs, conclusions |
| P-4 | Do derived numbers recompute? | C-CONSISTENCY | Tables 2–6 |
| P-5 | Do figures show what the text says? | C-CONSISTENCY | Figs 3, 6, 9, 15 |
| P-6 | Is there a comparison where the effect should be absent? | C-CONTROLS | thermal recovery |
| P-7 | Are ordinary alternatives tested for each headline interpretation? | C-CONTROLS | scatter, load dependence, ranking |
| P-8 | Do abstract and conclusions match the results? | C-EVIDENCE | abstract, §4 |
| P-9 | Independent lines of evidence for headline claims? | C-EVIDENCE | scatter, porosity |
| P-10 | Are processing steps described and raw data shown? | C-PROCESSING | depth extraction |
| P-11 | Unit of replication and sample size stated? | C-STATISTICS | one deposit per condition |
| P-12 | Are exclusions, averaging and representative choices disclosed? | C-STATISTICS | EBSD choice, outlier |
| P-13 | Is scatter consistent with measurement capability? | C-STATISTICS | depths |
| P-14 | Do quantities carry defined uncertainties, propagated? | C-UNCERTAINTY | Tables 4–6 |
| P-15 | Are instruments calibrated (tip, compliance, drift, confocal)? | C-UNCERTAINTY | §2.2–2.3 |
| P-16 | Indentation: is tip shape/radius verified and the depth range within the spherical part? | ad hoc; benchmark ISO 14577 / Oliver & Pharr 1992 [20] (unverified judgement); the transition depth is geometry | §2.2 |
| P-17 | Indentation: is residual depth large compared with surface roughness and depth noise at each load? | ad hoc; benchmark ISO 14577-1 roughness requirement (unverified judgement) | 25–50 mN |
| P-18 | Spherical recovery: is representative strain considered in the load dependence? | ad hoc; Ni et al. 2002 [19] | load dependence |
| P-19 | XRD: is the quantification method given and checked against composition mass balance? | ad hoc; mass conservation (no source needed) | Table 3 |

No user concerns. No core card dropped.

## Part B: reference triage

Record check: all 32 entries found on Crossref with matching first author, year and title (`verify_citations.py`; DOIs taken from a Crossref bibliographic search because the paper prints none). Notices: errata on [8] (doi:10.1016/j.apsadv.2026.101053) and [24] (doi:10.1016/j.surfcoat.2026.134042); reasons not read.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [4] | phase composition, porosity, prior characterisation of the deposits | pp. 2–4, 9, 11 | matches | high |
| [14] | prior two-deposit recovery study; comparison | pp. 2–4, 21 | matches | high |
| [18] | commercial-sheet reference; definitions of Eqs 1–2; roughness comparison | pp. 3, 5, 6, 11, 21 | matches | high |
| [15] | 0.1 at.% Ni ≈ 10 K; Ni enrichment lowers temperatures | pp. 3, 27 | matches | medium |
| [8] | upward shift consistent with Ni depletion | p. 10 | matches; erratum | medium |
| [19] | thermally induced self-healing of indents | p. 3 | matches | medium |
| [5] | prior characterisation; shape memory retained | pp. 2, 4 | matches | medium |
| [20] | Oliver–Pharr analysis | p. 7 | matches | low (standard method, not opened) |

Background, low priority, records match: [1]–[3], [6], [7], [9]–[13], [16], [17], [21]–[32] ([24] carries an erratum).

Incomplete or placeholder citations: none found. References [21]–[32] are cited only as blocks ("[21-26]", "[27-29]", "[30-32]") for grain-size statements.

Uncited work: none named.
