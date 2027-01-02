# Phase 1: Checklist and reference triage

## Part A: Checklist
Techniques: laser ARPES, EDS, resistivity against temperature. Ad hoc items written for ARPES and transport. No core card dropped; C-AVAILABILITY code item applies only to analysis description.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and analysis available? | C-AVAILABILITY | Sec. VI |
| P-2 | Do values carry uncertainties and calibration? | C-UNCERTAINTY | Figs. 2, 5, 6; Table I |
| P-3 | Are there controls, and are alternatives tested? | C-CONTROLS | Figs. 5, 6 |
| P-4 | Is processing and fitting described? | C-PROCESSING | Figs. 2, 4, 5 |
| P-5 | Is evidence in proportion to each conclusion? | C-EVIDENCE | abstract, Sec. IV |
| P-6 | Do values, units, labels and panels agree across the paper? | C-CONSISTENCY | all |
| P-7 | Is the number of independent samples stated? | C-STATISTICS | all |
| P-8 | Is surface aging or adsorption after cleaving controlled (time, vacuum, temperature)? | ad hoc ARPES; benchmark Jiang et al., arXiv:1205.0032 | Figs. 1-3 |
| P-9 | Are Fermi-surface maps consistent with crystal symmetry after angle-to-momentum conversion? | ad hoc ARPES; unverified judgement (geometry) | Fig. 1a-c |
| P-10 | Is surface conduction separated from bulk by thickness dependence, Hall analysis, quantum oscillations or gating? | ad hoc transport; benchmark Ren et al., arXiv:1011.2846 | Fig. 6 |
| P-11 | Are sample geometry, contacts and thickness of the transport crystals given? | ad hoc transport; benchmark Ren et al. | Fig. 6 |

## Part B: Reference triage
Records of [1]-[16] and [18] match by DOI lookup (scripts/verify_citations.py), with no notices reported. [17] (I. I. Klimovskikh et al., ACS Nano 19, 36411) carries no identifier in the paper; a DOI guessed by the reviewer returned no record and a web search did not find it: not checked.

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| [14] Jiang 2012 | support for bulk band, air/H statements | Secs. I, III | matches | high |
| [13] Chen 2012 | air exposure | Sec. I | matches | medium |
| [18] Wu 2015 | analogy for Lifshitz transition | Sec. III | matches | high |
| [8] Kushwaha 2014 | BiSeTe tuning | Sec. I | matches | medium |
| [9] Kushwaha 2016 | BiSeTe tuning | Sec. I | matches | medium |
| [12] Roushan 2009 | backscattering | Sec. I | matches | low |
| [5]-[7] | prior ARPES | Sec. I | matches | low |
| [1] Qi and Zhang 2010 | background definition | Sec. I | matches | low |

Background, low priority, records match: [2], [3], [4], [10], [11], [15], [16]. [17]: not checked.

**Incomplete citations:** none in the text; [17] has no DOI.

**Relevant work not cited:** Ren et al., Phys. Rev. B 82, 241306 (2010), arXiv:1011.2846, on Bi2Te2Se with ρ > 1 Ω·cm and a measured surface share of about 6%: the closest test of the inference from a high resistivity to surface-dominated conduction.
