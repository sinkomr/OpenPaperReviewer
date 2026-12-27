# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards (all apply):

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code available or the analysis reproducible? | C-AVAILABILITY | end matter, SM |
| P-2 | Do samples and values agree everywhere, and do derived numbers recompute? | C-CONSISTENCY | Table I, Figs. 1-4, S1 |
| P-3 | Do figures show what the text says, and separate measurements separate data? | C-CONSISTENCY | all figures |
| P-4 | Is there a matched control for each main result? | C-CONTROLS | SIsS references |
| P-5 | Is each ordinary alternative to the headline interpretation tested? | C-CONTROLS | Sec. III-IV |
| P-6 | Is the evidence proportionate, with independent lines, and are conclusions no stronger than results? | C-EVIDENCE | abstract, Sec. V |
| P-7 | Is any value beyond an established limit without comment? | C-EVIDENCE | Table I, Fig. 1 |
| P-8 | Are processing and fitting steps described and robust? | C-PROCESSING | SM |
| P-9 | Are the numbers of junctions and repeats stated? | C-STATISTICS | Sec. II |
| P-10 | Are uncertainties stated and carried through, and instruments calibrated? | C-UNCERTAINTY | Table I, Table S1 |

No core card was dropped. Blinding and randomization items do not apply.

Techniques: low-temperature current-biased I-V of Josephson junctions; Usadel modelling with fitted parameters.

Ad hoc items:

| Item | Question | Benchmark | Where |
|---|---|---|---|
| P-11 | Is Ic(H) measured, or the field and magnetization state controlled, when comparing zero-field IcRN of junctions with a ferromagnet? | [34] (C-001) | Sec. III |
| P-12 | Is EJ compared with kBT before Ic(T) is read as intrinsic? | Ambegaokar and Halperin 1969 (C-011); [39] (C-002) | Figs. 1, 3 |
| P-13 | Is the reference junction matched in barrier (RN·A) and geometry? | unverified judgement | Table I |
| P-14 | Are fitted microscopic parameters shown to be constrained (alternative solutions, sensitivity)? | unverified judgement | Table S1 |
| P-15 | Is the interlayer Tc measured on the films used? | Pinto et al. 2018 (C-004), showing Tc depends on film and thickness | Sec. III |

## Part B: Reference triage

Record check: `verify_citations.py` on 61 references with a DOI or arXiv identifier: 59 matched; [17] and [40] lookups failed (HTTP 429; [40] was then opened on arXiv). Notices: [25] and [30] each carry a published erratum; both are background citations and no claim leans on them.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [62] | source of the 6 K interlayer scale | Sec. III | matches | high |
| [46] | theoretical basis (regimes, critical thickness) | Secs. I, III | matches | high |
| [34] | same fabrication family; not cited for Sample B behaviour | Sec. I | matches | high |
| [39] | Al SIsS comparison | Sec. III | matches | high |
| [56] | Al SIsS comparison | Sec. III | matches | medium |
| [59] | Al gap vs thickness | Sec. III | matches | medium |
| [60], [61] | weak coupling across AlOx | Sec. III | matches | medium |
| [67] | Py exchange energy | SM V | matches | medium |
| [40], [54] | applications, fabrication | Secs. I, II, IV | matches / lookup failed for [40] | low |
| [45] | SIsFS theory | Secs. I, III | matches | medium |
| [66] | Py ρ·l | SM V | matches | low |

Background, low priority: [1]-[33] other than above, [35]-[38], [41]-[44], [47]-[51], [55], [57], [58], [64], [65]. Not checked (no identifier or not a journal item): [22] (lookup rate-limited), [38], [51], [52] (patent application), [53] (patent), [63].

Record problem: [38] is printed as Small 21, 2306220 (2025); the record for that title is Small 21, e06520, doi:10.1002/smll.202506520 (C-014, checked in Phase 7). Errata: [25] (C-015), [30] (C-016).

Incomplete or placeholder citations: none seen.

Relevant work not cited: Pinto et al. 2018 on Tc of thin Nb films (C-004), relevant because the paper takes a 30 nm Nb Tc from one film family.
