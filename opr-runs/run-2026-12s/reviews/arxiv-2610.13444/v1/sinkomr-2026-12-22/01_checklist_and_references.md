# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: unpolarized single-crystal neutron diffraction with domain-population refinement (ad hoc items written); temperature-dependent diffraction and d-spacing (ad hoc items written); magnetometry and powder XRD (core cards only).

| Item | Question | Source | Applies |
|---|---|---|---|
| P-1 | Are data and analysis available? | C-AVAILABILITY | whole paper |
| P-2 | Are uncertainties stated and carried through (populations, moment, angle, β, Δd)? | C-UNCERTAINTY | Table II, Figs. 5, 6 |
| P-3 | Is there a control in which each effect is absent? | C-CONTROLS | Figs. 3, 5, 6 |
| P-4 | Are ordinary alternatives tested by measurement? | C-CONTROLS | Sec. IV C |
| P-5 | Are processing steps (integration, corrections) described and raw data shown? | C-PROCESSING | Figs. 3–6 |
| P-6 | Is evidence in proportion to each claim, with independent lines? | C-EVIDENCE | abstract |
| P-7 | Are values the same everywhere and recomputable? | C-CONSISTENCY | whole paper |
| P-8 | Do figures show what the text says? | C-CONSISTENCY | Figs. 2, 3, 5 |
| P-9 | Is the number of independent samples, cycles or reflections stated? | C-STATISTICS | Sec. II |
| P-10 | Are extinction and absorption treated for a large crystal? | ad hoc, neutron (unverified judgement) | Table II |
| P-11 | Is the moment direction fitted or only chosen between two trial axes, given domain degeneracy? | ad hoc, neutron, benchmark [C-001, C-002] | Sec. IV B |
| P-12 | Do predicted field-induced intensity changes from the refined model reproduce the measured ones? | ad hoc, neutron, scattering lengths from [C-016] | Fig. 3 |
| P-13 | Is a lattice-parameter step confirmed on more than one reflection, with a reference peak against sample movement? | ad hoc, diffraction (unverified judgement) | Fig. 6 |
| P-14 | Is a proposed strain mechanism of the right symmetry and size? | ad hoc, magnetoelasticity, benchmark [C-004, C-005] | Sec. IV C |
| P-15 | Are critical-exponent fits tested against fit window and extinction? | ad hoc (unverified judgement) | Fig. 5a |

No core card was dropped; C-STATISTICS applies only as P-9.

## Part B: Reference triage

Record checks by `verify_citations.py` (DOIs built from the printed journal references) or by opening the arXiv copy. Full text means the arXiv copy.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [1] Kriegner 2017 | easy axis, moment range, in-plane field precedent | Secs. I, IV B, V | matches | none found | high |
| [2] Liu 2026 strain | NNN easy axis, comparison | Secs. I, IV B | arXiv copy found (2509.19582); printed journal DOI as constructed not found | none found | high |
| [4] Liu 2026 PND | 12 % imbalance | Secs. I, IV B | arXiv copy found (2605.21616) | none found | medium |
| [6] Yumnam 2024 | β = 0.317(20) | Sec. IV C | matches | none found | medium |
| [8] Duan 2026 | in-plane field depopulates and rotates | Secs. I, V | arXiv copy found (2605.30773) | none found | medium |
| [9] Weber 2026 | continuous reorientation | Sec. V | matches | none found | medium |
| [10] Huynh 2026 | depopulation and rotation | Sec. V | matches | none found | medium |
| [26] D'Sa 2005 | 83 K anomaly, c/a, magnetoelasticity | Secs. III, IV C | matches | none found | high |
| [30] Mazin 2023 | K estimate, sin 3α | Secs. III, V | matches | none found | medium |
| [34] Aoyama 2024 | basis of piezomagnetic explanation | Sec. IV C | matches | none found | high |
| [45] Orlova 2025 | 90° easy-axis change below 81 K | Secs. III, V | arXiv copy found (2502.11876) | none found | medium |
| [49] Burlet 1997 | MnTe2 magnetism, TN | Sec. IV C | matches | none found | medium |
| [50] Hicken 2025 | µSR easy axis | Sec. V | matches | none found | high |
| [51] Povarov 2026 | nearly isotropic plane | Sec. V | arXiv copy found (2510.24376); printed journal DOI as constructed not found | none found | low |

Background, low priority: [3, 5, 7, 11–25, 27–29, 31–33, 35–44, 46–48, 52]; of those looked up ([3, 7, 13, 20, 21, 22, 28, 35, 38, 41, 46]) none showed a mismatch; [3] not found under the constructed DOI, [35] lookup failed; the rest not checked.

Incomplete citations: none seen.

Relevant work not cited: R. Baral et al., "Giant Spontaneous Magnetostriction in MnTe Driven by a Novel Magnetostructural Coupling Mechanism" (arXiv:2305.17549) [C-008], which reports large spontaneous lattice changes in MnTe and bears directly on the d(T) discussion.
