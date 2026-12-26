# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: MBE growth, AFM, RHEED, XRD (line shape and intensity ratio), STEM/EDX, transport and Hall. Ad hoc items are written for substrate preparation, transport and XRD. All core cards apply.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and analysis available and described well enough to repeat? | C-AVAILABILITY | data statement, XRD analysis |
| P-2 | Do samples and values agree across text, figures, captions and SI? | C-CONSISTENCY | whole paper |
| P-3 | Can derived numbers be recomputed? | C-CONSISTENCY | Scherrer, Table 1 |
| P-4 | Do separate panels and measurements agree where they overlap? | C-CONSISTENCY | Fig. 4 |
| P-5 | Are there controls in which superconductivity or the claimed advantage should be absent? | C-CONTROLS | Fig. 4, protocol claims |
| P-6 | Are ordinary alternatives for the superconducting layer tested? | C-CONTROLS | Tc claims |
| P-7 | Is the evidence proportionate, with novelty and comparisons checked against prior work? | C-EVIDENCE | p. 13-14 |
| P-8 | Are processing and fitting steps described? | C-PROCESSING | Fig. 2b, Table 1 |
| P-9 | How many independent samples support each result? | C-STATISTICS | growth series, two capped films |
| P-10 | Do quantities carry uncertainties that are carried through, with calibration stated? | C-UNCERTAINTY | Table 1, Rs, Tc |
| P-11 | Is the whole substrate thermal and chemical history reported and compared with standard recipes? | ad hoc (benchmark [C-004]) | SI, p. 5 |
| P-12 | Does the capping layer's own effect on the transport get tested? | ad hoc (benchmark [C-004]) | samples 1, 2 |
| P-13 | Are Tc criteria stated and applied alike when values are compared with other work? | ad hoc (unverified judgement) | p. 12-14 |
| P-14 | Is the composition obtained from intensity ratios checked by an independent method? | ad hoc (unverified judgement) | Table 1 |

## Part B: Reference triage

Record checks: `verify_citations.py` on 63 references for which a DOI was found through Crossref (the paper prints none): 62 match; the DOI guessed for [39] belonged to another work, so [39] is not checked. [34], [53] and [64] not checked (no identifier found). No correction or retraction was reported for any record checked.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [20] Q. Wang 2015 | prior Tc against thickness with annealing; comparison | p. 4, 12, 14 | matches | high |
| [22] Zhao 2018 | comparison for similar thickness | p. 4, 12 | matches | high |
| [45] Mizuguchi 2008, [46] Masaki 2009 | sole support for pressure maxima | p. 13 | matches | high |
| [56] Hilse 2024 | basis of stoichiometry method and window 45-115 | p. 10, SI | matches | high |
| [24] Li 2021 | capping-layer dependence | p. 3 | matches | high |
| [1] Hsu 2008 | bulk Tc 8 K; bulk field behaviour | p. 3, 12, 13 | matches | medium |
| [41] McQueen 2009 | stoichiometry sensitivity | p. 5 | matches | medium |
| [63] Gómez 2010 | Te-doping and FeTe lattice parameter | p. 13 | matches | medium |
| [31] Ding 2016 | enhanced Tc without annealing on anatase | p. 5 | matches | medium |

Background, low priority (record matches unless said): [2]-[19], [21], [23], [25]-[30], [32], [33], [35]-[38], [40], [42]-[44], [47]-[52], [54], [55], [57]-[62], [65], [66]. [34], [39], [53], [64] not checked.

Incomplete citations in the text: "Ref. 20" is written both as a superscript and inline; no placeholder citations. The dates of receipt and publication are placeholders.

Relevant work not cited: Kobayashi, Ogawa, Nabeshima and Maeda, arXiv:2203.04534 [C-008], which reports FeSe/SrTiO3 films of 7-25 nm with zero resistance at 13-19 K without post-annealing (PLD). A reader would expect it beside the priority and no-annealing statements.
