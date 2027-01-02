# Phase 1: Checklist and reference triage

## Part A: Checklist
Techniques: magnetometry, single-crystal neutron diffraction, DFT+U/Wannier, magnetotransport (MR, Hall), multi-carrier fitting, Hall decomposition (AHE/THE). Ad hoc items were written for neutron diffraction, MR, Hall fitting and Hall decomposition; none for magnetometry or DFT.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and analysis code available? | C-AVAILABILITY | p. 16 |
| P-2 | Do headline quantities carry uncertainties, propagated through model-dependent subtractions? | C-UNCERTAINTY | Figs. 4–6 |
| P-3 | Is there a control in which each claimed effect should be absent? | C-CONTROLS | §4, §6 |
| P-4 | Is each processing step (symmetrization, background, fit range, recalculation) described? | C-PROCESSING | §4–6, Fig. 4f |
| P-5 | Are ordinary alternatives excluded by measurement for the tier-3 claims? | C-EVIDENCE | §4–6 |
| P-6 | Can quoted derived numbers be reproduced from the paper's other numbers? | C-CONSISTENCY | Figs. 4–6 |
| P-7 | Do text, captions and figures agree? | C-CONSISTENCY | all |
| P-8 | Is the number of samples per result stated? | C-STATISTICS | §8 |
| P-9 | Does a multi-carrier fit reproduce ρxx(B) and ρxy(B) together? | ad hoc (unverified judgement: two-band Drude algebra) | §5 |
| P-10 | Is a topological Hall residual robust to demagnetization/sample mismatch and to a non-constant anomalous Hall coefficient? | ad hoc (C-002) | §6 |
| P-11 | Is negative longitudinal MR tested against current jetting and other origins (field dependence, spin scattering)? | ad hoc (C-003) | §4 |
| P-12 | Is AHE scaling obtained by varying scattering in a regime where σxx reflects the scattering time? | ad hoc (C-004) | §6 |
| P-13 | Are neutron intensities in a transition window distinguished from two-phase coexistence? | ad hoc (unverified judgement) | §2 |

Dropped: the core-card question on blinding/randomization (not applicable to this kind of measurement).

## Part B: Reference triage
Records were looked up with `verify_citations.py` or a Crossref bibliographic search. The paper's list gives no DOIs or arXiv ids, so identifiers were supplied by this review.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [76] Shon 2019 (GdB4) | comparison; multi-carrier model | §4, §5 | matches | none found | high |
| [62] Sim 2016 | structure, magnetic structure, DFT lattice | §2, §5, §6, §8 | matches | none found | high |
| [4] Nagaosa 2010 | AHE decomposition and regimes | §1, §6 | matches | none found | high |
| [9] Niu & Zhu 2022 | XMR criterion | §4 | matches | none found | medium |
| [49] Kimbell 2022 | fragility of THE textures | §1 | matches | none found | high (bears on THE extraction) |
| [73] Liang 2018 | current-jetting test | §4 | matches | none found | high |
| [55] Gu, Nan, Tan 2026 | "extended 4d orbitals" | §1 | matches (Crossref search: "Materials with 5d electrons for future technologies", 10.1038/s41563-026-02554-1) | none found | low |
| [79] Onoda 2006; [86] Miyasato 2007 | AHE scaling | §6 | matches | none found | medium |
| [61], [65]–[68] | prior DyB4 ordering | §2 | found by DOI or search | none found | low |

Background, low priority: all other references. [43], [71], [80], [81] and [36] matched by DOI; [10], [26], [63] found by Crossref search; the rest not checked (no identifier in the paper).

- **Placeholder citations:** none found.
- **Uncited work:** none named.
