# Checklist and reference triage

## Part A: Checklist
Techniques: MOCVD growth/regrowth; Hall, TLM, C-V; DC FET characterisation; three-terminal off-state breakdown; 2D electrostatic simulation; literature benchmarking. Ad hoc items were written for DC/TLM, breakdown, figure of merit and simulation.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data available? | C-AVAILABILITY | whole paper |
| P-2 | Is analysis (fits, RON extraction) described well enough to repeat? | C-AVAILABILITY | Fig. 2, 3, 5b |
| P-3 | Do headline quantities carry uncertainties? | C-UNCERTAINTY | abstract |
| P-4 | Are uncertainties carried into derived values? | C-UNCERTAINTY | PFOM, Rc |
| P-5 | Are instruments/calibrations described? | C-UNCERTAINTY | breakdown, C-V, composition |
| P-6 | Is there a control for the Al2O3, SiNx or modulation doping? | C-CONTROLS | design |
| P-7 | Are alternatives tested by measurement? | C-CONTROLS | mobility, breakdown |
| P-8 | Is every processing step stated? | C-PROCESSING | RON, fits |
| P-9 | Is each conclusion traceable to a result? | C-EVIDENCE | conclusion |
| P-10 | Is there more than one line of evidence for headline values? | C-EVIDENCE | VBR, RON |
| P-11 | Are values beyond established limits accounted for? | C-EVIDENCE | simulated field |
| P-12 | Same samples and values everywhere? | C-CONSISTENCY | text, figures |
| P-13 | Can derived numbers be recomputed? | C-CONSISTENCY | PFOM, fields, parasitics |
| P-14 | Do figures show what the text says? | C-CONSISTENCY | Fig. 3, 5 |
| P-15 | Are separate measurements separate data? | C-CONSISTENCY | Fig. 4a traces |
| P-16 | Is the number of devices stated? | C-STATISTICS | VBR, DC |
| P-17 | Are selection rules disclosed? | C-STATISTICS | "representative" devices |
| P-18 | Is RON,sp normalised to an active area including contact transfer length? | ad hoc (benchmark C-004) | PFOM |
| P-19 | Is the RON definition (differential or at a stated bias) given and compatible with the output knee? | ad hoc (unverified judgement) | Fig. 3a |
| P-20 | Are breakdown criterion and gate current reported so that the failing path is known? | ad hoc (unverified judgement) | Fig. 4 |
| P-21 | Are simulation inputs stated and the peak field reported in every material? | ad hoc (unverified judgement) | Fig. 5a |
| P-22 | Do benchmark points use comparable definitions and include the best reports? | ad hoc (benchmark C-004, C-007) | Fig. 5b |

No core card dropped. The "scatter" question of C-STATISTICS is not applicable beyond the TLM plot.

## Part B: Reference triage
Records checked with verify_citations.py (DOI lookup). No notices were reported.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [7] | comparison; source of ">10 kV" | Intro, Fig. 5b | matches | medium |
| [8] | source of "up to 1 GW/cm2" | Intro | matches | medium |
| [15] | benchmark point; field management | Intro, Fig. 5b | matches (arXiv version read) | medium |
| [19] | MODFET-marker benchmark | Fig. 5b | matches | high |
| [34] | MODFET benchmark; "largely unexplored" | Intro, Fig. 5b | matches | high |
| [35] | MODFET benchmark for the PFOM record | Intro, Fig. 5b | matches | high |
| [38] | mobility comparison | Sec. III | matches | medium |

Background (record checked, low priority): [1]–[6], [9]–[14], [16]–[18], [20]–[22], [25]–[31], [36], [37] match. [24] registry year 2018 against 2019 as cited (online/issue year; low priority). [32] and [33] match on a later retry. [23] not checked: the registry lookup was rate-limited (HTTP 429).

Placeholders: none found. Uncited relevant work: none asserted.
