# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques that matter to the headline: (a) multi-terminal low-frequency lock-in transport on a C = 1 Chern insulator, interpreted with Landauer-Büttiker theory; (b) AFM nanomachining with AFM/SEM topography to show that a cut severs the flake. Ad hoc items were written for both.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and analysis available in a usable form? | C-AVAILABILITY | Data statement, p. 10 |
| P-2 | Does each resistance carry an uncertainty, with current and voltage calibration? | C-UNCERTAINTY | pp. 4-10, Tables S1, S2, p. 18 |
| P-3 | Is there a control in which the claimed robustness should be absent or different (before/after, trivial state, severed path)? | C-CONTROLS | Figs. 2, 3, S2 |
| P-4 | Is each alternative to "edge states survive the cut" (cut not through; geometry trivially preserves the path; bulk shunting) tested by a measurement? | C-CONTROLS | pp. 9-10 |
| P-5 | Are processing steps stated (symmetrisation, series resistance subtraction, normalisation)? | C-PROCESSING | p. 18 |
| P-6 | Is the evidence strong enough for the "first" and "extreme modification" claims? | C-EVIDENCE | pp. 2, 10 |
| P-7 | Does each conclusion correspond to a specific result, no more strongly? | C-EVIDENCE | Abstract, p. 10 |
| P-8 | Does any value lie beyond a physical limit (two-terminal resistance below h/e²)? | C-EVIDENCE | Figs. 1h, 2e, 3 |
| P-9 | Same samples, values, gate voltages and dimensions everywhere; do tables agree with figures and text? | C-CONSISTENCY | pp. 3, 10, 19, 24, 25 |
| P-10 | Do the figures show what the text and captions say, including reference lines and scale? | C-CONSISTENCY | Figs. 3e,f, S3d |
| P-11 | How many devices were cut, how many quantized after, and how were those shown chosen? | C-STATISTICS | pp. 6-10 |
| P-12 | Is the geometry of each cut relative to the channel width stated, so that the severity of the perturbation can be judged? | ad hoc (transport): Zhou et al., PRL 130, 086201 (2023), where the QAH effect persists, no longer exactly quantized, in a bar about 72 nm wide | Figs. 2a,d, 3b, S2 |
| P-13 | Do two-terminal values respect h/e² plus series resistance, and is the measured current verified? | ad hoc (transport): Fox et al., PRB 98, 075145 (2018), for the level of care a quantization value needs; the inequality itself is Landauer-Büttiker algebra | Figs. 1h, 2e, 3 |
| P-14 | Is before/after compared at the same gate condition (same position relative to charge neutrality)? | ad hoc (transport): unverified judgement | Fig. 3 |
| P-15 | Is full severing shown by topography on the measured cuts (not a proxy), or by an electrical test of isolation? | ad hoc (AFM): unverified judgement; logic | p. 6, Figs. S6-S8 |

No core card was dropped. Items under C-STATISTICS that concern hypothesis tests do not apply (no statistical tests).

## Part B: Reference triage

Record check: `verify_citations.py` on the 35 external references that carry or can be given a DOI or arXiv id (ref. 25 is the Supplemental Material; ref. 34 is a book). Refs. 32 and 36 were located by a title search. No correction, expression of concern or retraction was reported for any record. The journal record of the paper itself (10.1103/tv3l-85d1) shows no update notice.

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| 22 Ying 2022 | prior dissipationless chiral transport in MBT (one of several supports) | p. 2 | matches | high (bears on novelty) |
| 29 Xie et al. | proposal that a cut hosts Majorana modes | p. 9 | matches (arXiv year 2020) | medium |
| 30 Chen 2018 | quasi-1D QAH proposal | p. 9 | matches | low |
| 32 Zhang 2025 | one of two supports: edge states coexisting with bulk | p. 9 | matches | medium |
| 33 Zhu 2025 | same | p. 9 | matches | medium |
| 34 Zangwill | formula for decay length | p. 9 | not checked (book) | low |
| 35 Akhgar 2022 | source of number: work function ≈ 4 eV | p. 9 | matches | medium |
| 36 Li 2025 | same | p. 9 | matches (found by title; DOI 10.1038/s41535-025-00800-4) | medium |
| 10 Lee 2013 | crystal structure | p. 2 | title differs: record is Bi2MnTe4, paper prints BiMn2Te4 | low |
| 28 Büttiker 1988 | theoretical basis of Table I | pp. 4, 8 | matches | medium (content checked by recomputing Table I) |

Background, low priority, records match: 1-9, 11-21, 23 (arXiv year only), 24, 26, 27, 31, 37.

**Incomplete citations:** none found; refs. 23 and 29 are cited as arXiv identifiers without year.

**Relevant work not cited** (verified in Phase 4):
- Wang, Chong, Joannopoulos, Soljačić, Nature 461, 772 (2009): chiral edge states of a photonic topological system shown to pass large metallic scatterers. A reader would expect it next to a "first experimental evidence" claim about Chern insulators.
- Zhou et al., PRL 130, 086201 (2023): the QAH effect persists, with departures from exact quantization, in narrow Hall bars, the relevant scale for how severe a slit must be.
- Qiu et al., PRL 128, 217704 (2022): QAH devices down to 600 nm width; chiral states confined at the physical boundary.
