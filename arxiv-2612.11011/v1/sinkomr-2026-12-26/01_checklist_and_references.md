# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: electronic Fabry–Pérot phase interferometry; Kondo transport spectroscopy; RF reflectometry conductance. Ad hoc items were written for the first two.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code available for the main results? | C-AVAILABILITY | p. 5 |
| P-2 | Do phases, ratios, Γ and TK carry uncertainties, propagated? | C-UNCERTAINTY | Figs. 1f, 3, 4 |
| P-3 | Is there a null configuration in which no dot phase appears? | C-CONTROLS | Fig. 3a |
| P-4 | Is every processing step stated and robust to reasonable choices? | C-PROCESSING | Fig. 3g,h; Fig. 4 |
| P-5 | Is the evidence strong enough for the tier-3 claims, and by more than one method? | C-EVIDENCE | C-06, D-01, D-06 |
| P-6 | Do values agree between text, figures, captions, supplement and code? | C-CONSISTENCY | all |
| P-7 | Are replication and the number of independent runs stated? | C-STATISTICS | Fig. 3 |
| P-8 | Is the interferometer drift measured independently of the dot, and checked on both sides of the valley? | ad hoc; benchmark [24] (slope removal on the same device) | Fig. 3g |
| P-9 | Does fringe visibility follow the dot reflectivity expected from the quoted asymmetry? | ad hoc; benchmark [24] ("fringes almost disappear" at symmetry) | Fig. 3a–f |
| P-10 | Are phase jumps near π resolved or flagged as ambiguous? | ad hoc; unverified judgement | Fig. 3g |
| P-11 | Is the dot in the local-moment regime (U/Γ, T/TK) assumed by the comparison? | ad hoc; benchmarks [9], [15] | p. 2–5 |
| P-12 | Is TK extracted with the line-shape relation in its range of validity? | ad hoc; benchmark [20] | Fig. S3 |

No core card was dropped. Blinding is not applicable.

## Part B: Reference triage

Record checks were run with `verify_citations.py`: all DOIs and arXiv identifiers match (the one flagged "mismatch", [3], is a character-encoding difference in the first author's name). The Zenodo DOI is not in the lookup registries the script uses but resolves (handle API and zenodo.org). No retraction or correction notice was reported.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [24] Fossion et al. 2025 | same device; method basis; parameters | p. 1, Fig. 1, SM S3 | matches | high |
| [7] Ji 2000 | transmission-phase universality | p. 1, 3 | matches | high |
| [9] Takada 2014 | transmission-phase universality | p. 1, 3 | matches | high |
| [15] Gerland 2000 | theory basis, π/2 plateau, Eq. S3 | p. 2, SM | matches | high |
| [22] Pustilnik & Glazman 2004 | basis of Eq. 1 | p. 3, SM | matches | high |
| [10] Brun 2016 | prior reflection-phase work | p. 1 | matches | medium |
| [20] Kretinin 2012 | TK from line width | p. 2, SM | matches | medium |
| [23] Silvestrov & Imry 2000 | co-cited for Eq. 1 | p. 3 | matches | low |

Background, low priority, records match: [1]–[6], [8], [11]–[14], [16]–[19], [21] (cited for the Friedel sum rule; no open copy, not read).

Placeholder citations: Ref. [25] "Supplemental Material at ..." has no location. Relevant uncited work: none named.
