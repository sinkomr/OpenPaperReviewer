# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: ARPES with in situ K dosing; density calibration from the Fermi wavevector; self-consistent tight-binding (SWMcC plus Hartree) band calculations. Ad hoc items were written for all three. No core card was dropped.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data behind main results available? | C-AVAILABILITY 1 | Data statement |
| P-2 | Is code or analysis detail enough to recompute? | C-AVAILABILITY 2 | Methods, Note 1 |
| P-3 | Do reported values carry uncertainties? | C-UNCERTAINTY 1 | n_eq, energies, W_c |
| P-4 | Are uncertainties propagated (model inputs)? | C-UNCERTAINTY 2 | W_c, n_eq |
| P-5 | Are calibrations described? | C-UNCERTAINTY 3 | E_F, momentum, density |
| P-6 | Is there a comparison where the effect is absent? | C-CONTROLS 1 | pristine vs doped |
| P-7 | Were selection or expectation effects guarded against? | C-CONTROLS 2 | magic-state selection |
| P-8 | Are alternatives tested by measurement? | C-CONTROLS 3 | emergent band |
| P-9 | Is every processing step described? | C-PROCESSING 1 | curvature, energies |
| P-10 | Are raw data shown for headline results? | C-PROCESSING 2 | Fig. 2 |
| P-11 | Do features survive processing choices? | C-PROCESSING 3 | Fig. 2b |
| P-12 | Is evidence in proportion for tier-3 claims? | C-EVIDENCE 1 | route claim |
| P-13 | Are there independent lines of evidence? | C-EVIDENCE 2 | emergent band |
| P-14 | Do conclusions match results? | C-EVIDENCE 3 | abstract, summary |
| P-15 | Any value beyond established limits? | C-EVIDENCE 4 | densities, fields |
| P-16 | Same samples and values everywhere? | C-CONSISTENCY 1 | N, densities, U1 |
| P-17 | Do derived numbers recompute? | C-CONSISTENCY 2 | model numbers |
| P-18 | Do figures show what the text says? | C-CONSISTENCY 3 | Fig. 2c, d, S2 |
| P-19 | Do separate panels show different data? | C-CONSISTENCY 4 | Fig. 2 |
| P-20 | Are sample numbers and replication stated? | C-STATISTICS 1 | ARPES |
| P-21 | Are effect sizes given with uncertainties? | C-STATISTICS 2 | dispersion |
| P-22 | Are analysis choices disclosed? | C-STATISTICS 3 | magic selection |
| P-23 | Does scatter fit the measurement? | C-STATISTICS 4 | Fig. 2d |
| P-24 | Is a claimed narrow band quantified (bandwidth, momentum range, with uncertainty) from the spectra? | ad hoc; benchmark C-001 (which quotes an ARPES bandwidth with uncertainty) | Fig. 2 |
| P-25 | Is the thickness of the probed region established for this sample? | ad hoc; benchmark C-002 (which notes local thickness variation on this platform) | sample |
| P-26 | Is the dosing-to-field-and-density calibration checked against measured quantities? | ad hoc; benchmark C-003 (which calibrates dosing against gating and calculation) | n_eq |
| P-27 | Are the calculations converged in momentum cutoff and sampling at every density shown? | ad hoc; benchmark: a matter of numerical logic | Note 1, Fig. S2 |

## Part B: Reference triage

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [14] Zhang et al., PNAS 2024 | prior in situ doping result motivating the argument | Introduction | matches | none found | medium |
| [23] Zhong et al., arXiv:2607.29022 | basis of sample preparation | Methods | matches | none found | medium |
| [22] Min and MacDonald 2008 | q^N surface dispersion | Discussion | matches | none found | low |

Background, low priority, records checked with no mismatch: [1], [2], [3], [5], [6], [8], [9], [10], [11], [12], [13], [15], [16], [17], [18]. Notices on the record: [8] and [11] have published corrections; no claim of this paper leans on them beyond background. References [4], [7], [19], [20] not checked (background); [21] is the supplement.

Incomplete or placeholder citations: none found.

Relevant work not cited: C-003 (S. Peng et al., arXiv:2612.17551, 10 December 2026), which reports, in heptalayer rhombohedral graphene under in situ surface dosing, a reconstruction into nearly flat bands from surface–dimer anticrossings. It appeared two weeks before this preprint and may be independent concurrent work; a reader would expect it because it bears directly on the novelty of the route.
