# Checklist and reference triage

## Part A: Checklist

Techniques: inelastic neutron scattering (INS) on a single-crystal ferromagnet; linear spin-wave two-band analysis; numerical differentiation of maps. Ad hoc items were written for the first two.

| Id | Question | Source | Applies |
|---|---|---|---|
| P-1 | Are the data available, and where? | C-AVAILABILITY | p. 8 |
| P-2 | Is the analysis described enough to repeat? | C-AVAILABILITY, C-PROCESSING | Methods |
| P-3 | Do reported quantities carry uncertainties, propagated into g? | C-UNCERTAINTY | Figs. 2, 3 |
| P-4 | Are instrument calibration and resolution described or cited? | C-UNCERTAINTY | Methods |
| P-5 | Is there a control or null where the effect should be absent? | C-CONTROLS | Γ maps |
| P-6 | Are ordinary alternatives to the interpretation tested? | C-CONTROLS | Fig. 2 |
| P-7 | Is every processing step stated and robust? | C-PROCESSING | Methods; Fig. 3 |
| P-8 | Is the evidence proportional to the claim; do conclusions match results? | C-EVIDENCE | Abstract, Discussion |
| P-9 | Is each headline result supported by an independent line? | C-EVIDENCE | Fig. 3 |
| P-10 | Do text, captions, formulas and figures agree (signs, factors, labels)? | C-CONSISTENCY | throughout |
| P-11 | Can derived quantities be recomputed from the paper's inputs? | C-CONSISTENCY | Figs. 2, 3 |
| P-12 | Do panels presented as separate show independent data? | C-CONSISTENCY | Fig. 2 L=1/L=2 |
| P-13 | Is the scatter consistent with the noise of the measurement? | C-STATISTICS | Fig. 2d |
| P-14 | Are analysis choices (slices, windows, regions) disclosed? | C-STATISTICS | Methods |
| P-15 | Is background removed and resolution considered before forming intensity ratios? | ad hoc (INS); benchmark Scheie et al., Phys. Rev. B 105, 104402 | J(Q) |
| P-16 | Are intensities compared at different Q corrected for form factor and polarization factor? | ad hoc (INS); benchmark Shivam et al., arXiv:1712.08535 (cross-section form) | L=1/L=2 combination |
| P-17 | Are both branches resolved where intensities are assigned? | ad hoc (INS) | K point; unverified judgement |
| P-18 | Does the two-band reduction hold (no anisotropic exchange, equivalent sublattices)? | ad hoc (LSWT); benchmark Scheie et al., Phys. Rev. Lett. 128, 097201 | Eqs. 2, 5 |
| P-19 | Is |d̂| = 1 (or d̂z = 0) tested on the data? | ad hoc (two-band reconstruction); benchmark Wu et al., arXiv:2601.13963 (bound check) | Fig. 2 |

No core card was dropped. The sample-size items of C-STATISTICS do not apply in their biological sense (one crystal, one reanalysed dataset).

## Part B: Reference triage

Record checks were run with `verify_citations.py` on references with a DOI or arXiv identifier (identifiers supplied by the reviewer), plus Crossref look-ups.

### High priority

| Ref | Role | Where | Record | Notices |
|---|---|---|---|---|
| 32 Wu, Oka, Murakami, Zhang, arXiv:2601.13963 | cited for the generic magnon Hamiltonian; bears on novelty | p. 2 | matches | none found |
| 33 Scheie et al., PRL 128, 097201 (2022) | source of the data; J1-J2-J3 model | pp. 4, 5 | matches | none found |
| 34 Scheie et al., PRB 105, 104402 (2022) | source of the data; exchange model | p. 4 | matches | none found |

### Medium priority

| Ref | Role | Where | Record | Notices |
|---|---|---|---|---|
| 30 Kim et al., Science 388, 1050 (2025) | comparison: prior QGT in solids | p. 1 | matches | none found |
| 27, 28, 29 | prior "complete measurements" | p. 1 | 29 mismatch: pages are 381-385, paper prints 281 | none found |
| 35 Lindgård et al., PRL 35, 383 (1975) | one of two supports for the exchange range | p. 4 | matches | none found |
| 36-40 | materials named for generalisation | p. 6 | 36, 37 match; 38-40 not checked | none found |

### Background (low priority)

Refs 1-26, 31, 41 are background. Record problems: ref 31 volume printed as "11" (record: 111); ref 1 prints "King-Simth" (record: King-Smith); ref 28 prints "Yu. M" (record: Yu, M.); ref 11 "Pired", "Phs." are typographical. Refs 6, 7, 12, 16-26 were not checked.

### Missing or incomplete citations

- Kang et al., "Measurements of the quantum geometric tensor in solids", arXiv:2412.17809: ARPES QGT reconstruction in the kagome metal CoSn; relevant to the introduction's account of prior measurements.
- Shivam, Coldea, Moessner, McClarty, arXiv:1712.08535: two-band pseudospin form of the INS intensity near magnon band touchings; relevant to Eqs. 5-7.
- Elliot et al., arXiv:2007.04199: measured intensity winding around magnon nodal points in CoTiO3 and its link to the wavefunction.
