# Checklist and reference triage

## Part A: Checklist
Techniques: STM Josephson spectroscopy (ad hoc items), MAR channel analysis (ad hoc items), quantum phase-diffusion modelling (ad hoc items). Core card items dropped: protection against expectation (no allocation or subjective scoring); separate-measurement duplication is kept inside P-7.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are the data and code behind the results available? | C-AVAILABILITY | p. 5 |
| P-2 | Do reported quantities carry uncertainties, propagated into derived ones? | C-UNCERTAINTY | Figs. 2-4 |
| P-3 | Are calibrations (R_L, C_J, broadening, G_N) described? | C-UNCERTAINTY | SM I-II, VI |
| P-4 | Is there a comparison in which the claimed effect should be absent? | C-CONTROLS | all |
| P-5 | Are ordinary alternatives to each headline interpretation tested? | C-CONTROLS | pp. 2-5 |
| P-6 | Is every processing step described and robust to choices? | C-PROCESSING | SM II, IV |
| P-7 | Do values and statements agree between sections and figures? | C-CONSISTENCY | all |
| P-8 | Do derived numbers recompute from the given inputs? | C-CONSISTENCY | SM |
| P-9 | Are conclusions matched to specific results? | C-EVIDENCE | abstract, conclusion |
| P-10 | Is there more than one independent line of evidence per headline claim? | C-EVIDENCE | all |
| P-11 | Are any values beyond established limits? | C-EVIDENCE | Figs. 2-4 |
| P-12 | Is the number of junctions and spectra stated? | C-STATISTICS | SM |
| P-13 | Is the voltage broadening determined independently, and is its effect on I_S, G_ZB and crossover position shown? | ad hoc: Zeng et al. [C-003]; Jack et al. 2016 [C-006] | Fig. 2, Fig. 4 |
| P-14 | Is the theory applied inside the validity conditions of its derivation? | ad hoc: Grabert et al. 1998 [C-001]; Ankerhold 2004 [C-002] | SM VI |
| P-15 | Is the number of fitted channels within what the MAR method has been shown to resolve? | ad hoc: Scheer et al. 1997 [C-013] | Fig. 3 |
| P-16 | Is the claimed quantum behaviour distinguished from classical phase diffusion? | ad hoc: Jack et al. 2017 [C-007] | Figs. 2, 4 |

## Part B: Reference triage
Record checks were run with verify_citations.py.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [18] Grabert, Ingold, Paul 1998 | theoretical basis (qIZ) | p. 3, SM VI | matches | none | high |
| [27] Zeng et al. 2026 | source of model parameters, resolution | pp. 2-4, SM | matches | none | high |
| [43] Ankerhold 2004 | basis of overdamped treatment | p. 4, SM | matches | none | high |
| [21] Jack et al. 2016 | one of several STM refs (earlier G_N sweep) | p. 1 | matches | none | high |
| [28] Steinbach et al. 2001 | definition of I_S | p. 2 | matches | none | medium |
| [30] Senkpiel et al. 2020 | Fano suppression of DCB | p. 3 | matches | none | medium |
| [31] Joyez 2013 | alternative mechanism | pp. 3-4 | matches | none | medium |
| [35] Della Rocca et al. 2007 | near-unity transmission value | p. 3 | matches | none | medium |
| [36] Senkpiel et al. 2020 | non-sinusoidal relation | p. 3 | matches | none | medium |
| [33] Scheer et al. 1997 | basis of channel fit | p. 3, SM | matches | none | medium |
| [14] Willsch et al. 2024 | harmonics in planar junctions | p. 3 | matches | publisher correction (doi:10.1038/s41567-024-02491-3) | low |
| [12] Koch et al. 2007 | E_J/E_C fixed by design | p. 1 | matches | none | medium |

Background, low priority: [1]-[8], [10], [11], [13], [15]-[17], [19], [20], [22]-[26], [29], [32], [34], [38], [39], [42] and SM [5], [7], [9], [17]: records match. [9], [37], [41] and SM [10], [14]: not checked. [40] (EPFL thesis): DOI not in Crossref, not otherwise checked.

No placeholder citations were found. Relevant work not cited: Corlevi et al. 2006 [C-004] (E_J/E_C of one junction tuned in situ from strong to weak coupling); Jack et al. 2017 [C-007] (quantum phase diffusion in an STM V junction, same model limit).
