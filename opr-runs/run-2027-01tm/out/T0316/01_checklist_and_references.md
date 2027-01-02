# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: critical-current (switching) measurements of Corbino and linear Josephson junctions under field cooling; diode-efficiency analysis; tight-binding modelling. Ad hoc items were written for the first and third.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are the data behind the main results available? | C-AVAILABILITY 1 | data statement |
| P-2 | Is the analysis and model code available or fully described? | C-AVAILABILITY 2 | Methods, SI V |
| P-3 | Do headline quantities carry uncertainties, with their origin? | C-UNCERTAINTY 1, 2 | Figs. 2, 4; ED Fig. 3 |
| P-4 | Is current and field calibration (including remanent field) described? | C-UNCERTAINTY 3 | Methods |
| P-5 | Is there a comparison in which the effect should be absent, shown to be absent? | C-CONTROLS 1 | Fig. 4, ED Fig. 4 |
| P-6 | Were steps taken to keep expectation from shaping the data (fixed criterion, fixed order)? | C-CONTROLS 2 | Methods |
| P-7 | Is every ordinary alternative to each headline interpretation tested by measurement? | C-CONTROLS 3 | pp. 4–5 |
| P-8 | Is each processing step from raw I–V to Ic and η described? | C-PROCESSING 1 | Methods |
| P-9 | Are unprocessed data shown for the headline result? | C-PROCESSING 2 | Fig. 2a,b |
| P-10 | Do the features survive reasonable processing choices (Ic criterion)? | C-PROCESSING 3 | Fig. 2 |
| P-11 | Is the evidence proportionate to tier-3 claims? | C-EVIDENCE 1 | abstract |
| P-12 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | Figs. 2–4 |
| P-13 | Does each conclusion correspond to a result, no more strongly stated? | C-EVIDENCE 3 | abstract, p. 5 |
| P-14 | Does any value lie beyond established limits? | C-EVIDENCE 4 | ED Table 1 |
| P-15 | Same samples and values everywhere? | C-CONSISTENCY 1 | whole paper |
| P-16 | Can derived numbers be recomputed? | C-CONSISTENCY 2 | ED Table 1, SI |
| P-17 | Do figures show what the text says, with correct labels? | C-CONSISTENCY 3 | all figures |
| P-18 | Do separate measurements show separate data? | C-CONSISTENCY 4 | Figs. 2, 4, ED |
| P-19 | Is the number of devices, cool-downs and sweeps stated? | C-STATISTICS 1 | Methods |
| P-20 | Are conclusions based on effect sizes with uncertainties? | C-STATISTICS 2 | Fig. 2, ED Fig. 3 |
| P-21 | Are data selection and ranges quoted disclosed? | C-STATISTICS 3 | p. 4 |
| P-22 | Is the scatter consistent with the measurement? | C-STATISTICS 4 | Figs. 2, 4 |
| P-23 | Is the switching-current criterion stated, and is the stochastic spread of switching currents measured? | ad hoc: Fulton and Dunkleberger, PRB 9, 4760 (1974) [C-014] | Methods |
| P-24 | Is ΔIc large compared with the current step and the AC excitation? | ad hoc: unverified judgement | Methods, ED Fig. 3 |
| P-25 | Is a topologically trivial route to parity-dependent diode polarity excluded? | ad hoc: Huang and Wang, arXiv:2607.04104 [C-001] | Figs. 3, 4 |
| P-26 | Is node lifting or a higher harmonic kept separate from inhomogeneity and edge effects? | ad hoc: Laubscher and Sau, PRB 111, 235442 [C-006] | Figs. 1, 4 |
| P-27 | Is the tight-binding model specified well enough to reproduce (parameters, impurity, trivial counterpart)? | ad hoc: unverified judgement | Fig. 3, SI V |

No core card was dropped.

## Part B: Reference triage

Records were looked up on Crossref (title search) and, for the load-bearing ones, by identifier with `verify_citations.py` (14 of 14 match).

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [28] Lesser et al. | basis of the theoretical model | pp. 3–5, SI V | matches; published as PRB 113, 174511 (2026), cited as "Preprint (2026)" | none found | high |
| [8] Fu and Kane | theoretical basis | p. 1 | matches | none found | high |
| [9] Grosfeld and Stern | theoretical basis (vortex Majorana modes) | pp. 1–2 | matches | none found | high |
| [37] Costa et al. | source of a statement about 3DTI junctions; JDE ingredients | pp. 2, 4 | matches | none found | high |
| [38] Banerjee et al. | same | p. 2 | matches | none found | high |
| [39] Lotfizadeh et al. | same | p. 2 | matches | none found | high |
| [24] Laubscher and Sau | support for an alternative explanation | pp. 1, 5 | matches | none found | medium |
| [44] Hoefer et al. | basis of the capping method | p. 2, SI I | matches | none found | medium |
| [49] Misawa et al. | single-surface transport | p. 2 | matches | none found | medium |
| [36] Zhang et al. | prior work on 3DTI Corbino junctions | p. 2 | matches | none found | medium |
| [40] Kushwaha et al. | material properties | p. 2 | matches | none found | medium |
| [50] Flensberg | OTBK transparency | p. 3, SI III | matches; the record has three authors, the entry lists one | none found | medium |
| [30–32] | braiding and vortex control proposals | pp. 2, 5 | matches (title search) | none found | low |

Background, low priority: [1]–[7], [10]–[23], [25]–[27], [29], [33]–[35], [41]–[48], [51]–[56] (apart from the entries above). Records with a publisher correction on Crossref: [19] (doi:10.1038/s42005-020-0385-4) and [45] (doi:10.1038/srep14147); no claim rests mainly on either. References without an identifier that the title search did not resolve ([1], [3], [4], [6], [10], [12], [15], [17], [35], [38], [52]) are marked not checked, except [12] and [38], which were confirmed by identifier.

Incomplete citations: [28] is given as "Preprint (2026)" with no identifier (a preprint, arXiv:2601.14364, and a journal record exist).

Relevant uncited work: Huang and Wang, arXiv:2607.04104 (a later work, which could not have been cited in v1; it tests this paper's central interpretation).
