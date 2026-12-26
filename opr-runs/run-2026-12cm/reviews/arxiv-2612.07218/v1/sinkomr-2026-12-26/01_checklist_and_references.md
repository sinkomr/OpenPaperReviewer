# Phase 1: Checklist and reference triage

## A. Checklist

Techniques behind the headline: MFM, scanning NV magnetometry, micromagnetic simulation, in-situ field switching. Ad hoc items were written for all four.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code available for the main results? | C-AVAILABILITY | p. 18 |
| P-2 | Do measured quantities carry uncertainties with a stated origin? | C-UNCERTAINTY | Figs. 2–5 |
| P-3 | Are instrument calibrations (magnet field, NV field) described? | C-UNCERTAINTY | Methods |
| P-4 | Is there a comparison in which the effect should be absent? | C-CONTROLS | Figs. 2, 4 |
| P-5 | Are ordinary alternatives tested by measurement? | C-CONTROLS | pp. 6–11 |
| P-6 | Is each processing step described and raw data shown? | C-PROCESSING | Figs. 2, 4e |
| P-7 | Does the evidence match the size of each claim? | C-EVIDENCE | abstract, conclusions |
| P-8 | Is there more than one independent line of evidence per headline claim? | C-EVIDENCE | all |
| P-9 | Are values and samples the same everywhere? | C-CONSISTENCY | all |
| P-10 | Can quoted numbers be recomputed from the data shown? | C-CONSISTENCY | pp. 10–12 |
| P-11 | Do figures show what the text says? | C-CONSISTENCY | Figs. 1–5 |
| P-12 | Are numbers of samples and repeats stated? | C-STATISTICS | all |
| P-13 | MFM: is the sign and size of the contrast checked against a forward calculation of the stray field for the proposed states? | ad hoc (unverified judgement) | Figs. 3–5 |
| P-14 | MFM: was the sample state shown to survive the field used to reverse the tip for differential imaging? | ad hoc, C-003 | p. 5 |
| P-15 | NV: is the field a projection on the NV axis, and can its sign be recovered with the stated bias? | ad hoc, C-007 | p. 14 |
| P-16 | Simulation: does the simulated geometry match the measured one, in ratios to the exchange length? | ad hoc (unverified judgement) | p. 14 |
| P-17 | Switching: are thresholds measured over repeated nucleation cycles? | ad hoc (unverified judgement) | Figs. 4–5 |

No core card was dropped.

## B. Reference triage

DOIs were located through Crossref and checked with `verify_citations.py`. No correction or retraction was flagged on any record; a Crossref title search also turned up a published erratum to [27] (Phys. Rev. Lett. 96, 179904; record only, not opened).

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| [22]/[51] Donnelly 2022 (listed twice) | basis of locked state and relaxation pathway | pp. 2, 8, 10 | matches | high |
| [23] Morales-Fernández 2026 | prior work on coupled walls | pp. 7, 12 | matches | high |
| [40] Angeloni 2016 | basis of tip-differential method | pp. 5, 8 | matches | medium |
| [43]–[46] | straight-wire comparison | p. 6 | match | medium |
| [36] Belova 2012 | Co-tip resolution | p. 5 | matches | medium |
| [52], [53] | NV method | p. 14 | match | medium |
| [47] Sheka 2015 | torsion effects in simulations | p. 6 | matches | medium |

Background, low priority: [1]–[21], [24]–[35], [37]–[39], [41], [42], [48]–[50], [54], [55]. Mismatches: [21], [48] (no year in the reference text), [28] (year 2022 against a 2021 record date). [20] and [38] are the same work. [35] and [55] are web pages; not checked.

Incomplete citations: [55] is a search-result title with a URL; [32]-style entries are complete; [48] lacks journal and year.

Uncited work a reader might expect: none named.
