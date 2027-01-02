# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards (all seven apply). No user concerns. Ad hoc items were written for magnetotransport analysis (tensor inversion, quantum-interference fits, two-carrier fits), local-moment/Kondo analysis, and DFT + Boltzmann transport simulation.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code for the main results available? | C-AVAILABILITY | whole paper |
| P-2 | Do quantities carry uncertainties, propagated into derived values, with calibration described? | C-UNCERTAINTY | Table I, p. 3, p. 5-6 |
| P-3 | Is there a comparison where the claimed effect (WAL, Kondo) should be absent, and are alternatives tested by measurement? | C-CONTROLS | Figs. 2-3 |
| P-4 | Are processing steps (symmetrization, inversion, fitting ranges) described and is raw data shown? | C-PROCESSING | Fig. 3 |
| P-5 | Does evidence match the size of each claim, with independent lines of support and conclusions no stronger than results? | C-EVIDENCE | abstract, conclusion |
| P-6 | Do values, temperatures, units and samples agree across text, captions and figures; can derived numbers be recomputed; do legends and axes match? | C-CONSISTENCY | whole paper |
| P-7 | How many crystals were measured, and how were fitting ranges chosen? | C-STATISTICS | p. 2, Fig. 3 |
| P-8 | Does the conductivity tensor used in fits follow from the plotted ρxx and ρyx? Benchmark: matrix inversion (logic). | ad hoc | Fig. 3(e)-(h) |
| P-9 | Is the low-field magnetoconductivity compatible in size and temperature dependence with quantum interference in a 3D conductor? Benchmark: Lu and Shen 2015 (C-010); Salawu et al. 2022 (C-007). | ad hoc | Fig. 3(f),(g) |
| P-10 | Do the two-carrier parameters reproduce σxx(0) and the data in the stated units? Benchmark: σ = Σ n e µ (paper's Eq. 5). | ad hoc | p. 6 |
| P-11 | Does the Curie constant give the quoted moment concentration, and is the moment species identified independently? Benchmark: Curie law; Chen et al. VAs2 (C-003). | ad hoc | Fig. 2(b) |
| P-12 | Does the simulation reproduce the measured anisotropy and field dependence quantitatively, with τ and units stated? Benchmark: the paper's own Fig. 4. | ad hoc | Fig. 4 |

## Part B: Reference triage

Records were checked by DOI (DOIs found by the reviewer except for [28], which the paper prints). Sources without a DOI lookup are "not checked".

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [11] | theoretical basis for fit form | p. 5 | matches | none found | high |
| [13] | basis for TCI statement | p. 2 | matches | none found | high |
| [20] | model used; RRR comparison; method precedent | pp. 1-4 | matches | none found | high |
| [27] | prior prediction | p. 2 | matches | none found | medium |
| [28] | source of TaAs2 RRR | p. 2 | mismatch: the printed DOI is a tendinopathy review; authors printed as "C. D, B. M, M. NL" (record: Challoumas et al.) | none found | high |
| [32], [33] | Kondo exponent s | p. 2 | matches | none found | medium |
| [38] | extended Kohler rule | p. 4 | matches | none found | low |
| [42] | HLN equation | p. 4 | matches | none found | high |
| [44] | two-carrier + WAL model | p. 5-6 | matches | none found | high |
| [45] | ΔD approximation | p. 6 | matches (DOI 10.1038/s41598-022-06776-6) | none found | high |
| [46] | coexistence of magnetism and WAL | p. 6 | matches | none found | medium |

Background, low priority: [1]-[10], [12], [14]-[19], [21]-[26], [29]-[31], [34]-[37], [39]-[41], [43]. Records of [1]-[3], [19], [21], [31], [34], [37] match; the others were not checked (no lookup run).

No placeholder citations. Relevant work not cited: H.-Z. Lu and S.-Q. Shen, Phys. Rev. B 92, 035203 (2015), on the form and size of 3D weak antilocalization, which a reader would expect beside a 2D HLN fit to bulk crystals (C-010).
