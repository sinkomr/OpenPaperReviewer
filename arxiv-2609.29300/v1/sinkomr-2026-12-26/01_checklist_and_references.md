# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards: all seven apply. Dropped items: C-CONTROLS item 2 is kept only for data selection (no human subjects); nothing else dropped. Ad hoc items were written for (i) Josephson switching-current and pulsed switching measurements and (ii) physical random number generator evaluation.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | whole paper |
| P-2 | Do quantities carry uncertainties and calibration? | C-UNCERTAINTY | Ic, R, Ipulse, entropy |
| P-3 | Is there a control junction or a null? | C-CONTROLS | universality claims |
| P-4 | Are alternative mechanisms tested? | C-CONTROLS | phase escape |
| P-5 | Are processing steps described and raw data assessed? | C-PROCESSING | extraction |
| P-6 | Do evidence strength and claim size match? | C-EVIDENCE | tier-3 claims |
| P-7 | Are samples and values consistent everywhere? | C-CONSISTENCY | Tables I–III, Figs. 1, 3 |
| P-8 | Can derived numbers be recomputed? | C-CONSISTENCY | entropies, ratios |
| P-9 | Is the number of devices stated and adequate? | C-STATISTICS | universality |
| P-10 | Is the switching distribution and its temperature dependence compared with escape theory, using independently known Ic and C? | ad hoc; benchmark Blackburn et al. [C-003], Oelsner et al. [C-004] | Figs. 1(b), 4 |
| P-11 | Is the current pulse amplitude calibrated at the sample? | ad hoc; unverified judgement | Table I, Fig. 3 |
| P-12 | Is entropy assessed on the raw source output, including dependence between bits, before conditioning? | ad hoc; benchmark Herrero-Collantes and Garcia-Escartin [C-001] (NIST SP 800-90B [C-014] would be the usual standard; it could not be opened in this run) | Table II |
| P-13 | Is the NIST SP 800-22 sample size adequate and are P-values reported? | ad hoc; unverified judgement (SP 800-22 full text could not be opened in this run) | Table III |
| P-14 | Is the output compression justified by a min-entropy bound? | ad hoc; benchmark [C-001] | extraction |

## Part B: Reference triage

Records were checked with `verify_citations.py` for the references marked as matching below. DOIs were supplied by the reviewer, since the reference list prints none.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [27] Oelsner | basis of the Kramers claim | pp. 3, 4, 6 | matches | none found | high |
| [20] Osman | support for "discarded in SFQ" | p. 2 | matches | none found | medium |
| [23] Ambegaokar–Baratoff | source of predicted Ic | p. 2 | matches | none found | medium |
| [25] Chai | support for "ideal junction" distribution | p. 2 | matches | none found | high |
| [13] Ouyang | support for JJs as entropy sources | p. 1 | matches | none found | medium |
| [10] Jordan | support for SFQ sensitivity and missing entropy source | p. 1 | matches | none found | medium |
| [9] Fu | support for "CMOS fail below 4 K" | p. 1 | matches | none found | medium |
| [16] Gong | support for degradation of other TRNGs | pp. 1, 4 | matches | none found | medium |
| [28] SP 800-22 | basis of testing | p. 4, 7 | matches | none found | high |
| [34] Caldeira–Leggett | quantum escape rate | p. 6 | matches | none found | medium |
| [1] Google | QEC background | p. 1 | matches | correction on the record (doi:10.1038/s41586-026-10559-8) | low |

Background, low priority: [2]–[8], [11], [12], [14]–[15], [17]–[19], [21], [22], [24], [26], [29]–[33]; records of [3]–[8], [12], [14], [16]–[19], [21], [22], [26], [33] match; [2], [11], [15], [24], [29]–[32] not checked (no identifier supplied).

Incomplete or garbled citations: [5] has a corrupted author list ("A. D. R. Y. X. J. H. R. K. N. I. S. K. K. G. H. K. N. Neelay Fruitwala, Akel Hashim"). The text cites "Eq. (II A)", a broken cross-reference.

Relevant work not cited: Foltyn and Zgirski, "Gambling with superconducting fluctuations", arXiv:1406.4723 [C-002], which proposes and tests random numbers from pulsed switching of a current-biased aluminium junction (Dayem nanobridge) and nanowire, including NIST tests.
