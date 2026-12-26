# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: AFM topography and width fitting; four-probe-type junction transport (I-V, R(T), Ic(B), RSJ fits); SQUID noise spectroscopy; lithographic registration. Ad hoc items are written for the first three.

| Id | Question | Source | Applies |
|---|---|---|---|
| P-1 | Are data and code available beyond "on request"? | C-AVAILABILITY | p. 6 |
| P-2 | Is the analysis (profile extraction, fits) described well enough to repeat? | C-AVAILABILITY | Methods |
| P-3 | Does each headline quantity carry an uncertainty and a stated origin? | C-UNCERTAINTY | Figs. 3, 4 |
| P-4 | Are calibrations described (AFM lateral scale and tip; flux-to-field)? | C-UNCERTAINTY | Figs. 2-4 |
| P-5 | Is there a comparison without AFM selection where the improvement should be absent? | C-CONTROLS | Results |
| P-6 | Was transport analysed blind to wAFM, or widths fixed beforehand? | C-CONTROLS | Fig. 3 |
| P-7 | Are ordinary alternatives (junction width, chip-to-chip variation, tip change) tested? | C-CONTROLS | Fig. 3 |
| P-8 | Is every processing step described and raw profile data shown? | C-PROCESSING | Fig. 2d, Fig. 4b |
| P-9 | Are conclusions matched to results, and more than one line of evidence used? | C-EVIDENCE | Abstract, Conclusions |
| P-10 | Do values lie outside established ranges for this junction type? | C-EVIDENCE | Fig. 3, 4 |
| P-11 | Same samples and same values everywhere? | C-CONSISTENCY | Figs. 2-4, text |
| P-12 | Can derived numbers be recomputed from the figures? | C-CONSISTENCY | Fig. 3 |
| P-13 | Is n stated, and is it enough for the ranking claim? | C-STATISTICS | Fig. 3 |
| P-14 | Is the choice of the shown devices and best device disclosed? | C-STATISTICS | Figs. 3, 4 |
| P-15 | Are tip shape, sampling and fit effects on the FWHM addressed? [C-012] | ad hoc (AFM) | Fig. 2 |
| P-16 | Are film, bicrystal angle and junction width given so Jc, IcRn and RnA can be compared? | ad hoc (junctions) | Methods |
| P-17 | Are SQUID inductance, effective area, bias scheme and shielding given with the noise? | ad hoc (SQUID noise) | Fig. 4 |
| P-18 | Is field noise quoted with its frequency, including the 1/f region? | ad hoc (SQUID noise) | Fig. 4 |

All seven core cards are used. The image-duplication item of C-CONSISTENCY was checked by eye (Fig. 2a and 2b differ; Fig. 4 traces differ).

## Part B: Reference triage

Record check by identifier lookup (`verify_citations.py`): 30 of 32 match; refs 14 and 15 flagged only for first-author name form (Træholt with a non-ASCII letter; "Hsiao-Wen Yu" stored as a single string), the DOIs resolve to the cited works. Ref 19 has a published correction (doi:10.1063/1.107425). No retraction found on any record.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| 16 | prior work; main support for morphology affecting noise | Intro | matches | none | high |
| 15 | same | Intro | matches (name form) | none | high |
| 26 | benchmark for "competitive" | p. 5 | matches | none | high |
| 32 | benchmark | p. 5 | matches | none | high |
| 27, 28, 30, 31 | benchmark | p. 5 | matches | none | high |
| 29 | benchmark | p. 5 | matches | none | medium |
| 24, 25 | basis for ac bias | p. 5 | matches | none | medium |
| 18 | basis for Ic(B) reading | p. 5 | matches | none | medium |
| 19 | one of several for Ic(B) | p. 5 | matches | correction | medium |
| 1 | background and SQUID noise | Intro | matches | none | low |

Background, low priority, records matching: 2-14, 17, 20-23.

Incomplete citations: none found. Sentences at p. 5 on resistive tails ("previously been associated with weakened grain-boundary coupling") carry no reference number.

Relevant uncited work: none named. A web search for earlier AFM-based pre-patterning site selection on bicrystal junctions found nothing beyond the paper itself and refs 15-16.
