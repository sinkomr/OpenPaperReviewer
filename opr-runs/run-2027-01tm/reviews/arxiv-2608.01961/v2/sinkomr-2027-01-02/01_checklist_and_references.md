# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: Raman spectroscopy (ad hoc items written), DFPT phonon calculations (ad hoc), ARPES/STM/STEM (supporting; no ad hoc items).

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Data behind main results available and where? | C-AVAILABILITY 1 | p. 6 |
| P-2 | Analysis code or full description? | C-AVAILABILITY 2 | all |
| P-3 | Uncertainties stated? | C-UNCERTAINTY 1 | peak positions, widths |
| P-4 | Uncertainties propagated, including model assumptions? | C-UNCERTAINTY 2 | DFPT, exciton energies |
| P-5 | Spectrometer calibration and resolution described? | C-UNCERTAINTY 3 | Raman |
| P-6 | Control where the effect should be absent? | C-CONTROLS 1 | bare SiC reference |
| P-7 | Ordinary alternatives tested by measurement? | C-CONTROLS 3 | peak assignments |
| P-8 | Processing steps described? | C-PROCESSING 1 | Fig. 1d, 2, 3a |
| P-9 | Raw data for key results? | C-PROCESSING 2 | Fig. 3a |
| P-10 | Features robust to processing choices? | C-PROCESSING 3 | weak peaks |
| P-11 | Evidence in proportion to claim? | C-EVIDENCE 1 | assignments |
| P-12 | Independent lines of evidence? | C-EVIDENCE 2 | assignments |
| P-13 | Conclusions no stronger than results? | C-EVIDENCE 3 | abstract, conclusion |
| P-14 | Values beyond established limits? | C-EVIDENCE 4 | linewidths |
| P-15 | Same samples and values everywhere? | C-CONSISTENCY 1 | throughout |
| P-16 | Quoted numbers recomputable? | C-CONSISTENCY 2 | energies, frequencies |
| P-17 | Figures show what the text says? | C-CONSISTENCY 3 | Fig. 3 |
| P-18 | Separate panels show separate data? | C-CONSISTENCY 4 | Fig. 1–3 |
| P-19 | Sample size and unit of replication? | C-STATISTICS 1 | all |
| P-20 | Effect sizes with uncertainties? | C-STATISTICS 2 | enhancement |
| P-21 | Analysis and selection choices disclosed? | C-STATISTICS 3 | spots shown |
| P-22 | Scatter consistent with noise? | C-STATISTICS 4 | Fig. 1f |
| P-23 | Is a resonance shown from intensities normalised to a non-resonant reference, at several energies close to the transition? | ad hoc, Raman; benchmark: unverified judgement | Fig. 3a |
| P-24 | Are mode symmetries assigned from polarisation selection rules, in parallel and crossed geometry? | ad hoc, Raman; benchmark: unverified judgement | Fig. 1f, S1, S3 |
| P-25 | Is the spectral resolution compared with quoted linewidths at each excitation? | ad hoc, Raman; benchmark: unverified judgement | p. 4 |
| P-26 | Does the DFPT model keep the strain and stacking of the real system, or say what the mismatch does? | ad hoc, DFPT; benchmark Gehrig [7] for the measured commensuration | p. 4 |
| P-27 | Are calculated interface modes converged with slab thickness? | ad hoc, DFPT; benchmark: unverified judgement | Fig. 1e |

No core item dropped.

## Part B: Reference triage

Record check by `verify_citations.py` on the 46 DOIs linked in the PDF plus [8], [25], [44], [49], [50] (DOIs added by the reviewer): 51 match; [42] (book) has no identifier and was not checked. Two titles ([50], [52]) could not be compared automatically because of markup in the record; authors and year agree. No correction or retraction notices were reported.

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| [6] Reis 2017 | basis: pristine bismuthene, band gap | p. 1, 4 | matches | medium |
| [7] Gehrig 2025 | sole support: structure, STM/STEM, doping, coexistence | p. 1–5 | matches | high |
| [10] Schmitt 2024 | Raman method; air modes; two-phonon analogy; capping negligible | p. 1–6 | matches | high |
| [19] He 2022a | background Raman of 2D materials | p. 2 | matches | low |
| [20] He 2022b | Ga has no intrinsic optical modes; capping negligible | p. 3 | matches | medium |
| [22] Wetherington 2021 | 122 cm−1 feature absent on graphene/SiC | p. 3 | matches | high |
| [24] Syperek 2022 | exciton energies, Fig. 3c | p. 5 | matches | high |
| [32] Neumann 2015 | 2D width as crystalline-quality measure | p. 3 | matches | medium |
| [33] Lee 2008 | 2D narrower than graphene on SiC | p. 3 | matches | medium |

Background, low priority (records match): [1]–[5], [8], [9], [11]–[18], [21], [23], [25]–[31], [34]–[41], [43]–[52]. [42] not checked.

Placeholder citations: none found. Uncited relevant work: none named.
