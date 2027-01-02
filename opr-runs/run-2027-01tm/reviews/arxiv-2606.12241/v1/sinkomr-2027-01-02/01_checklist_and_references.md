# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards: C-AVAILABILITY, C-UNCERTAINTY, C-CONTROLS, C-PROCESSING, C-EVIDENCE, C-CONSISTENCY, C-STATISTICS. None dropped whole; replication-count and significance-test items of C-STATISTICS do not apply (no sampled statistics). No user concerns.

Techniques: resistance under pressure (superconductivity), Hall effect, DAC powder XRD and equation of state, DFT band topology. Ad hoc items were written for all four.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | p. 15 |
| P-2 | Is the supplementary material the claims rest on available? | C-AVAILABILITY | ref. [42] |
| P-3 | Do pressures, Tc, R_H, Hc2 carry uncertainties? | C-UNCERTAINTY | Figs. 2, 3, 6 |
| P-4 | Are the calibrations and gauges stated? | C-UNCERTAINTY | p. 4-5 |
| P-5 | Are alternative explanations excluded by a control (second phase, decomposition, electrodes)? | C-CONTROLS | Figs. 2, 4 |
| P-6 | Are processing steps stated (antisymmetrization, fit windows, background)? | C-PROCESSING | Figs. 2f, 3c, 4 |
| P-7 | Is the evidence in proportion to each claim (mechanism, priority, topology)? | C-EVIDENCE | p. 11-14 |
| P-8 | Do text, figures and tables agree, and runs with each other? | C-CONSISTENCY | Figs. 1-4, 6 |
| P-9 | Are fit parameters reported with uncertainties and enough points? | C-STATISTICS | Figs. 1d, 2f, 4d |
| P-10 | Superconductivity: zero resistance, suppression by field; magnetic (Meissner) evidence as a further test? [C-010] | ad hoc (transport under pressure) | Fig. 2 |
| P-11 | Hall: is R_H interpreted with regard to more than one carrier type? (unverified judgement) | ad hoc (Hall) | Fig. 3 |
| P-12 | EoS: is the fitted V0 consistent with the measured ambient volume? (unverified judgement; arithmetic check) | ad hoc (XRD/EoS) | Fig. 4d |
| P-13 | Is the pressure-transmitting medium stated, and are transport and XRD conditions comparable? (unverified judgement) | ad hoc (XRD) | p. 4-5 |
| P-14 | Topology: with inversion symmetry, are parity eigenvalues or a continuous direct gap shown? [C-011] | ad hoc (DFT topology) | p. 11 |

## Part B: Reference triage

Records checked by DOI lookup (Crossref, via `verify_citations.py`) for the references below that were assigned a DOI; none carried a notice.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [40] Zhang et al., Catalogue | theoretical basis for "topological insulator" | p. 4, 11 | matches; no notice | high |
| [7] Wu et al., CrAs | sole support for "first Cr-based superconductor 2014" | p. 3 | matches; no notice | high |
| [60] Li et al., CrP4 under pressure | peak splitting, anisotropy | p. 9 | matches; no notice | high |
| [54] Wu et al., CrP4 | ambient metallicity, Hall sign | p. 7, 9 | matches; no notice | medium |
| [37] MoP4, [38] VP4 | structural homologues, upturn | p. 4, 8 | matches (title not in the comparison string); no notice | medium |
| [39] Xiang et al., MnB4 | basis of MHFV mechanism | p. 4, 13 | matches; no notice | medium |
| [64] In2Te5 | multifractal mechanism | p. 13 | matches; no notice | medium |
| [62] Zhang et al., Bi2Se3 | analogy for topology change | p. 12 | matches; no notice | medium |
| [28] Jeitschko and Donohue | structure | p. 3, 6 | not checked | medium |

All other references ([1]-[6], [8]-[27], [29]-[36], [41]-[53], [55]-[59], [61], [63], [65]-[75]): background or method citations, low priority, not checked (no DOI or arXiv identifier printed).

**Incomplete citations:** [42] supplemental link "xxxxxx"; [63] "DOI, arXiv:2109.15213".

**Relevant work not cited:** Matthias et al., Phys. Rev. 128, 588 (1962), superconducting Cr alloys including Cr3Ru [C-002]; Aoki et al., Solid State Commun. 60, 735 (1986), superconducting amorphous Cr films [C-001]. Both bear directly on priority statements.
