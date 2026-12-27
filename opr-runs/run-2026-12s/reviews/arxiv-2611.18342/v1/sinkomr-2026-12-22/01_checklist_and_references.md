# Phase 1: checklist and reference triage

## Part A: checklist

Techniques: dual-gated quantum Hall magnetotransport; density calibration from Hall data; 8-band k.p Landau-level calculation; two-level perturbative model and its fit. Ad hoc items were written for the dual-gate quantum Hall, k.p and fitting techniques.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data for the main results deposited with an identifier? | C-AVAILABILITY 1 | p.10 |
| P-2 | Is analysis described well enough to repeat? | C-AVAILABILITY 2, C-PROCESSING 1 | SI C |
| P-3 | Do headline quantities carry uncertainties, carried through? | C-UNCERTAINTY 1, 2 | pp.8, 12 |
| P-4 | Is the density calibration described and independent of what it tests? | C-UNCERTAINTY 3 | SI C |
| P-5 | Is there a case where the effect should be absent, and is it absent? | C-CONTROLS 1 | Figs. 1, 2 |
| P-6 | Are ordinary alternatives tested by measurement? | C-CONTROLS 3 | Sec. III |
| P-7 | Do features survive processing choices, and is raw data shown? | C-PROCESSING 2, 3 | Figs. 2a, S2-S5 |
| P-8 | Is the evidence proportionate to the headline claims, with independent lines? | C-EVIDENCE 1, 2 | abstract |
| P-9 | Do conclusions match results in scope? | C-EVIDENCE 3 | abstract, Sec. III |
| P-10 | Do numbers agree and recompute? | C-CONSISTENCY 1-3 | all |
| P-11 | Is the number of devices stated and the conclusion worded to it? | C-STATISTICS 1 | all |
| P-12 | Is inter-surface hybridization, which a field-induced splitting of the two surfaces requires, identified and quantified? | ad hoc; benchmark Zyuzin & Burkov (2011) [C-001] | Secs. II.B, II.C |
| P-13 | Is the splitting energy measured by something that depends on energy (activation, field or temperature dependence), not only on level counting? | ad hoc; unverified judgement | Fig. 4c |
| P-14 | Are interaction-driven splittings considered? | ad hoc; unverified judgement | Sec. III |
| P-15 | Is the k.p splitting given with its sensitivity to the potential profile and band parameters? | ad hoc; unverified judgement | SI D |

Core items dropped: C-CONTROLS 2 (blinding) and C-STATISTICS 2-4 (no statistical tests or replicated samples) and C-EVIDENCE 4 (no value beyond an established limit).

## Part B: reference triage

Record check by DOI lookup (scripts/verify_citations.py), 2026-12-22.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [4] | comparison for the independent-Dirac picture | pp.1, 2 | matches | none | medium |
| [7] | background on surface-state QHE and missing plateaus | pp.1, 3 | matches | none | high (bears on the splitting mechanism) |
| [8] | screening, parameters | pp.1, 3, 12 | matches | none | high (same thickness, symmetric gating) |
| [19] | theoretical basis of isoparity | pp.1, 2, 5, 6 | matches | none | high |
| [20] | theoretical basis (electrostatic field anticommutes) | p.6 | matches | none | medium |
| [9], [10] | Volkov-Pankratov states | pp.1, 8 | matches | none | low |
| [11] | gate electrostatics | pp.1, 3, 9 | matches | none | low |
| [17], [18] | size of BIA | pp.2, 5 | not checked (books) | not checked | medium |
| [22], [23] | k.p parameters and code | pp.2, 12 | matches | none | medium |
| [26] | transport regimes, level bunching | pp.3, 8 | matches | none | low |

Background, low priority: [1], [2], [3], [12], [14], [21], [24], [25] match; [5], [6], [13], [15], [16], [27] not checked. No notice was reported on any record looked up.

Incomplete citations: [27] (a data set with no repository, DOI or URL).

Relevant work not cited: A. A. Zyuzin and A. A. Burkov, Phys. Rev. B 83, 195413 (2011) [C-001], and H. Li, L. Sheng and D. Y. Xing, arXiv:1104.3407 [C-002], on hybridized thin-film Landau levels; a reader would expect them because they state when a field splits the two surfaces.
