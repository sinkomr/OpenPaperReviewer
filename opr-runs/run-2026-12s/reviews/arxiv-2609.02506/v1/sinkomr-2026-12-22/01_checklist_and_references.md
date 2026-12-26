# Checklist and reference triage

## Part A: Checklist
Techniques: powder XRD with Rietveld, EDX, dc magnetometry, ac susceptibility, magnetic relaxation, heat capacity, DFT with exchange mapping. Ad hoc items are written for XRD, ac dynamics, heat capacity and DFT.

| Item | Question | Source | Applies at |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | whole paper |
| P-2 | Do headline quantities carry uncertainties and calibration? | C-UNCERTAINTY | III |
| P-3 | Are ordinary alternatives (domain effects, anisotropy, off-stoichiometry) tested? | C-CONTROLS | III.C-F |
| P-4 | Are processing steps (fit windows, offsets, T_f and T_g extraction) stated and robust? | C-PROCESSING | III.C-E |
| P-5 | Is evidence in proportion to each claim and are values within established limits? | C-EVIDENCE | abstract, IV |
| P-6 | Do text, figures, tables and SI agree, with correct units? | C-CONSISTENCY | whole paper |
| P-7 | Are independent sample numbers and fit degrees of freedom stated and adequate? | C-STATISTICS | III.D |
| P-8 | Do (111)/(200) intensities and a refinement with occupancies support the disorder type? | ad hoc; C-001 | III.A |
| P-9 | Are Mydosh, power-law and Vogel-Fulcher analyses applied with the stated functional forms and compared with published ranges? | ad hoc; C-002, C-003 | III.D |
| P-10 | Is the heat-capacity lattice model consistent with 3nR and is a magnetic part separated? | ad hoc; C-001 | III.C, SI |
| P-11 | Is the DFT disorder model the experimental one, with more than one configuration? | ad hoc, unverified judgement | III.B |

The statistical-threshold part of C-STATISTICS does not apply (no hypothesis tests); blinding in C-CONTROLS does not apply.

## Part B: Reference triage

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 12 | Ga values in Table I; basis of disorder comparison | III.A, III.E, III.G | matches (doi:10.1103/PhysRevB.107.184408) | none returned | high (C-001) |
| 34 | Benchmark for Tholence and beta | III.D, III.E | matches (doi:10.1103/PhysRevB.98.144436) | none returned | high (C-002) |
| 9 | Si values, AFM ground state in Table I | III.G | matches (doi:10.1016/j.jallcom.2026.187369) | none returned | high (C-005) |
| 20 | Ordering tendency on Ga for Ge | III.G | matches (doi:10.1143/APEX.3.023002) | none returned | medium (C-004) |
| 55 | T0 versus Ea regime | III.D | matches (doi:10.1016/0375-9601(81)90441-2) | none returned | medium, not opened |
| 56 | Tholence criterion | III.D | not checked (no identifier in the paper) | - | medium, not opened |

Background, low priority: [1]-[8], [10], [11], [13]-[19], [21]-[33], [35]-[54], [57]. Of those looked up (1, 5, 17, 25, 33, 48, 51, 53, 57) all match; [23] lookup failed (rate limit); the rest not checked (no identifier given).

Incomplete citations: none as placeholders. Ref. [40] is given as "T. Moriya et al." with a book title. Uncited relevant work: none named.

## Citation ids used in this review
C-001 ref [12] (https://arxiv.org/pdf/2305.03093, doi:10.1103/PhysRevB.107.184408); C-002 ref [34] (https://arxiv.org/pdf/1810.03890, doi:10.1103/PhysRevB.98.144436); C-003 E. Vincent and V. Dupuis, Spin glasses: experimental signatures and salient outcomes (https://arxiv.org/pdf/1709.10293), opened for the Vogel-Fulcher form: "can be well fitted to the Vogel-Fulcher law ... where T0 is an adjustable parameter"; C-004 ref [20] (doi:10.1143/APEX.3.023002, abstract); C-005 ref [9] (doi:10.1016/j.jallcom.2026.187369, record only).
