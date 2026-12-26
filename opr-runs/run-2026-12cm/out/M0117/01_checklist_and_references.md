# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: fluorescence microscopy of giant vesicles with counting of phase-separated vesicles; osmotic down-shock; PEG-lipid grafting; mean-field free-energy modelling. Ad hoc items are written for all four.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | whole paper |
| P-2 | Are uncertainties given and carried through (Tm, shifts, S, δT)? | C-UNCERTAINTY | Figs. 2-3, p. 16, 20 |
| P-3 | Are temperature and composition calibrations described? | C-UNCERTAINTY | Methods |
| P-4 | Is there a control in which the effect should be absent (isotonic dilution; non-PEG lipid substitution)? | C-CONTROLS | Figs. 1-3 |
| P-5 | Randomization or blinding in scoring vesicles? | C-CONTROLS | Figs. 1-3 |
| P-6 | Are ordinary alternatives tested by measurement? | C-CONTROLS | tension and grafting claims |
| P-7 | Are processing steps (classification, fitting) described? | C-PROCESSING | Figs. 1-3 |
| P-8 | Evidence in proportion to each claim; independent lines; conclusions matched to results | C-EVIDENCE | abstract, conclusion |
| P-9 | Are values within established limits (tension against rupture)? | C-EVIDENCE | p. 15 |
| P-10 | Same samples and values everywhere; numbers recomputable; figures show what the text says | C-CONSISTENCY | whole paper |
| P-11 | Number of independent preparations; scatter fits the method; effect sizes | C-STATISTICS | Figs. 1-3 |
| P-12 | Is light-induced oxidation of dye-labelled membranes, which can itself promote domains, excluded (illumination stated, controlled)? Benchmark C-011 | ad hoc | Methods |
| P-13 | Is the miscibility temperature obtained per sample set with a stated uncertainty and number of preparations? Benchmark C-012 | ad hoc | Fig. 2c,d |
| P-14 | Is the membrane tension measured or bounded by the lysis tension? Benchmark C-002, C-003 | ad hoc | tension claims |
| P-15 | Is PEG-lipid partitioning between Lo and Ld measured rather than assumed? Benchmark C-001 | ad hoc | Fig. 3 |
| P-16 | Does the model's parameter choice and approximation control the stated number (sensitivity)? Unverified judgement, no benchmark | ad hoc | Sec. III |

No core card was dropped. The panels of Figs. 1 and 2 are separate images at the resolution viewed; no duplication was seen.

## Part B: Reference triage

Record checks were made with `verify_citations.py` using DOIs found by the reviewer where the paper gave none.

| Ref | Role | Record | Notices | Priority |
|---|---|---|---|---|
| [34] Evans & Heinrich 2003 | source of the 30-130 mN/m tension that sets S | matches | none found | high |
| [38], [47], [14] | numbers for S (note, area per lipid, κ) | [47], [14] match | none found | high |
| [26] Imam 2016 | crowding suppression; partitioning of PEG-lipids | matches | none found | high |
| [29] Zeno 2016 | partitioning, crowding | matches | none found | medium |
| [19] Wongsirojkul 2020 | tension shifts miscibility temperature; vesicle method | matches | none found | high |
| [9] Komura 2004 | theoretical basis of the model | matches | none found | high |
| [18] Hamada 2011 | tension-induced separation | matches | none found | medium |
| [20] Yamazaki 2026 | separation at ≈50 mN/m Laplace estimate | matches | none found | medium |
| [24] Gordon 2008 | prior fluctuation-suppression mechanism | matches | none found | medium |
| [25] Uline 2012 | opposite prediction | matches | none found | medium |
| [35] Gunderson 2018 | comparison of temperature shift | matches | none found | medium |
| [36] Portet 2012 | opposite experimental result | matches | none found | medium |
| [31] Yoon 2010 | membrane stiffening on ordering | matches | none found | medium |
| [37] Kuroyanagi 2026 | recent aspiration study | matches | none found | low |
| [27] Sakuma 2024 | background | matches doi:10.1016/j.bpj.2024.01.014 (a first lookup with a wrong DOI of the reviewer's choosing did not match) | none found | low |

Background, low priority, record matches: [1]-[5], [7], [8], [10], [11], [13]-[17], [21]-[23], [28], [30], [32], [33], [39], [40], [42], [45], [46]. Not checked (no DOI looked up): [6], [12], [41], [43], [44].

Incomplete citations: none seen in the text. [38] is a note rather than a reference. Relevant uncited work: none named.
