# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: MBE growth, synchrotron-type XRD, resistivity vs temperature, DFT structural relaxation, DFPT phonons and electron-phonon coupling, McMillan-Allen-Dynes Tc. Ad hoc items are written for resistive superconductivity, XRD strain analysis, and DFPT/Tc calculations. Their benchmark is Ruf et al. (Nat. Commun. 12, 59, 2021; arXiv:2005.06543) or Wadehra et al. (Commun. Mater. 6, 135, 2025), both read in full in this run.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and, where relevant, structures and inputs available? | C-AVAILABILITY | whole paper |
| P-2 | Do measured and derived quantities carry uncertainties? | C-UNCERTAINTY | Table I, Tc, Table V |
| P-3 | Is there a comparison sample in which the effect should be absent? | C-CONTROLS | Fig. 1(b) |
| P-4 | Are processing steps described (normalization, lattice-constant fitting)? | C-PROCESSING | Fig. 1 |
| P-5 | Is the evidence in proportion to each claim? | C-EVIDENCE | headline claims |
| P-6 | Do values agree between abstract, text, tables, figures and captions? | C-CONSISTENCY | Tables II, III, V; Fig. 8 |
| P-7 | Can derived numbers be recomputed from the paper's inputs? | C-CONSISTENCY | Eq. (3), strains |
| P-8 | Is the number of films per thickness stated? | C-STATISTICS | Fig. 1(b) |
| P-9 | Is the transition shown with zero resistance, a stated criterion, and field or current dependence? | ad hoc (Ruf; Wadehra) | Sec. II |
| P-10 | Are lattice constants along all three directions measured, with the wavelength and method stated? | ad hoc (Ruf; Wadehra) | Table I |
| P-11 | Are phonons and EPC converged in k mesh, q mesh and smearing? | ad hoc (Ruf; Wadehra) | Sec. IV |
| P-12 | Are imaginary modes shown or excluded across the whole zone? | ad hoc (Ruf; Wadehra) | Figs. 4, 5, S3 |
| P-13 | Is the choice of µ* independent of the data it is compared with? | ad hoc (Ruf) | Sec. VI.A |
| P-14 | Are spin-orbit coupling, U and magnetic order considered or their neglect justified? | ad hoc (Ruf; Wadehra) | Sec. IV |

Dropped: no core card was dropped; blinding and randomization within C-CONTROLS do not apply to this study.

## Part B: Reference triage

Record checks used `verify_citations.py` with identifiers supplied by the review (the paper gives none).

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [7] Lin 2004 | bulk non-superconducting; fixes µ* | Sec. I, V, VI.A | matches | none found | high |
| [18] Ruf 2021 | prior discovery; imaginary modes; coherence length | Sec. I, IV, V, VI | matches | none found | high |
| [19] Uchida 2020 | prior discovery; imaginary modes | Sec. I, IV, V, VI | matches | none found | high |
| [23] Wadehra 2025 | source of all (100) experimental data; imaginary modes; disorder argument | Sec. I, V, VI, Fig. 8(b) | matches | none found | high |
| [41] Chen 2007 | source of measured Raman frequencies | Table IV | matches | none found | medium |
| [42] Bohnen 2007 | neutron PhDOS benchmark | Fig. 4(b) | matches | none found | medium |
| [21] Nunn 2021 | other substrates non-superconducting | Sec. I | matches | none found | medium |
| [20] Fatima 2021 | other substrates non-superconducting | Sec. I | not checked (identifier found by title search: 10.1021/acs.cgd.1c00377) | none seen | medium |
| [22] Occhialini 2022 | symmetry-breaking origin | Sec. I | matches | none found | medium |

Background, low priority: [1]-[6], [8]-[17], [24]-[40]. [2]-[4], [6], [24], [25], [33] match; [1], [5], [8]-[17], [26]-[32], [34]-[40] not checked (no identifier in the paper, or the identifier tried by the review did not resolve to the work). [39] is the supplemental material and contains a placeholder URL ("https://link.aps.org/supplemental/" with no suffix).

Incomplete or placeholder citations: [39] as above. The text cites "inset of Fig. 2 (b)" where Fig. 1(b) is meant.

Uncited relevant work: none named that a claim depends on.
