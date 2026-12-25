# Phase 1: Checklist and reference triage

Techniques used: DC magnetron sputtering, SEM/EDX, AFM, XRD, variable-energy PALS, DBS, inductive Tc. Ad hoc items were written for PALS/DBS, XRD, EDX/composition and Tc. None for SEM or AFM. All seven core cards apply; none dropped (the protection-against-expectation item of C-CONTROLS is of little weight here).

## Part A: Checklist

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and analysis detail available? | C-AVAILABILITY | p. 4, p. 11 |
| P-2 | Do quantities carry uncertainties with a stated meaning, carried through? | C-UNCERTAINTY | Figs. 4, 5; p. 6, 8 |
| P-3 | Are instruments calibrated and references stated? | C-UNCERTAINTY | XRD, PALS, Tc |
| P-4 | Is each headline interpretation's ordinary alternative tested? | C-CONTROLS | p. 9-11 |
| P-5 | Are processing steps (lifetime fit, peak analysis, Tc midpoint) described and raw data shown? | C-PROCESSING | p. 3-4 |
| P-6 | Do conclusions match the results in strength and scope? | C-EVIDENCE | abstract, conclusion |
| P-7 | Does more than one independent method support each headline claim? | C-EVIDENCE | whole |
| P-8 | Are samples, values and units consistent across text, figures and captions? | C-CONSISTENCY | p. 3, 7 |
| P-9 | Can derived numbers be recomputed (τav, lattice parameter, crystallite size)? | C-CONSISTENCY | p. 8, Fig. 5 |
| P-10 | Do separate panels show separate data? | C-CONSISTENCY | Figs. 1-4 |
| P-11 | Is the number of independent films per condition stated? | C-STATISTICS | p. 3 |
| P-12 | Does the scatter fit the stated errors? | C-STATISTICS | Figs. 4, 5 |
| P-13 | Are lifetime intensities tested for saturation trapping before concentration is inferred? Benchmark C-003 | ad hoc (PALS) | p. 9 |
| P-14 | Is the S-W relation plotted to test for a single defect type? Benchmark C-004 | ad hoc (DBS) | p. 8, Fig. 5a,b |
| P-15 | Is stress measured or referred to a stated stress-free spacing? Unverified judgement | ad hoc (XRD) | p. 8 |
| P-16 | Is film composition measured, given that N content changes lattice and Tc? Benchmark C-002 | ad hoc (composition) | p. 6 |
| P-17 | Are transition curves and widths shown? Unverified judgement | ad hoc (Tc) | p. 4, Fig. 5h |

## Part B: Reference triage

Record check by `verify_citations.py` (Crossref/DataCite/arXiv) in this run. No correction or retraction notice was reported on any record.

| Ref | Role | Where | Record check | Priority |
|---|---|---|---|---|
| [12] | method basis, defect-size scale, support for the cross-process claim | p. 2, 4, 9-11 | matches | high |
| [26]-[29] | theoretical basis: defects lower Tc | p. 2 | [26]-[29] match ([28] title to be compared by hand) | medium |
| [41] | sole support for the S-W inference | p. 8 | matches | medium |
| [37] | basis of the Tc method | p. 4 | registry lookup had no record; found in OpenAlex | medium |
| [31] | K ≈ 0.9 for Scherrer | p. 4 | matches | medium |
| [39], [40] | compressive stress, atomic peening | p. 8 | match ([40] has no DOI in the paper; found as doi:10.1116/1.579073) | medium |
| [11] | one of [10-13] for "Tc depends on deposition" | p. 1 | matches | low |
| [18] | prior work | p. 2 | year differs: cited 1989, record 1990 | low |

Background, low priority: [1]-[10], [13]-[17], [19]-[25], [30], [32]-[36], [38]. Mismatches among them: [7] year (cited 2024, arXiv 2023); [32] first-author form; [33] no year or venue given. [8], [9], [14]-[17], [19], [22] have no identifier and were not checked.

Incomplete citations in the text: none found; [9], [15], [33] have incomplete list entries.

Uncited work: none named; no source was opened that a reader would clearly expect.
