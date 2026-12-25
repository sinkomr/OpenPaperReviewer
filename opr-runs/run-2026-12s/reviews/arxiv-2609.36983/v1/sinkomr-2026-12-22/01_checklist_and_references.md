# Part A: Checklist

All seven core cards apply. Dropped items: randomisation and blinding (physics measurement), significance thresholds (none used), tier-3 evidence (no tier-3 claim). Techniques: thin-film optical modelling, thin-film fabrication, spectroscopy, outdoor thermoelectric testing; ad hoc items were written for the first three and the last.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Do text values match the plotted values and recompute? | C-CONSISTENCY | Figs. 4-6 |
| P-2 | Are uncertainties given and carried into derived gains? | C-UNCERTAINTY | powers, emissivity |
| P-3 | Is each coating-black comparison matched and controlled in all conditions claimed? | C-CONTROLS | Figs. 4-5, conclusion |
| P-4 | How many independent runs stand behind each value? | C-STATISTICS | all outdoor results |
| P-5 | Is the path from raw I-V and logs to plotted power described? | C-PROCESSING | Figs. 4-6 |
| P-6 | Are thermometry and spectrometer calibrations described? | C-UNCERTAINTY | Methods |
| P-7 | Is solar absorptance integrated over the full solar band with AM1.5 weighting? Benchmark: the AM1.5-integrated value of [C-004]. | ad hoc | Fig. 3B |
| P-8 | Do panels labelled as different (calculated, measured) show different data? | C-CONSISTENCY | Fig. 2 |
| P-9 | Are optical-model inputs stated well enough to reproduce? (unverified judgement) | ad hoc | Figs. 1-2 |
| P-10 | Is the VO2 film characterised (thickness, phase)? (unverified judgement) | ad hoc | Fig. 3 |
| P-11 | Are record values compared on one definition and band? | C-EVIDENCE | Sec. 2-3 |
| P-12 | Are TEG voltages, temperatures and thermal resistance mutually consistent? Benchmark: the stack thermal analysis of [C-001]. | ad hoc | Figs. 4-6 |
| P-13 | Are data available in a repository? | C-AVAILABILITY | end matter |
| P-14 | Is analysis code or a full description given? | C-AVAILABILITY | Methods |
| P-15 | Are ordinary alternatives to each headline interpretation tested? | C-CONTROLS | night mechanism |

# Part B: Reference triage

| Ref | Role | Where cited / claims | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [9] | method basis (claim of recipe) | B-11 | matches | none seen | high |
| [20] | source of a number | G-02 | matches | none seen | medium |
| [24] | source of a number | G-01 | matches | none seen | medium |
| [43] | comparison | B-07, G-04 | matches | none seen | medium |
| [44] | comparison | B-07 | matches | none seen | medium |
| [45] | comparison | B-07, G-05 | matches | none seen | medium |
| [46] | comparison | B-07 | matches | none seen | medium |
| [47] | comparison | B-07, G-06 | matches | none seen | medium |
| [48] | comparison, fabrication lineage | B-07, G-03 | matches | none seen | high |
| [26] | source of a number | G-07 | matches | none seen | medium |
| [18] | basis of the LiF reference | D-05 | matches | none seen | medium |
| [25] | source of a number | intro p. 2 | matches | none seen | medium |

Background, low priority: [1]-[8], [10]-[17], [19], [21]-[23], [27]-[42], [49]-[54]. Records were checked with `verify_citations.py` on DOIs found by Crossref title search (the DOIs are not in the paper): 49 matched; the lookups for [23], [25] and [35] were rate-limited by the server, although the Crossref search had returned matching titles for them; [50] (a handbook) was not checked. No retraction or correction notice was reported for those checked.

**Incomplete citations:** none with a missing list entry. [9] does not fit the sentence that calls it "our previous work" (B-11).

**Uncited work:** none named.
