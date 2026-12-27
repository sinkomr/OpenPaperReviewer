# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards all apply. Techniques used: optical microscopy image sizing, AFM, XRD, PL and confocal PL, TEM/SAED, SEM-EDS, kMC fitting. Ad hoc items are written for etch-kinetics analysis, PL identification of halide phases, and confocal PL imaging.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data behind the main results available, and where? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is the analysis code (kMC, size measurement, fits) available or reproducible? | C-AVAILABILITY 2 | Figs. 3, 5 |
| P-3 | Does each quantity carry an uncertainty with its origin? | C-UNCERTAINTY 1 | Figs. 3, 6, Table S4 |
| P-4 | Are uncertainties carried into rates and E_a? | C-UNCERTAINTY 2 | Fig. 3l,m |
| P-5 | Are instruments calibrated (size scale, temperature)? | C-UNCERTAINTY 3 | Methods |
| P-6 | Is there a control in which the effect should be absent? | C-CONTROLS 1 | etching, regrowth |
| P-7 | Randomization or blinding in hole selection and sizing? | C-CONTROLS 2 | histograms |
| P-8 | Are ordinary alternatives tested by measurement? | C-CONTROLS 3 | mechanism, heterostructures |
| P-9 | Same samples and values everywhere? | C-CONSISTENCY 1 | all |
| P-10 | Do derived numbers follow from the inputs? | C-CONSISTENCY 2 | Fig. 3, Table S4 |
| P-11 | Do figures show what the text says? | C-CONSISTENCY 3 | all figures |
| P-12 | Do separately labelled panels show different data? | C-CONSISTENCY 4 | S3–S13, Fig. 5c |
| P-13 | Is evidence in proportion to the claim, with independent lines? | C-EVIDENCE 1, 2 | headline claims |
| P-14 | Are conclusions stated no more strongly than results? | C-EVIDENCE 3 | abstract, conclusion |
| P-15 | Any value beyond established limits or far from reported values? | C-EVIDENCE 4 | PL, E_a |
| P-16 | Are processing steps (fits, weighting, contrast) described and robust? | C-PROCESSING 1, 3 | Fig. 3, AFM, PL |
| P-17 | Is raw data shown for headline results? | C-PROCESSING 2 | images |
| P-18 | Number of independent crystals stated? | C-STATISTICS 1 | all |
| P-19 | Effect sizes with uncertainties, not only trend words? | C-STATISTICS 2 | "linear", "closely follows" |
| P-20 | Selection of shown examples and exclusions disclosed? | C-STATISTICS 3 | images |
| P-21 | Is scatter consistent with the measurement? | C-STATISTICS 4 | Fig. 3 |
| P-22 | Are etch kinetics from multiple times and temperatures, with an activation energy compared with prior etching work and with transport-limited values? | ad hoc (C-001, C-005) | Fig. 3 |
| P-23 | Is each emissive phase identified against the pure compound's emission, with composition checked? | ad hoc (C-002, C-003) | Figs. 6, S25, S28 |
| P-24 | Do PL imaging windows exclude the excitation line? | ad hoc (unverified judgement) | Fig. 6e |

## Part B: Reference triage

Record check by Crossref lookup of each identifier (scripts/verify_citations.py): all resolve. Year "mismatch" for [13] and [15] only because the paper gives no year. No correction or retraction notices were reported by the lookup.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [24] Zhang et al., Nature 2026 | closest prior work; Arrhenius method; regrowth recipe (SI [2]) | pp. 3, 11, 22, SI | matches | high |
| [5] Shi et al., Nature 2020 | surface energies of {100}; XRD of heterostructures | pp. 6, 22 | matches | medium |
| [14] Schleusener et al., Adv. Mater. 2024 | initiation at instability or defect | p. 16 | matches | medium |
| SI [7] Mitzi, Chem. Mater. 1996 | XRD standard for BA2PbBr4 | Fig. S15 | not checked in the list script; checked by title and abstract | medium |
| [30], [31] Schmitz; Connor | double-perovskite structure | p. 14 | matches | low |
| [29] Klinger | CrysTBox indexing software | p. 6, SI [4] | matches | low |
| [28] Shibuya | XRD standard PEA2PbBr4 | p. 6 | matches | low |
| [33], [34] | kMC method | p. 17 | matches | low |

Background, low priority, records match: [1]–[4], [6]–[12], [13], [15]–[23], [25] (duplicate of [10]), [26], [27], [32]. SI [8], [11]–[13] (XRD standards) have no identifier in the text and were not checked.

Incomplete or duplicate citations: [13] and [15] lack a year; [25] repeats [10]; [29] is a software paper attached to the sentence reporting the indexed crystal directions; [29,30] is typed as superscript text on p. 14.

Relevant uncited work: none that changes the reading; the closest work is cited ([24]).
