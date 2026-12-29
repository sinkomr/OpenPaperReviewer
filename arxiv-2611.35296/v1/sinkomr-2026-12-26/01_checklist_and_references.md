# Phase 1: checklist and reference triage

Techniques: cryogenic S21 sweeps of MKID arrays; LED optical mapping; collision statistics. Ad hoc items written for the last two.

## Part A: checklist

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and analysis code available or described well enough to repeat? | C-AVAILABILITY | Secs. 4.3-4.4 |
| P-2 | Do quoted quantities carry uncertainties with a stated meaning? | C-UNCERTAINTY | Secs. 5.1-5.3 |
| P-3 | Is there a control showing the mapping assigns correctly (repeat, second method, known positions)? | C-CONTROLS | Sec. 4.4 |
| P-4 | Are alternatives to the headline interpretations tested? | C-CONTROLS | Secs. 5.2, 5.4 |
| P-5 | Are processing steps and thresholds stated, and manual steps quantified? | C-PROCESSING | Secs. 4.3-4.4 |
| P-6 | Does each abstract and conclusion statement trace to a result? | C-EVIDENCE | Abstract, Secs. 1, 6 |
| P-7 | Do numbers, sample lists and materials agree across sections and figures? | C-CONSISTENCY | all |
| P-8 | Can derived numbers be recomputed from the values given? | C-CONSISTENCY | Table 1, Secs. 3, 5 |
| P-9 | Are the excluded data and exclusion rules disclosed? | C-STATISTICS | Sec. 5.1 |
| P-10 | Is the yield defined, with its denominator, and is assignment accuracy reported separately from the fraction assigned? | ad hoc; benchmark Middleton et al. (doi:10.1109/TASC.2024.3517564), which defines yield as mapped over designed | Sec. 5.1 |
| P-11 | Is optical cross-talk of the LED mapper measured? | ad hoc; benchmark Shroyer et al. (doi:10.1063/5.0103968), requirement that one LED illuminate one element | Secs. 3.4, 6 |
| P-12 | Is the collision criterion stated unambiguously and matched to what is counted? | ad hoc; benchmark Middleton et al. (resonators within five linewidths) | Sec. 5.3, Table 1 |

No core card dropped. No user concerns.

## Part B: references

Records were looked up with verify_citations.py using DOIs from the Crossref record of the published version. The script compared identifiers with title strings only, so its "first_author, year" mismatch flags are artefacts of the input; the returned titles and first authors agree with the reference list. No retraction or correction notice was reported.

| Ref | Role | Cited | Record | Priority |
|---|---|---|---|---|
| 5 Middleton et al., 280 GHz LED mapping | prior LED mapping; basis for "previous implementations" | Sec. 1 | matches | high |
| 6 Martsen et al., SPT-3G+ mapper | prior LED mapping | Sec. 1 | matches | medium |
| 8 Shroyer et al., LED module | prior LED mapping | Sec. 1 | matches | medium |
| 11 Huber et al., 850 GHz detectors | array design | Sec. 2.1 | matches | medium |
| 17 Austermann et al., feedhorns | feedhorns minimize cross-talk | Sec. 2.2 | matches | medium |

Background, low priority: 1, 2, 3, 4, 7, 9, 10, 12, 13, 14, 15, 16. References 10 and 15 have no identifier: not checked.

Incomplete citation: "(Xinglight, 2026)" (p. 6) has no entry in the reference list.

Relevant work not cited: Huber et al., "CCAT: Characterization of the first science-grade MKID array for the Prime-Cam 850 GHz module", arXiv:2608.05072 (August 2026), which reports sweeps of all 12 networks of what appears to be the same array and cites this paper. It gives a reader the whole-array yield context and the shorted/unshorted design.
