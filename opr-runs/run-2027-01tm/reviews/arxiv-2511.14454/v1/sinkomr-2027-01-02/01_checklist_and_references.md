# Checklist and reference triage

Order note: the reference records were checked before Phase 2, but this file was written after the Phase 3 blocks; the items below are the ones applied there.

## Part A: Checklist

Techniques: low-temperature dc/differential-conductance transport in high-resistance Hall bars; magnetotransport (Hall, WAL); MBE growth with AFM; four-band model estimate. Ad hoc items were written for the first and for the thickness/gap identification (P-9, P-10, P-14, P-15, P-16).

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Does the scatter and noise floor match the measurement and support the features read? | C-STATISTICS | Figs. 4-7, S4 |
| P-2 | Do values, samples and units agree across text, figures and supplement? | C-CONSISTENCY | all |
| P-3 | How many independent films and devices underlie each result? | C-STATISTICS | §V-VII |
| P-4 | Is there a control that separates hybridization from other causes? | C-CONTROLS, C-EVIDENCE | Figs. 6, 7, S4 |
| P-5 | Do figures show what the text says? | C-CONSISTENCY | Figs. 5, 7 |
| P-6 | Are quantities given with uncertainty, definition and consistent units? | C-UNCERTAINTY | Hall densities, gap values |
| P-7 | Do conclusions match results in scope? | C-EVIDENCE | abstract, §VII |
| P-8 | Are ordinary explanations of each feature tested? | C-CONTROLS | peaks, field dependence |
| P-9 | Are thickness, coverage and roughness quantified for every film compared? (benchmark: Taskin et al. 2012, C-001) | ad hoc | §III, Fig. 2 |
| P-10 | For GΩ channels, are amplifier input impedance, leakage and noise floor stated? (unverified judgement) | ad hoc | Figs. 4, 5 |
| P-11 | Are device selection and exclusions disclosed? | C-STATISTICS | §VII, SM §3 |
| P-12 | Are literature comparisons and novelty statements stated against the relevant prior work? | C-EVIDENCE | §I, §VI |
| P-13 | Are model parameters and processing steps given? | C-PROCESSING | Fig. 1, V_gap |
| P-14 | Is an energy scale obtained from activation analysis with the transport regime identified? (benchmark: Huang, Skinner, Shklovskii, C-004) | ad hoc | §VI, SM §3 |
| P-15 | Is a hybridization origin shown by a thickness series with disorder considered? (benchmarks: C-001, C-008) | ad hoc | §V, §VII |
| P-16 | Is QSH absence or presence tested in a geometry sensitive to edge transport? (unverified judgement) | ad hoc | §V |
| P-17 | Are data and code available? | C-AVAILABILITY | whole paper |

No core card was dropped.

## Part B: Reference triage

Records checked with `verify_citations.py` by identifier.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [19] | sole support for prior BST gap evidence | §I | matches (published online 2012) | none | high |
| [39] | support for field-induced gap | §VI | matches | none | medium |
| [23] | basis of interpolation | §II | matches (title as cited differs from the record title) | none | medium |
| [35] | explanation of small/large gaps | §V, §VII | matches (found by title) | none | high |
| [40] | comparison model for field crossover | §VI | matches | none | medium |
| [41] | disorder explanation of IV gap | §VI, SM | matches | none | high |
| [14] | basis of Fig. 1 model | §II | matches | none | medium (not read) |
| [16], [38] | model limitations | §V | matches | none | low |
| [52] | g-factor 10-30 | §VI | matches by title (volume 24, p.504, 1967) | none | medium (not opened) |

Background, low priority: [1]-[5], [7]-[11], [13] (erratum on record: doi:10.1038/nphys1779), [15]-[18], [20]-[22], [25], [26], [32], [34], [36], [37] match. [6] is cited as Science 318, 799; the record gives page 766. [12], [24], [27]-[31], [33], [43]-[51]: not checked or notes.

Incomplete citations: none found. Reference [42] points to the supplement.

Relevant work not cited: Taskin, Sasaki, Segawa, Ando, PRL 109, 066803 (2012), thickness-dependent transport of ultrathin Bi2Se3 discussing hybridization; Liao et al., PRL 114, 216601 (2015), localization in ultrathin (Bi,Sb)2Te3; Middleton and Wingreen, PRL 71, 3198 (1993), length-proportional conduction threshold in disordered dot arrays.
