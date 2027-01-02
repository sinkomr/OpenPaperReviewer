# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards (all seven apply): availability, consistency, controls, evidence, processing, statistics, uncertainty. Protection against expectation (C-CONTROLS 2) is dropped as not applicable to these swept measurements.

Techniques with ad hoc items: cavity-magnon coupling analysis; VNA FMR with field-derivative processing; electric-field tuning of an SrTiO3 cavity. No user concerns.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are the data behind the results available, and is the analysis described well enough to repeat? | C-AVAILABILITY | whole paper |
| P-2 | Are samples, values and units the same everywhere? | C-CONSISTENCY 1-2 | pp. 3-16 |
| P-3 | Do figures show what the text says, and do separately labelled traces differ? | C-CONSISTENCY 3-4 | figures |
| P-4 | Is there a control where the effect should be absent? | C-CONTROLS 1 | Fig. 2e,f; Fig. 6e |
| P-5 | Are ordinary alternatives tested for each interpretation? | C-CONTROLS 3 | secs. 4-5 |
| P-6 | Are conclusions no stronger than the results, with independent support? | C-EVIDENCE 2-3 | abstract, sec. 6 |
| P-7 | Is every processing step stated and are the features robust to it? | C-PROCESSING 1-3 | Figs. 3d-f, 6 |
| P-8 | How many samples, cooldowns and gate sweeps stand behind each result? | C-STATISTICS 1, 3, 4 | secs. 4-5 |
| P-9 | Do headline numbers carry propagated uncertainties? | C-UNCERTAINTY 1-2 | pp. 3, 9, 12 |
| P-10 | Does the coupled-mode matrix give the stated eigenvalues and the observed level behaviour (dissipative coupling: identical imaginary off-diagonal terms) [C-002]? | ad hoc | Eqs. 3-4 |
| P-11 | Are coupling and damping rates obtained from fits to the spectra, with the model reproducing the measured mode positions [C-002]? | ad hoc | sec. 4.3 |
| P-12 | Is a linewidth excess assigned to cavity radiative damping separated from inhomogeneous broadening and shown to follow the photon density of states [C-001]? | ad hoc | sec. 4.1 |
| P-13 | Is a FMR reference sample matched in anisotropy and compared at the same temperature? | ad hoc; benchmark: none needed (logic) | sec. 3.2 |
| P-14 | Are voltage steps small enough to follow one mode (shift per step well below half the mode spacing), with sweep order and return checked? | ad hoc; benchmark: none needed (sampling logic) | Fig. 6 |

## Part B: Reference triage

Record checks were made where an identifier could be found (verify_citations.py, Crossref search).

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [22] Wang & Hu 2020 | theoretical basis of Eq. 3 | p. 9 | matches (10.1063/1.5144202) | none | high |
| [68] Yao et al. 2019 | sole support for radiative-damping attribution | p. 6 | matches (10.1038/s42005-019-0264-z) | none | high |
| [62] Vendik & Zubko 1997 | basis of permittivity model (Eqs. 6-9) | pp. 4, 11, 18 | not checked: no identifier found | not checked | high; no open copy found |
| [70] Novotny 2010 | source of Eq. 4 | p. 9 | matches (10.1119/1.3471177) | none | medium (Eq. 4 is checked by algebra) |
| [25] Yang et al. 2024 | cooperative damping in Eq. 3 | p. 9 | matches | none | medium |
| [67] Kuanr et al. 2009 | comparison for FMR temperature dependence | p. 6 | not found by bibliographic search; not checked | not checked | medium |
| [56] Yoshimoto et al. 2018 | comparison for YIG anisotropy | p. 2 | matches (10.1002/aelm.201800106) | correction (10.1002/aelm.201900380), not opened | low |
| [61] Cullity & Graham 2008 | bulk Fe values, area method | pp. 3, 17 | not checked (book) | not checked | medium |
| [72] DeVisscher et al. 2025 | line shape with multiple reflections | p. 11 | matches | none | medium |
| [6], [7], [69] | extra magnon branches | p. 9 | [6], [69] found by search | none seen | low |

Background, low priority, not checked individually: [1]-[5], [8]-[21], [23], [24] (checked: matches), [26]-[55], [57]-[60], [63]-[66], [71], [73]-[75].

- [63] and [75] are the same article listed twice.
- Placeholder citations in the text: none. The text's "Supplementary Figure S1-S15" labels do not match the supplement's S7-S21.
- Relevant uncited work: none named.
