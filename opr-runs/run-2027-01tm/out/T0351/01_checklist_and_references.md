# Phase 1: Checklist and reference triage

## Part A: Checklist

All seven core cards apply; no card was dropped. Within C-CONTROLS, item 2 (blinding) was dropped as not applicable to this kind of measurement. Ad hoc items were written for XRD/strain analysis, STEM/EELS, DC and Hall transport, DFT (elasticity, surfaces, topology) and ellipsometry.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Data and code available? | C-AVAILABILITY | whole paper |
| P-2 | Uncertainties stated and carried through; calibration described? | C-UNCERTAINTY | Figs. 2–4 |
| P-3 | Controls, and ordinary alternatives tested by measurement? | C-CONTROLS | headline claims |
| P-4 | Processing steps described; results robust to them? | C-PROCESSING | Figs. 3, 4D, S7–S9 |
| P-5 | Evidence proportionate; conclusions matched to results? | C-EVIDENCE | abstract, conclusions |
| P-6 | Same samples and values everywhere; numbers recomputable; figures show what text says? | C-CONSISTENCY | whole paper |
| P-7 | Number of independent samples; all choices disclosed? | C-STATISTICS | all measurements |
| P-8 | Film lattice constants (in and out of plane) measured, e.g. by reciprocal-space maps, and used to define strain and relaxation? | ad hoc, unverified judgement | Figs. 2A, 3 |
| P-9 | Composition, including nitrogen, measured on the films? | ad hoc, benchmark C-006 (nitrogen stoichiometry changes transport in antiperovskite films) | synthesis |
| P-10 | Fermi-liquid claim: ρ against T² shown, with fit range, A per sample, and disorder corrections considered? | ad hoc, unverified judgement | Fig. 4C |
| P-11 | Hall densities and mobilities consistent with raw R_xy and film thickness? | ad hoc, unverified judgement | figs. S13, S14 |
| P-12 | Cubic elastic constants satisfy stability conditions; modulus definition given? | ad hoc, benchmark C-001 | Fig. 2G,H |
| P-13 | Topological claim: dimensionality appropriate, gap and invariant computed, experimental probe? | ad hoc, benchmark C-012 | Fig. 4A,B, S10 |

## Part B: Reference triage

Records were checked with `verify_citations.py` on DOIs located during this run (the paper gives no DOIs).

| Ref. | Role | Where | Record | Notices | Priority |
|---|---|---|---|---|---|
| [21] | sole support: Ni3ZnN superconductivity | p. 2 | matches | none | medium |
| [25] | comparison for ρ slope | p. 6 | matches | none | high |
| [33] | basis for mechanical-stability statement; Ni3InN elasticity | p. 2 | matches | none | high |
| [54] | comparison for ρ slope | p. 6 | matches (DOI 10.1016/S0038-1098(01)00395-7) | none found | medium |
| [55] | comparison for ρ slope | p. 6 | matches (DOI 10.1016/j.scriptamat.2012.04.008) | none found | medium |
| [56] | comparison for ρ slope | p. 6 | matches | none | high |
| [27] | cited for invariant resistivity context (Cu3NPdx) | p. 2 | matches (DOI 10.1063/1.2422882) | none found | medium |
| [41] | source of three moduli in Table 1 | p. 18 | matches (DOI 10.1039/D2CP05817K) | none found | medium |
| [52], [53] | theoretical basis for QSH-like phase | p. 6 | matches | none | medium |
| [50], [51] | strain persisting over hundreds of nm | p. 5 | matches | [51] has an erratum (doi:10.1038/nature03517), not opened | low |

Other references checked as background: [11], [15], [19], [20], [22], [29], [34], [35] match. The remaining references were not record-checked (no identifier in the paper); they are background or method citations.

- **Incomplete or placeholder citations:** none found. Comparison curves in Fig. 4C have no source.
- **Relevant work not cited:** Cao et al., J. Solid State Chem. 182, 3353 (2009), doi:10.1016/j.jssc.2009.10.002 (C-002): earlier bulk synthesis of Ni3InN with a = 3.8445 Å, T² resistivity below 70 K and spin-glass-like magnetism. A related preprint, arXiv:2504.13401 (C-003), reports Ni3InN films on LSAT with transport data.
