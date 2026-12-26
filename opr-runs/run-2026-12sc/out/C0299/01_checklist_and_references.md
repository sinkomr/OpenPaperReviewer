# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: (i) high-pressure electrical transport with field; (ii) synchrotron powder XRD with structure assignment from prediction. Ad hoc items are written for both. Core-card items dropped: protection against expectation (randomization or blinding does not apply to single-cell physics measurements); code availability (no custom code claimed; kept only as data availability).

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind Figs. 1-5 available? | C-AVAILABILITY | whole paper |
| P-2 | Do samples, values and units agree across text, figures, abstract and listing? | C-CONSISTENCY | all |
| P-3 | Can derived numbers (slopes, Hc2, ξ, d-spacings) be recomputed? | C-CONSISTENCY | Figs. 3-5 |
| P-4 | Do figures show what the text says, and do separate measurements show separate data? | C-CONSISTENCY | Figs. 1-5 |
| P-5 | Is there a control (no H source, or a non-superconducting contact set)? | C-CONTROLS | transport |
| P-6 | Are ordinary alternatives for the resistance drops and the phase assignment tested? | C-CONTROLS | Figs. 1, 2, 5 |
| P-7 | Is the evidence proportionate to a new-superconductor claim, from more than one kind of measurement? | C-EVIDENCE | headline |
| P-8 | Are conclusions stated no more strongly than the results? | C-EVIDENCE | abstract, conclusion |
| P-9 | Are processing steps (onset criterion, fits, background) described? | C-PROCESSING | Figs. 1-5 |
| P-10 | Is the number of synthesis runs and replicates stated? | C-STATISTICS | all |
| P-11 | Do Tc, pressure, Hc2, ξ and lattice constants carry uncertainties? | C-UNCERTAINTY | all |
| P-12 | Zero resistance (the noise floor is the reviewer's addition) in the sample and transition that carry the headline Tc? | ad hoc: transport; benchmark Eremets et al., arXiv:2201.05137 | Figs. 1, 2 |
| P-13 | Does the transition move down in field, and are several contact combinations compared to separate percolation artefacts? | ad hoc: transport; same benchmark | Figs. 1, 4 |
| P-14 | Is superconductivity tested by isotope substitution or magnetic screening? | ad hoc: transport; same benchmark | headline |
| P-15 | Are all XRD peaks indexed or attributed, with a refinement and intensities that fit the model? | ad hoc: XRD; checked by arithmetic (unverified judgement as a field standard) | Fig. 5 |
| P-16 | Is the phase identified in the same sample and pressure as the transport? | ad hoc: XRD; unverified judgement | Fig. 5 |

## Part B: Reference triage

Record check by DOI lookup (scripts/verify_citations.py), 36 of 37 identifiers tried matching. No notices were reported for any of them.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [38] Zhong et al., PRL 116, 057002 (2016) | theoretical basis of the phase assignment and structure | Results and discussions | matches | high |
| [12] Drozdov et al., Nature 525, 73 (2015) | comparison (SH3, the other chalcogen hydride) | Intro | matches | medium |
| [17] Li et al., Nat. Commun. 13, 2863 (2022) | support for multi-step transitions | Results | matches | medium |
| [13], [18] | support for multi-step transitions | Results | matches | medium |
| [34] Jia et al., Crystals 10, 1116 (2020) | basis of the DAC method | Experimental | matches | low |

Background, low priority (records match): 1, 2, 4-11, 14-16, 19-30, 32, 33, 35-37. Not checked: 3 (no DOI), 31 (the identifier tried was not found; the DOI was supplied by the reviewer, not the paper, so this says nothing about the reference).

Incomplete citations: none found. The WHH and Pauli-limit formulae are used without a reference.
