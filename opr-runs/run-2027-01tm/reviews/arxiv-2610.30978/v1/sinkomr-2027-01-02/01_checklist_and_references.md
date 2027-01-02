# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards (none dropped except as noted):

- P-1 [C-AVAILABILITY 1] Are the data behind the spectra and fits available?
- P-2 [C-AVAILABILITY 2] Is code or analysis detail sufficient (fits, DFT)?
- P-3 [C-UNCERTAINTY 1] Do reported quantities carry uncertainties?
- P-4 [C-UNCERTAINTY 2] Are uncertainties propagated (ε∞, SW)?
- P-5 [C-UNCERTAINTY 3] Is reflectivity and resistivity calibration described?
- P-6 [C-CONSISTENCY 1] Are samples and values the same everywhere?
- P-7 [C-CONSISTENCY 2] Do derived numbers recompute?
- P-8 [C-CONSISTENCY 3] Do figures show what the text says?
- P-9 [C-CONSISTENCY 4] Do separate panels show separate data?
- P-10 [C-CONTROLS 1,3] Are headline interpretations tested against alternatives?
- P-11 [C-EVIDENCE 2,3,4] Independent support; conclusions matched to results; values beyond published ones?
- P-12 [C-PROCESSING 1,2,3] Are processing steps described and robust?
- P-13 [C-STATISTICS 1,4] Number of samples; scatter.

Dropped: C-CONTROLS 2 (blinding) and C-STATISTICS 2, 3 (significance tests) do not apply to spectroscopy of single crystals.

Ad hoc items. Techniques: infrared reflectivity with Kramers-Kronig and Drude-Lorentz analysis; DFT optical conductivity. Items for both.

- P-14 [ad hoc] Are the KK extrapolations stated, including a physically based high-frequency one? Benchmark: Tanner 2015 (C-018). p.2.
- P-15 [ad hoc] Does the Drude fit extrapolate to the measured dc conductivity? Unverified judgement (standard practice, no opened source). p.3, p.5.
- P-16 [ad hoc] Is the calculated intraband plasma frequency compared with the Drude one? Unverified judgement. p.4.
- P-17 [ad hoc] Does the calculated spectrum match measured peak positions and shapes with a stated, consistent energy correction? Unverified judgement. p.3-4.
- P-18 [ad hoc] Are structural inputs (internal coordinate) and k-mesh convergence stated? Unverified judgement. p.2.

## Part B: Reference triage

Record check: all references with an identifier (44) were run through verify_citations.py: 43 match; [28] mismatch only in that the reference text has no year. [35], [37], [39], [43] have no identifier and are not checked. No retraction or correction notices were reported.

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| [8] Yang 2018 | source of 0.18 eV shift, Fermi surface | p.4 | matches | high |
| [29] Politano 2018 | comparison for plasmon and Dirac excitations | p.1, 4, 5 | matches | high |
| [30] Ghosh 2019 | same | p.1, 4 | matches | medium |
| [1] Guo 1986, [3] Dai 2003, [48] Hooda 2021 | earlier calculations of the shift | p.1, 4 | matches | medium |
| [5] Zhang 2017 | resistivity comparison, Dirac points | p.1 | matches | high |
| [10] Pavlosiuk 2018 | hole pocket, multiband transport | p.1, 4 | matches | medium |
| [31] Macis 2024 | comparison: 2500 cm^-1 absorption | p.3 | matches | medium |
| [9] Zheng 2018 | hole pocket | p.4 | matches | medium |
| [45] Mathew Roy 2025, [46] Wu 2015, [47] Xu 2018 | contrast on temperature dependence | p.3 | matches | medium |
| [2] Villaos, [4] Huang, [16] Li, [24] Tharrault | background facts | p.1 | matches | low |

Background, low priority, records matching or not checked: [6, 7, 11-15, 17-23, 25-28, 32-44].

Incomplete citations: none found.

Relevant uncited work: none identified with a source. A search for prior bulk infrared work on these two compounds found only this paper and film studies.
