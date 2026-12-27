# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques that matter to the headline: AMR/PHE transport, single-pulse all-optical switching (AOS), macrospin/micromagnetic modelling. Ad hoc items were written for all three.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | whole paper |
| P-2 | Do reported quantities carry uncertainties, propagated into derived values? | C-UNCERTAINTY | Figs. 2, 4, f, switched % |
| P-3 | Is there a control in which the effect is absent, and is it absent? | C-CONTROLS | Fig. 4a, 4c; shield |
| P-4 | Are ordinary alternatives (drift, heating, domains) tested by measurement? | C-CONTROLS | Fig. 4 |
| P-5 | Is every processing step described and are features robust to it? | C-PROCESSING | drift correction, Fig. 4 |
| P-6 | Is evidence matched to each conclusion, with independent lines? | C-EVIDENCE | abstract, conclusions |
| P-7 | Are values the same everywhere and recomputable? | C-CONSISTENCY | f, %, slopes |
| P-8 | Are independent units and repeats stated, and does scatter fit the noise? | C-STATISTICS | devices, pulses |
| P-9 | For AOS toggle: are successive pulses shown to alternate the state repeatedly? | ad hoc [C-002] | Fig. 4 |
| P-10 | Is the post-pulse state confirmed by imaging or a saturated-reference response? | ad hoc (unverified judgement) | Fig. 4 |
| P-11 | Is a two-axis PHE sensor characterised in both axes and states, with noise? | ad hoc [C-011] | Figs. 2, 4 |
| P-12 | Does the model used to read the signal reproduce the measured offsets and slopes? | ad hoc (unverified judgement) | Fig. 3, S2, S3 |

No core card was dropped. (Image-duplication items apply only to the plotted traces; the four Fig. 4 traces differ.)

## Part B: Reference triage

| Ref | Role | Where | Record | Notices | Priority |
|---|---|---|---|---|---|
| 2 | comparison (resolution) | p. 6 | matches | none seen | high |
| 11 | comparison; background | pp. 1, 6 | matches | none seen | high |
| 12 | comparison; background | pp. 1, 6 | matches | none seen | high |
| 16 | basis (bilayer AOS) | p. 1 | lookup failed (HTTP 429); confirmed by OpenAlex record | none seen | high |
| 21 | support (repeated switching) | p. 1 | matches | none seen | high |
| 24 | theoretical basis (crossed ellipses), TMR compatibility | pp. 1, 6 | matches | none seen | high |
| 25 | basis (crossed-ellipse PHE sensor) | p. 1 | matches | none seen | medium |
| 15 | support (AOS materials) | p. 1 | matches | none seen | medium |
| 9 | number (sub-micron, picotesla) | p. 1 | matches | none seen | medium |

Background, low priority: refs 1, 3–5, 7, 8, 10, 13, 14, 17–20, 26–28, 30 match their DOI records, with no notice seen; refs 6, 22, 23 and 29 not checked (no DOI looked up).

Incomplete citations: none found; no sentence cites a missing entry. The AMR value "typical for a 2 nm NiFe film" (p. 3) carries no citation.

Relevant uncited work: Geiskopf et al., single-shot AOS in an in-plane magnetized tunnel junction with a CoFeB/CoGd free layer (arXiv:2412.16005) [C-010], the closest in-plane precedent found for switching a transition-metal layer coupled to a Co-Gd layer.
