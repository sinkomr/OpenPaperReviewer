# Phase 1: Checklist and reference triage

Techniques that carry the headline: RHEED, ARPES, core-level photoemission, DFT modelling. Ad hoc items were written for all four. Items marked "unverified judgement" have no benchmark opened in this run.

## Part A: Checklist

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | whole paper |
| P-2 | Do measured values carry uncertainties and calibrations (lattice constant, temperature, energies)? | C-UNCERTAINTY | Fig. 1, Methods |
| P-3 | Is there a control in which recovery should be absent, and is it shown with its own data? | C-CONTROLS | Fig. 4, S15 |
| P-4 | Are the data processing steps behind images and profiles described? | C-PROCESSING | all figures |
| P-5 | Is the evidence proportionate to each claim, with independent lines for headline claims? | C-EVIDENCE | abstract |
| P-6 | Do samples, conditions and durations agree between text, captions and SI? | C-CONSISTENCY | whole paper, SI |
| P-7 | Do panels presented as separate measurements show different data? | C-CONSISTENCY | Figs 1-4, S15 |
| P-8 | Are sample numbers and repeated cycles stated? | C-STATISTICS | recovery, annealing |
| P-9 | Is Te:Ta measured, for example from core-level intensity ratios or coverage? | ad hoc, core levels (unverified judgement) | Fig. 1b,c |
| P-10 | Are RHEED superstructure periodicities fitted with uncertainties, on more than one azimuth? | ad hoc, RHEED (unverified judgement) | Fig. 1g, S3, S10 |
| P-11 | Are polarisation and photon-energy (matrix-element) effects separated from band changes? | ad hoc, ARPES [C-011] | Figs 2, 3, S2 |
| P-12 | Are DFT settings, structures and unfolding described well enough to repeat? | ad hoc, DFT (unverified judgement) | Figs S6-S14 |

No core card was dropped.

## Part B: Reference triage

Record lookup by DOI (verify_citations.py) on the references: all that were parsed match, except ref. 2 (registry year 2022, paper gives 2023, online-first year) and ref. 45, whose DOI contains characters the lookup truncated; its record was confirmed through Europe PMC and OpenAlex. Ref. 13 carries a published correction (doi:10.1038/s41557-025-01816-w); only background statements lean on it. Refs 18, 26 and 49 were not parsed for the lookup and are not checked.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 37 Hwang 2022 | basis for 340/400 °C phase assignment; comparison | pp. 7, 9, 15 | matches | high |
| 38 Feng 2024 | comparison; 1H-derived 2×2 assignment | pp. 9, 12 | matches | high |
| 39 Di Bernardo 2023 | support for phase assignment | pp. 7, 9 | matches | medium |
| 44 Garg 1992 | sole support for the Ta-Te phase statement | p. 16 | matches | medium |
| 45-48 Ta1.6Te | example of a Te-poor phase | p. 17 | 46-48 match; 45 confirmed | medium |
| 40-42 | criterion for an equilibrium transition | p. 11 | matches | medium |
| 19, 24 | prior chalcogen removal and resupply work | pp. 5-6, 13 | matches | medium |

Background, low priority: refs 1-12, 14-18, 20-23, 25-36, 43, 49.

**Placeholders.** The received/revised/published dates are unfilled template text (p. 20). No "[ref]" placeholders.

**Uncited work.** None named. Ref. 24 is cited, but its report of a reversible transformation in monolayer MoTe2-x under Te deposition [C-008] is not mentioned where the paper says recovery remains challenging.
