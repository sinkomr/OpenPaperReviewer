# Checklist and reference triage

## Part A: Checklist
Techniques: MBE growth/structural characterization; Hall transport; planar Josephson junction transport (R(T), I-V); Josephson interferometry; coherence-length estimates. Ad hoc items were written for junction transport, interferometry, coherence-length estimates and Hall symmetry. No core card was dropped.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and analysis available? | C-AVAILABILITY | whole paper |
| P-2 | Are the same samples, values and states used consistently (R(T), I-V, dV/dI map)? | C-CONSISTENCY | Figs. 3, 4 |
| P-3 | Do derived numbers (lengths, periods, lattice constants) follow from the stated inputs? | C-CONSISTENCY | pp. 2-5 |
| P-4 | Is there a control in which the effect is absent, and are alternatives (short, shunt, Sb or Nb channel) tested? | C-CONTROLS | Fig. 3b |
| P-5 | Is the evidence proportionate to a tier-3 claim (triplet, long range)? | C-EVIDENCE | abstract, conclusion |
| P-6 | Is processing of Hall data and of the dV/dI map described? | C-PROCESSING | Figs. 2d, 4 |
| P-7 | How many devices and films? | C-STATISTICS | whole paper |
| P-8 | Are uncertainties stated and calibrations described? | C-UNCERTAINTY | all numbers |
| P-9 | Are junction length dependence, normal resistance, I_cR_N, excitation amplitude and sweep direction reported? | ad hoc; benchmark: Jeon et al. 2021, length series d_s = 28-119 nm and V_c = I_c R_n fit (C-004) | Fig. 3 |
| P-10 | Does I_c(B) follow the expected interference form, with period compared to geometry including flux focusing and penetration depth? | ad hoc; benchmark: Dynes and Fulton 1971 (C-009) | Fig. 4 |
| P-11 | Is the pair-breaking scale and diffusion coefficient appropriate and sourced for this material? | ad hoc; benchmarks: C-004, C-006 | Eq. 1 |
| P-12 | Does the film orientation and strain allow the anomalous Hall effect claimed? | ad hoc; benchmark: Zhou et al. (C-003, C-012) | Fig. 2 |

## Part B: Reference triage
Record check: `verify_citations.py` on the references with a DOI or arXiv id (identifiers found by the reviewer). Refs. 23, 26, 29 were confirmed through Crossref bibliographic search; refs. 28 and 37 returned HTTP 429 and are not checked; ref. 31 was matched in Crossref (JETP Letters 123, 556) and read as arXiv:2602.08766.

| Ref | Role | Where | Record | Notices | Priority |
|---|---|---|---|---|---|
| 36 | source of D, a key number | p. 3 | matches | none found | high |
| 21 | TN; strain and AHE symmetry | pp. 2-3 | matches | none found | high |
| 31 | prior supercurrent in CrSb | pp. 1, 5 | matches | none found | high |
| 10 | Eq. (1) | p. 3 | matches | none found | high |
| 13 | Eq. (1), triplet mechanism | pp. 2-3, 5 | matches | none found | high |
| 24 | FFLO feasibility | p. 5 | matches | none found | medium |
| 38 | interference fingerprint, Eq. (2) | p. 4 | matches | none found | medium |
| 39 | Eq. (2), edge current | p. 4 | matches | none found | medium |

Background, low priority: refs. 1-9, 11, 12, 14-20, 22, 23, 25-30, 32-35, 37, 40-42. Records match where checked. Ref. 42 carries an erratum (doi:10.1038/nmat3541), background only. Refs. 28 and 37 not checked.

Incomplete or placeholder citations: none found.

Relevant work not cited:
- F. S. Bergeret and I. V. Tokatly, arXiv:1211.3084: spin-orbit coupling as a source of long-range triplets, the mechanism invoked on p. 5 (C-010).
- R. de las Heras et al., arXiv:2512.04819: proximity decay length in diffusive altermagnets (C-006).
