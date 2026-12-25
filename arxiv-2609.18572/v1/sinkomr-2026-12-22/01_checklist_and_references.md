# Checklist and reference triage

## Part A: Checklist

Techniques: low-frequency and high-frequency Raman, PL, RC, AFM layer counting, DFPT phonons. Ad hoc items written for Raman, AFM, RC and PL fitting. None of the core cards was dropped; blinding and randomisation (C-CONTROLS 2) does not apply.

| Item | Question | Source | Applies |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | p. 9 |
| P-2 | Does each headline number carry a propagated uncertainty? | C-UNCERTAINTY | Ks, µ⊥, E0 |
| P-3 | Is spectrometer and AFM calibration described? | C-UNCERTAINTY | methods |
| P-4 | Are there controls (substrate spectrum, lines from the instrument)? | C-CONTROLS | Fig. 2 |
| P-5 | Are alternatives to the interpretations tested? | C-CONTROLS | Sec. results |
| P-6 | Are energy extraction and fitting steps described? | C-PROCESSING | Figs. 3, 4 |
| P-7 | Is each claim backed in proportion, with independent lines? | C-EVIDENCE | all |
| P-8 | Do text, tables, figures and SI agree? | C-CONSISTENCY | all |
| P-9 | How many flakes per thickness? | C-STATISTICS | all |
| P-10 | Is scatter consistent with the quoted uncertainties? | C-STATISTICS | Fig. 3d, 4a |
| P-11 | Raman: are Stokes and anti-Stokes shear frequencies symmetric about zero, and is the offset handled? | ad hoc; benchmark O'Brien 2016 [C-006] for low-frequency mode analysis (the offset test itself is unverified judgement) | Fig. 3 |
| P-12 | Raman: are band widths physically consistent with the assignment (multiphonon bands broad)? | ad hoc; benchmark Zhao 2013 [C-005] | Fig. 2 |
| P-13 | AFM: do step heights scale with the layer spacing? | ad hoc; unverified judgement (geometry from the paper's own c) | SI |
| P-14 | RC: is thin-film interference considered when resonance energies are read? | ad hoc; unverified judgement | Fig. 4b |
| P-15 | PL fit: does the fitted parameter survive a change of fitting range or layer thickness? | ad hoc; unverified judgement | Fig. 4a |

## Part B: Reference triage

Record checks by `verify_citations.py` (11 references).

| Ref | Role | Where | Record | Notices | Priority |
|---|---|---|---|---|---|
| [56] Sriv 2018 | source of parent Ks values | p. 6, Table I | matches | none found | high |
| [62] Liu 2020 | source of parent A, B energies | Table I | matches | none found | high |
| [63] Kopaczek 2022 | source of parent C, D, E0 | Table I | matches | none found | high |
| [15] Zhang 2014 | mode assignments, alloy behaviour | p. 2-4 | matches | none found | high |
| [17] Kopaczek 2021 | C, D assignment | p. 7 | matches | none found | medium |
| [21] Zhao 2013 | parent A1g values | p. 4, Table I | matches | none found | medium |
| [23] O'Brien 2016 | parent shear-mode energies | p. 5, Table I | mismatch: year cited 2015, record 2016 | none found | medium |
| [51] Zhang 2019 | MoSe2 A1g | Table I | matches | none found | medium |
| [55] Li 2023 | areal mass densities | p. 5 | matches | none found | medium |
| [64] Tongay 2014 | layer thickness 0.7 nm | p. 6 | matches | none found | medium |
| [65] Kam 1984 | bulk indirect gap 1.198 eV | p. 7 | matches | none found | medium |

All other references are background, low priority, and were not record-checked (they carry no identifier in the paper).

Incomplete citations: the data link is missing (p. 9). Relevant uncited work: none named.
