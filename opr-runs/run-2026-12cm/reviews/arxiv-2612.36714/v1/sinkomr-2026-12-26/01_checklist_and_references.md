# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: (i) electromechanical probing of a granular gas (effective temperature); (ii) single-trajectory energetics through capacitor voltage; (iii) distribution analysis and model comparison. Ad hoc items were written for all three. Ad hoc benchmarks: C-001, C-004 (granular temperature and electrical estimate of energies), C-012 (stochastic efficiency).

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | whole paper |
| P-2 | Are uncertainties given, defined and propagated; is calibration described? | C-UNCERTAINTY | Figs. 4, 5 |
| P-3 | Is there a null condition (equal temperatures, no pumping) and are alternatives tested? | C-CONTROLS | Fig. 4 |
| P-4 | Are processing steps (binning, averaging, selection of states) described? | C-PROCESSING | Figs. 4, 5 |
| P-5 | Do conclusions match results, and values respect limits? | C-EVIDENCE | abstract, conclusion |
| P-6 | Do figures, equations and text agree, and can derived numbers be recomputed? | C-CONSISTENCY | Figs. 4, 5; Eqs. 1–17 |
| P-7 | Are sample sizes (cycles) stated, and does scatter fit the measurement? | C-STATISTICS | Figs. 4, 5 |
| P-8 | How is the effective temperature defined and measured, independently of the data it is compared with? | ad hoc (C-001, C-004) | p. 2, Fig. 4 |
| P-9 | Is the work (energy delivered by the external source) measured from voltage and current? | ad hoc (unverified judgement: standard energy bookkeeping) | p. 3 |
| P-10 | Is the electrical time constant much shorter than the mechanical one, and shown? | ad hoc (C-001) | p. 2–3 |
| P-11 | Is the efficiency statistic (ratio of means against mean of ratios) defined, and its distribution normalized? | ad hoc (C-012) | Eqs. 8, 16, 17 |
| P-12 | Are model parameters fixed independently of the distributions they predict? | ad hoc (unverified judgement) | Fig. 5 |

No core card was dropped.

## Part B: Reference triage

Record check by Crossref DOI lookup (verify_citations.py): 18 matches, 2 mismatches, plus hand checks. No correction or retraction notice was reported for any record.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 15 | platform; granular gas as effective bath | pp. 1–2 | matches | high |
| 16 | basis of the two-gas apparatus; heat flux ∝ ΔT | pp. 1–2 | matches | high |
| 17 | temperature definition | pp. 1–2 | matches | high |
| 18 | effective bath | p. 1 | matches | medium |
| 19 | heat flux; μ ≈ 1.5 (group) | pp. 2, 5 | matches | high |
| 20–24 | source of μ ≈ 1.5 | p. 5 | [21] title differs: record is "High energy tail in the velocity distribution of a granular gas"; [24] flags first author only because of a two-part surname | high |
| 25 | source of μ ≈ 1.5 | p. 5 | not found (Crossref, OpenAlex by no DOI, web search) | high |
| 6, 7, 26 | theory of efficiency fluctuations | p. 5 | match | medium |

Background, low priority: [1]–[5], [8]–[14]; all with DOIs match except [11] (year 2017 in the record, 2016 as cited). [1]–[3], [9] not checked (books without identifiers).

Incomplete or placeholder citations: none. Uncited work: none that the review can name with confidence.
