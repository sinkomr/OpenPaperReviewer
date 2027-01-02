# Checklist and reference triage

## Part A: Checklist

Techniques: micro-ARPES on a gated 2D heterostructure; in situ alkali dosing; hybrid-functional DFT including charged slabs; optical/AFM layer identification. Ad hoc items were written for the first three.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and analysis available? | C-AVAILABILITY | p. 21 |
| P-2 | Same samples and values everywhere? | C-CONSISTENCY | whole paper |
| P-3 | Can quoted numbers be recomputed? | C-CONSISTENCY | pp. 6-16 |
| P-4 | Do figures show what the text says? | C-CONSISTENCY | Figs. 2-4, S7 |
| P-5 | Is there a control where the effect should be absent? | C-CONTROLS | Figs. 2, 3 |
| P-6 | Are ordinary alternatives tested by measurement? | C-CONTROLS | pp. 7-14 |
| P-7 | Is evidence in proportion to tier-3 claims, with more than one line? | C-EVIDENCE | abstract, conclusions |
| P-8 | Are conclusions stated no more strongly than results? | C-EVIDENCE | abstract, conclusions |
| P-9 | Are processing steps and robustness shown? | C-PROCESSING | Fig. 2 EDCs |
| P-10 | Number of devices and repeats stated? | C-STATISTICS | methods |
| P-11 | Uncertainties stated and carried into derived densities? | C-UNCERTAINTY | pp. 7, 10 |
| P-12 | Calibration of E_F, momentum and gate described? | C-UNCERTAINTY | methods |
| P-13 | Are band shifts under gating extracted from EDC/MDC fits with uncertainties? (benchmark: MDC fits in Muzzio et al., C-004) | ad hoc, ARPES gating | Fig. 2 |
| P-14 | Is a gap or its size established by a probe that sees unoccupied states or by transport? (benchmark: activation gap in Tang et al., C-001) | ad hoc, ARPES | abstract, p. 6 |
| P-15 | Is a charged periodic slab tested against vacuum size, background and gate geometry? (benchmark: Brumme et al., C-009) | ad hoc, charged DFT | Figs. 4c, S7 |
| P-16 | Is the Cs coverage or total transferred charge measured and balanced? (unverified judgement) | ad hoc, alkali dosing | Fig. 3 |

No core card was dropped; no user concerns (standard review).

## Part B: Reference triage

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [31] Tang et al., Nature 2024 | correlated phase, dual QSHI, motivation, crystal growth | pp. 3, 16, 18, 27 | matches | none found | high |
| [36] Guo et al., PRB 2020 | SOC drives QSHI | p. 6 | matches | none found | high |
| [37] Zhao et al., JPCC 2022 | earlier HSE DOS; SOC omission | p. 6 | matches | none found | medium |
| [40] Muzzio et al., PRB 2020 | gating benchmark (4e12 /cm2) | p. 7 | matches | none found | high |
| [42] Watcharinyanon et al., 2011 | Cs does not intercalate | p. 12 | matches | none found | high |
| [32] Li et al., arXiv 2025 | earlier PBE/LDA studies, phase diagram | pp. 3, 6 | matches | none found | medium |
| [44] Shin et al. 2020; [45] Kaasbjerg, Jauho 2019 | alkali pockets on graphene | p. 12 | records found in Phase 7 (C-010, C-011) | not checked | medium |
| [62] Zenodo data set | data availability | p. 21 | registry lookup found no record; the Zenodo API record exists | none | medium |

Other references ([1]-[30] except those above, [33]-[35], [38], [39], [41], [43], [46]-[61]) are background or method references, low priority. Those with a DOI looked up by verify_citations.py ([8], [10], [12], [18], [22], [25], [28], [30], [35], [39], [47]) match their records; the others carry no identifier in the list and were not checked.

Incomplete citations: none noticed. Reference [45] is a theoretical study of Li-doped graphene cited as a report of Cs- or Rb-induced pockets (abstract read in Phase 7: a calculation for Li adatoms, C-010).

Relevant work not cited: none required; the independent laser micro-ARPES study of Boban et al. (arXiv:2608.20978, C-002) addresses the same monolayer and cites this paper; it is used here as an outside benchmark.
