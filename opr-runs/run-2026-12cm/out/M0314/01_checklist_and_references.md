# Phase 1: Checklist and references

## Part A: Checklist

Techniques behind the headline: tight-binding model of a topological lattice; full-wave acoustic simulation; acoustic field mapping and Fourier analysis; perturbation and disorder tests. Ad hoc items are written for the topological-model analysis, the field mapping and the disorder test.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data, code, geometry and supplement available to check the work? | C-AVAILABILITY | whole paper |
| P-2 | Do measured values carry uncertainties, with calibration and processing traceable? | C-UNCERTAINTY | Figs. 3-5 |
| P-3 | Is there a control in which the effect should be absent, and is it shown? | C-CONTROLS | Figs. 4, 5 |
| P-4 | Are the k-space maps' processing steps described and their features robust to them? | C-PROCESSING | Figs. 3-5 |
| P-5 | Is the evidence as strong as the claim ("symmetry-free", "intrinsic robustness")? | C-EVIDENCE | abstract, conclusion |
| P-6 | Do text, captions and figures agree, and do separate panels show separate data? | C-CONSISTENCY | whole paper |
| P-7 | Are replication and number of disorder realizations stated? | C-STATISTICS | Fig. 5 |
| P-8 | Is gaplessness without symmetry shown to survive changes of edge termination or edge potential? (Benchmark: Deng et al., Nat. Commun. 11, 3227 (2020) [C-001]; Yang et al., PRL 107, 066602 (2011) [C-004]) | ad hoc | p.5, Fig. 2e, Fig. 5 |
| P-9 | Is the symmetry actually required (translation) identified, and is backscattering by short-range, spin-mixing disorder tested? (Benchmark: Feng et al. [C-002]; Rosiek et al. [C-005]) | ad hoc | p.6-8 |
| P-10 | Is a disorder test compared with a control of equal length, over several realizations and lengths? (Benchmark: Rosiek et al. [C-005]) | ad hoc | Fig. 5d-f |
| P-11 | Are spin or pseudospin labels on measured data obtained from a described phase-resolved two-layer measurement? (Benchmark: Deng et al. [C-001]) | ad hoc | Figs. 3, 4 |
| P-12 | Is the spin-Chern convention stated and consistent with the value quoted? (Benchmark: Prodan, PRB 80, 125327 (2009) [C-003]) | ad hoc | p.4-5 |

No core card was dropped. C-UNCERTAINTY applies to the frequencies and polarizations read from data.

## Part B: Reference triage

Record checks were made with `verify_citations.py` in this run. No retraction or correction notice was reported for any record it found.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [34] Deng 2020 | closest prior work: acoustic bilayer spin-Chern insulator; cited only in a group of examples | p.2, p.3 | matches | high |
| [57] Feng, type-II QSH | basis of the momentum-separation argument | p.2 | not checked against the journal (no DOI); preprint arXiv:2503.13397 opened | high |
| [74] Prodan 2009 | theoretical basis of the spin-Chern number | p.4 | matches | high |
| [66] Bermudez 2010 | background for SU(2) flux on honeycomb | p.3 | matches | medium |
| [75] Chen 2020 | method: tube bending sets coupling signs (abstract read) | p.5 | matches | medium |
| [45] Rosiek 2023 | listed as an example of failed robustness | p.2 | matches | medium |
| [68] Wang 2026 | acoustic SU(2) gauge fields; listed among examples of acoustic metamaterials | p.3 | lookup by the DOI tried (10.1103/PhysRevLett.136.256603) found nothing; the paper gives no DOI, so this is not a finding about the reference | medium |
| [72], [73] | spin-Chern background | p.4 | match | low |

Background, low priority (records checked where an identifier was available and matching: [7], [10], [11], [21], [25], [43], [59], [64], [65]; the rest not checked): [1]-[33] except those above, [35]-[44], [46]-[56], [58]-[65], [67], [69]-[71].

Incomplete or placeholder citations: none seen. Ref. [62] has no volume or page.

Relevant work not cited: Yang et al., PRL 107, 066602 (2011) [C-004], which reports a quantum spin Hall state with C± = ±1 and broken time reversal whose ribbon edge modes have a small gap. A reader would expect it because it bears directly on whether a nonzero spin-Chern number gives gapless edges.
