# Phase 1: checklist and reference triage

## Part A: checklist

Techniques that matter to the headline: thermodynamic and transport characterization, ARPES, DFT band topology, AHC calculation. Ad hoc items were written for all four. Core-card items about blinding and randomization (C-CONTROLS 2) and significance thresholds (C-STATISTICS 2) do not apply and were dropped.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data for the main results available? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is the analysis and calculation described well enough to repeat? | C-AVAILABILITY 2 | Sec. II |
| P-3 | Same samples and values everywhere? | C-CONSISTENCY 1 | text, captions, figures |
| P-4 | Do derived numbers recompute? | C-CONSISTENCY 2 | Figs. 3, 6, S3 |
| P-5 | Do figures show what the text says? | C-CONSISTENCY 3 | all figures |
| P-6 | Are separate measurements separate data? | C-CONSISTENCY 4 | Figs. 3, 6, S4, S5 |
| P-7 | Is there a control or null where the effect should be absent? | C-CONTROLS 1 | Fig. 10 (0 T), Fig. 5 |
| P-8 | Are ordinary alternatives tested? | C-CONTROLS 3 | Secs. IV, V |
| P-9 | Is evidence in proportion to the claim? | C-EVIDENCE 1, 2, 3 | abstract, summary |
| P-10 | Do values lie within established limits? | C-EVIDENCE 4 | Fig. 3, SOC values |
| P-11 | Are processing steps described? | C-PROCESSING 1, 3 | Figs. 6, S4 |
| P-12 | Are sample numbers and choices stated? | C-STATISTICS 1, 3 | Sec. II |
| P-13 | Is scatter consistent with the measurement? | C-STATISTICS 4 | Fig. 3 |
| P-14 | Are uncertainties and calibrations given? | C-UNCERTAINTY 1, 2, 3 | all measured values |
| P-15 | ARPES: are dispersions extracted quantitatively and k_z assigned from a photon-energy scan? Benchmark: C-009 | ad hoc | Figs. 6, S3 |
| P-16 | ARPES: do polarization assignments follow the matrix-element selection rules? Benchmark: C-009 | ad hoc | Figs. S4, S5 |
| P-17 | Topology: is the invariant one that is defined for the magnetic state, and are surface-state consequences stated for that state? Benchmark: C-008 | ad hoc | Sec. V |
| P-18 | Topology: is a band inversion checked against a beyond-GGA functional when the gap is meV-scale? Benchmark: C-001, C-007 | ad hoc | Secs. IV, V |
| P-19 | Magnetometry and calorimetry: do moment, susceptibility and magnetic entropy agree with S = 7/2 Eu2+? Benchmark: C-002, C-003 | ad hoc | Fig. 3 |
| P-20 | AHC: is the field-to-splitting input stated, and does the zero-field calculation vanish as symmetry requires? Benchmark: C-008 for the symmetry | ad hoc | Fig. 10 |

## Part B: reference triage

Record checks were run with verify_citations.py on the entries with identifiers; all matched. Nelson (Ref. 50) matched after looking up its DOI (10.1021/acs.chemmater.4c00656). No retraction or correction notice was reported.

| Ref. | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 17 Marshall | earlier Z2 result, Fermi level | intro, IV, V | matches | high |
| 23 Kondo | AHE data and mechanism | IV A, VI | matches | high |
| 42 Pakhira | source of -0.1 eV AHC peak; moments | III A, III C, IV A | matches | high |
| 21 Kabir | earlier Dirac-state report | intro | matches | high |
| 18 Pakhira neutron | magnetic structure, moment | III C | matches | medium |
| 22 Wang | claim of gap closing | intro, IV B | matches | high |
| 50 Nelson | K dosing in EuCd2As2 | IV B, VI | matches | medium |
| 55 Kundu | similar result in SmMg2Bi2 | V | matches | medium |
| 51 Choudhury | SOC dependence | IV B | matches | medium |
| 63 Park | CD and orbital angular momentum | S3 | matches | medium |
| 6, 9, 10, 53 | Fermi-level discrepancy in EuCd2As2, EuZn2As2 | IV B | matches | medium |
| 41 May | second-order transition, lattice parameters | III A, III C | matches | low |
| 54 Fu and Kane | Z2 definition | V | matches | low |

Background, low priority (record not checked where no identifier was looked up): 1-5, 7, 8, 11-16, 19, 20, 24-40, 43-49, 52, 56-62.

Incomplete citations: Ref. 52 is a placeholder "[URL will be inserted by publisher]".

Relevant work not cited: the hybrid-functional result in Ref. 23 itself is not mentioned (the paper cites the reference only for the AHE); the antiferromagnetic topological insulator classification of Mong, Essin and Moore (C-008); Ramirez et al., J. Solid State Chem. 231, 217 (2015), which reports heat capacity and susceptibility of EuMg2Bi2 (C-003).
