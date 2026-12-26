# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards (all seven apply; dropped items: blinding/randomisation from C-CONTROLS 2, significance testing from C-STATISTICS 2, image duplication beyond the figures' own panels).

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available or the analysis described well enough to repeat? | C-AVAILABILITY | whole paper |
| P-2 | Are quoted values given with uncertainty and calibration? | C-UNCERTAINTY | RMSE, voltages, f1/2, phase |
| P-3 | Is there a comparison in which the effect should be absent (ILC off, feedback off)? | C-CONTROLS | Figs. 2-4 |
| P-4 | Are processing steps (filtering, estimator, RMSE window) described? | C-PROCESSING | Figs. 2, 4 |
| P-5 | Do conclusions match results in scope and strength? | C-EVIDENCE | abstract, conclusion |
| P-6 | Is the paper internally consistent (text vs figures, recomputable numbers)? | C-CONSISTENCY | Eqs., Figs. 1-4 |
| P-7 | How many independent runs, cavities and modules support each result? | C-STATISTICS | Figs. 2-4 |

Techniques with ad hoc items: iterative learning control on an SRF cavity; detuning estimation with a state observer. (No items written for the RF hardware.)

| Item | Question | Source | Benchmark |
|---|---|---|---|
| P-8 | Is convergence shown versus trial number, including whether it is monotonic and stable? | ad hoc (ILC) | unverified judgement (standard ILC survey not openly available) |
| P-9 | Are feedback contributions separated from learned feed-forward contributions? | ad hoc (ILC) | unverified judgement |
| P-10 | Is the detuning estimate's dependence on calibrated, offset-free RF signals and known bandwidth addressed? | ad hoc (estimator) | [5], preprint arXiv:2506.21207v2 (C-004) |

## Part B: Reference triage

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [1] | basis of manual phase modulation; filling optimisation | Introduction, Phase ILC | matches (JACoW PDF opened; no DOI) | none seen | medium |
| [2] | need for resonance control in LP | Introduction | matches the JACoW PDF (the DOI has no registry record found by the lookup) | none seen | medium |
| [4] | prior simulation; ILC design and filter | Introduction, ILC, Detuning ILC, Results | matches | none found | high |
| [5] | detuning estimator used for every detuning number | Detuning ILC | matches | none found | high |

Background, low priority: [3] Moore 1993 (record matches; no open copy found).

Incomplete citations: none. Relevant work not cited: none named (no source was opened that a reader would clearly expect).
