# Checklist and reference triage

## Part A: Checklist
Techniques: XRD/pole figure, AFM topography under bias, c-AFM, PFM spectroscopy, STEM-EELS/lattice mapping, capacitor P-E and yield statistics. Ad hoc items written for AFM-under-bias, c-AFM, PFM, STEM-EELS and yield.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and analysis available? | C-AVAILABILITY | whole paper |
| P-2 | Do headline quantities carry uncertainties and calibration? | C-UNCERTAINTY | Figs. 2-5 |
| P-3 | Is there a control in which each effect should be absent? | C-CONTROLS | SPM, EELS, yield |
| P-4 | Are ordinary alternatives tested by measurement? | C-CONTROLS | mechanism |
| P-5 | Are processing steps (flattening, fitting, lattice mapping) described? | C-PROCESSING | Figs. 2-5 |
| P-6 | Is evidence proportionate and are conclusions matched to results? | C-EVIDENCE | abstract, conclusion |
| P-7 | Same samples, values and conditions everywhere; figures match text? | C-CONSISTENCY | whole paper |
| P-8 | What is the unit of replication and n? | C-STATISTICS | all |
| P-9 | Is the height change separated from charging, electrostatic and tip-induced electrochemical effects? (benchmark: Balke et al. 2015, C-004) | ad hoc | Figs. 3, 4 |
| P-10 | Does the sign and size of height change agree with chemical expansion of LSMO? (benchmark: Nukala et al. 2021, C-001; Kumari et al. 2020, C-002) | ad hoc | Fig. 4, Discussion |
| P-11 | Is the c-AFM current budget consistent with the claimed Faradaic source? (unverified judgement: charge conservation) | ad hoc | Fig. 2 |
| P-12 | Are PFM loops distinguished from non-ferroelectric hysteresis? (benchmark: C-004) | ad hoc | Fig. 4C,D |
| P-13 | Is the EELS valence estimate referenced to standards and replicated across lamellae? (benchmark: Varela et al. 2009, C-007) | ad hoc | Fig. 5 |
| P-14 | Is yield compared with adequate numbers of films and capacitors? (unverified judgement) | ad hoc | Fig. 1G, 6F |

Core-card items dropped: randomization/blinding (C-CONTROLS 2) is not meaningful at this stage beyond noting region selection; separate-data check kept under P-7.

## Part B: Reference triage
Record check by scripts/verify_citations.py, run on the paper's DOIs (line-wrapped DOIs re-entered by hand).

| Ref | Role | Where | Record | Notices | Priority |
|---|---|---|---|---|---|
| [8] Yun 2022 | wake-up free; Y:HfO2 phases | pp. 2, 8 | matches | none | medium |
| [10] Wei 2018 | rhombohedral symmetry; wake-up free | pp. 4, 8 | matches | none | medium |
| [11] Nukala 2020 | same | pp. 4, 8 | matches | none | medium |
| [25] Nukala 2021 | theoretical basis of the oxygen-exchange mechanism | pp. 3, 12 | matches (entry in list lacks journal and pages) | none | high |
| [34] Shao 2024 | theoretical basis of mechanism | pp. 3, 12 | matches | none | high |
| [37] Varela 2009 | basis of EELS valence method | p. 10 | matches | none | high |

Background, low priority: [1]-[7], [9], [12]-[24], [26]-[33], [35], [36]. Records match where an identifier exists. [2] has no identifier and no title (not checked). [14] carries a correction (C-009: figure 5 curves swapped; no claim leans on it). [1]=[7], [28]=[29], [16]=[32] are duplicate entries.

Incomplete citations: [2], [25]. Relevant work not cited: prior observation of oxygen gas evolution and junction deformation during oxide electroforming (Yang et al. 2009, C-003); non-ferroelectric PFM hysteresis (Balke et al. 2015, C-004).
