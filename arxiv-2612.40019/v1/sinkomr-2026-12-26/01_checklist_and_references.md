# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques that carry the headline: (i) cw-ODMR lineshape magnetometry with derivative fitting; (ii) multiphoton spin-resonance assignment by Floquet theory; (iii) Lindblad simulation with inhomogeneous noise. Ad hoc items were written for all three. No core card was dropped. No user concerns.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available for the headline results? | C-AVAILABILITY | p. 20 |
| P-2 | Do quoted quantities carry uncertainties that include reproducibility, not only fit errors? | C-UNCERTAINTY | Table I |
| P-3 | Are the RF field, static field and filter response calibrated? | C-UNCERTAINTY | Sec. II B |
| P-4 | Is there a control in which the claimed effect should be absent? | C-CONTROLS | Sec. III, IV |
| P-5 | Are alternative explanations tested by measurement? | C-CONTROLS | Sec. III A, IV C |
| P-6 | Is every processing step described well enough to repeat? | C-PROCESSING | App. B 2 |
| P-7 | Do the features survive other processing choices, and is raw data shown? | C-PROCESSING | Figs. 8, 12 |
| P-8 | Is the evidence proportionate, and are conclusions no stronger than results? | C-EVIDENCE | abstract, Sec. V |
| P-9 | Do text, tables and figures agree? | C-CONSISTENCY | whole paper |
| P-10 | Can derived numbers be recomputed? | C-CONSISTENCY | Sec. III, IV, App. B |
| P-11 | Is the number of repeated scans and samples stated? | C-STATISTICS | Sec. II, IV |
| P-12 | Is the scatter consistent with the quoted uncertainties? | C-STATISTICS | Figs. 8, 12 |
| P-13 | Is a sensitivity claim backed by a measured noise level or field per root hertz? Benchmark: Dréau et al., arXiv:1108.0178; Barry et al., arXiv:1903.08176 | ad hoc (i) | Sec. IV A |
| P-14 | Is the RF-power optimum bracketed for every compared line? Benchmark: Dréau et al. | ad hoc (i) | Table I |
| P-15 | Are line assignments tested against predicted positions and power dependence? Benchmark: Singh et al., arXiv:2112.10211 | ad hoc (ii) | Secs. III B-F |
| P-16 | Are the analytic expressions compared with numerics or data? (unverified judgement) | ad hoc (ii) | Sec. III, App. A |
| P-17 | Is the simulated noise and linewidth regime the measured one? Benchmark: Barry et al. (power broadening limits cw-ODMR) | ad hoc (iii) | Sec. IV B, C |

## Part B: Reference triage

Record check by DOI lookup (scripts/verify_citations.py) where listed; the paper's list carries no identifiers, so DOIs were supplied by the review.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [31] Falk 2014 | source of a number (d∥) | p. 18; p. 9 | matches | none found | high |
| [67] Simin 2016 | source of g3⊥ | p. 3 | matches | none found | high |
| [51] Singh 2022 | cw DQ read-out; method basis | pp. 1, 3, 20 | matches | none found | high |
| [60] Lekavicius 2022 | sample growth; coherence gain | pp. 2 | matches | none found | high |
| [68] Sosnovsky 2021 | explanation of dips; 9-level model | pp. 3, 6 | matches | none found | medium |
| [58] Dréau 2011 | basis of optimization | p. 15 | matches | none found | medium |
| [8] Barry 2020 | sensitivity formula | pp. 1, 15, 18 | not checked | not checked | medium |
| [24] Lekavicius 2023 | background (magnetometry in purified SiC) | p. 1 | matches | correction recorded on Crossref (2023-05-10); the notice itself could not be opened | low |
| [25] Kraus 2014 | background | p. 1 | matches | none found | low |
| [86] Abraham 2021 | background (SQ lines used for sensing) | p. 15 | matches | none found | low |
| [95] Tibiássy | related study, listed as unpublished | p. 20 | not checked (no identifier) | not checked | low |

Background, low priority, not checked (no DOI or arXiv identifier in the list): [1]-[7], [9]-[23], [26]-[30], [32]-[50], [52]-[57], [59], [61]-[66], [69]-[85], [87]-[94].

**Incomplete citations.** [95] has no venue or identifier.

**Relevant work not cited.** D. Simin et al., arXiv:1505.00176 (Phys. Rev. Applied 4, 014009, 2015): room-temperature cw ODMR of V2 centres in 4H-SiC in which the double-slope outer resonances are used for vector magnetometry. A reader would expect it next to the statement about first demonstration of DQ sensing.
