# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: plane-wave DFT (SCAN) with pDOS, pCOHP and Bader analysis; convex-hull thermodynamics; BSE simulation of O K XAS/RIXS; experimental Fe and Sb K-edge XANES/EXAFS; experimental O K XAS/RIXS reused from [20]. Ad hoc items are written for DFT bonding analysis, convex hull, EXAFS and RIXS assignment.

| Item | Source | Question | Where |
|---|---|---|---|
| P-1 | C-AVAILABILITY | Are data behind the results available, with a location? | Data statement |
| P-2 | C-AVAILABILITY | Are structures, inputs and analysis described or shared well enough to repeat? | Methods |
| P-3 | C-CONSISTENCY | Same samples and values in text, tables and figures? | all |
| P-4 | C-CONSISTENCY | Do derived numbers follow from tabulated values? | Tables S1-S3 |
| P-5 | C-CONSISTENCY | Do figures show what the text says? | Figs. 2-4, S2, S3, S7 |
| P-6 | C-CONSISTENCY | Are separate measurements separate data? | Figs. 3, S2, S3 |
| P-7 | C-CONTROLS | Is there a case where the effect should be absent, shown to be absent? | LFVO; RIXS |
| P-8 | C-CONTROLS | Are ordinary alternative explanations of stability and of the RIXS feature tested? | II.B, II.C |
| P-9 | C-EVIDENCE | Is the evidence proportionate to the design-principle claim, with independent lines? | Abstract, III |
| P-10 | C-EVIDENCE | Do conclusions match results? | III |
| P-11 | C-PROCESSING | Are EXAFS processing steps described and raw data shown? | Figs. S2, S3 |
| P-12 | C-UNCERTAINTY | Do reported quantities carry uncertainties or a stated accuracy? | Tables S1-S3 |
| P-13 | C-UNCERTAINTY | Are energy scales and shifts calibrated and stated? | Figs. 3, S4, S6 |
| P-14 | C-STATISTICS | How many samples and scans stand behind the measurements? | Figs. S2, S3 |
| P-15 | ad hoc (DFT bonding) | Is covalency compared between compounds with integrated pCOHP for every case compared? Benchmark: Deringer et al. 2011 (pCOHP method), C-012. | Table S1 |
| P-16 | ad hoc (hull) | Is a hull energy treated as evidence of metastability/synthesizability with its limits? Benchmark: Sun et al. 2016, C-011. | II.B, II.D |
| P-17 | ad hoc (EXAFS) | Are bond lengths obtained from a fit with uncertainties rather than from the transform magnitude? Benchmark: Ravel and Newville 2005, C-013. | Figs. S2, S3 |
| P-18 | ad hoc (RIXS) | Is a spectral feature's assignment checked against a compound or calculation lacking the state? Unverified reviewer judgement (no benchmark opened). | II.C |
| P-19 | ad hoc (DFT stability) | Is O-O dimer formation tested by minimum distances or a search for dimerized configurations? Unverified reviewer judgement. | II.B |

No core card was dropped. C-STATISTICS applies only weakly (calculations are deterministic).

## Part B: Reference triage

Record check: `verify_citations.py` on all 58 references in this run: 58 match; no correction or retraction reported.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 7 McCalla 2015 JACS | cited for instability; studies this compound | I | matches | high |
| 20 Ramachandran 2026 | premise (LFSO reversibility, charged state), structures, experimental RIXS/XAS | I, II, S1 | matches | high |
| 13 McCalla 2015 Science | O-O dimer distance range | II.B | matches | high |
| 16 Chen 2019 | O-O dimer distance range | II.B | matches | medium |
| 29 Delmas 1980 | O3-O1 transition of LFSO | II.A | matches | medium |
| 33 Jamil 2024 | Sb doping benefits and mechanism | II.B | matches | medium |
| 34 Li 2026, 35 Zou 2025 | p-block dopant mechanism | II.B | matches | medium |
| 36 Cui 2011, 37 Ma 2022 | Sb doping benefits | II.B | matches | low |

Background, low priority, all records matching: 1-6, 8-12, 14, 15, 17-19, 21-28, 30-32, 38-58.

Incomplete or placeholder citations: none found.

Relevant work not cited:
- Mizoguchi and Woodward, Chem. Mater. 16, 5233 (2004), doi:10.1021/cm049249w: electronic structure of antimonates and other main-group oxides with octahedra in terms of metal ns - O 2p interaction. A reader would expect it because the paper presents this interaction as its central finding.
- Ref. 7 is cited, but its findings on this compound are not discussed.
