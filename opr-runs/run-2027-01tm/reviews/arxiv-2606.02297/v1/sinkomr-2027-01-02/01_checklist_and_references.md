# Phase 1: Checklist and reference triage

Techniques that carry the headline: low-temperature transport in gated nanostructures (conductance quantization), finite-bias spectroscopy, tight-binding/Kwant modelling. Ad hoc items were written for all three.

## Part A: Checklist

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are samples, dimensions and conditions the same everywhere they appear? | C-CONSISTENCY | whole paper |
| P-2 | Do derived numbers (g, contact correction, energy scales) recompute, with uncertainties? | C-CONSISTENCY, C-UNCERTAINTY | pp. 5, 10, 13, 15 |
| P-3 | Do the figures show what the text says (plateaus, diamond)? | C-CONSISTENCY | Figs. 2-4 |
| P-4 | Is there a comparison in which the feature should be absent, and is it? | C-CONTROLS | Figs. 2-4 |
| P-5 | Are processing steps and any corrections described, and unprocessed data shown? | C-PROCESSING | Figs. 2-4 |
| P-6 | Are sample numbers, selection and reproducibility stated? | C-STATISTICS | Figs. 1, 4 |
| P-7 | Are plateau values reproducible across traces, sweeps or cooldowns, with flatness quantified? | ad hoc (benchmark: van Weperen et al., Nano Lett. 13, 387; unverified judgement, source not opened) | Figs. 2-4 |
| P-8 | Are plateaus distinguished from quantum Hall / Landau-level edge transport (fan diagram, field-angle dependence)? | ad hoc (benchmark: ref [38], which proposes a quantum Hall origin for plateaus in the same group's devices) | Figs. 2-4 |
| P-9 | Is ballistic 1D transport shown independently (length dependence, density-based mean free path), and do voltage probes permit the four-terminal values quoted? | ad hoc (benchmark: Aita, Arrachea and Naón, arXiv:1102.1371) | pp. 5, 9 |
| P-10 | Does finite-bias spectroscopy show half-plateaus or diamond edges in the data (e.g. transconductance), with the bias drop across series resistance accounted for? | ad hoc (unverified judgement) | Fig. 4(c) |
| P-11 | Are model parameters, geometry and estimated energy scales consistent with each other and with the measured splittings? | ad hoc (benchmark: ref [27]) | pp. 9-13, Note S2 |
| P-12 | Are data that appeared before identified as such? | C-CONSISTENCY | Figs. 3-4 |
| P-13 | Is each concluding statement traceable to a result? | C-EVIDENCE | abstract, conclusion |
| P-14 | Is there a simulated conductance, and is data/code available? | C-AVAILABILITY | Note S2 |

Dropped as not applying: randomization and blinding (C-CONTROLS 2), significance testing (C-STATISTICS 2), image duplication statistics.

## Part B: Reference triage

Records of all references with a DOI found by title match were checked with `verify_citations.py` (19 records, all matching first author and year; no retraction or correction reported). The reference list itself gives no DOIs; the DOIs were supplied by the reviewer and then checked.

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| [38] Bayogan 2020 | earlier device work by an overlapping group; cited for contacts and for Device B | pp. 5, 11 | matches | high |
| [27] Jeon 2014 | model parameters; g-factor comparison | pp. 9, 15, Note S2 | matches | high |
| [28] Kaladzhyan 2019 | theoretical basis of surface-state quantization | pp. 3, 9-10 | matches | high |
| [24] Feng 2015 | g-factor comparison; MR | pp. 10, 15 | matches | medium |
| [39] Pryor 2006 | geometry dependence of g | p. 9 | matches | medium |
| [4], [6], [7] | nanowire quantization benchmarks | pp. 3, 9 | matches | low |
| [21], [22] | chiral-anomaly magnetoresistance | pp. 8, 10 | matches | low |
| [20] | MR mechanism | p. 10 | matches | low |

Background, low priority, record matching: [1]-[3], [18], [25], [26], [36], [37]. Background, not checked (no identifier looked up): [5], [8]-[17], [19], [23], [29]-[35].

Incomplete or placeholder citations: none found. [26] is printed with article number 23536; the record's is 235436.

Relevant work not cited: Munyan et al., "Edge Channel Transmission through a Quantum Point Contact in the Two-Dimensional Topological Insulator Cadmium Arsenide", Nano Letters 23, 5648 (2023), doi:10.1021/acs.nanolett.3c01263, reports quantized conductance in a Cd3As2 thin-film quantum point contact (a different regime); a reader would expect it beside the priority statement.
