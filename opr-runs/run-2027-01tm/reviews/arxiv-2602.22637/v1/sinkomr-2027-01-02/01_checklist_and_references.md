# Checklist and reference triage

## Part A: Checklist

Techniques with ad hoc items: scanning tunneling spectroscopy with gap fitting, Josephson STM, moiré Fourier and phase analysis. No core card was dropped.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are two-gap fits compared with alternatives and given parameter uncertainties? | ad hoc (STS); unverified judgement | Fig. 2, ED Figs. 2, 7 |
| P-2 | Do gaps, phases and amplitudes carry uncertainties? | C-UNCERTAINTY | Figs. 2, 4 |
| P-3 | Is the junction phase-diffusive (EJ < kBT) at the setpoints used? | ad hoc (Josephson STM); benchmark Cho et al. 2019 [C-003] | Methods |
| P-4 | Do 2D maps cover several modulation periods for each headline state? | C-EVIDENCE | Figs. 2-4 |
| P-5 | Are modulations shown to be independent of the tunneling setpoint? | C-CONTROLS; ad hoc (STS), unverified judgement | Figs. 2-4 |
| P-6 | Do independent tips or analyses agree numerically? | C-CONSISTENCY | Fig. 3, ED Fig. 5 |
| P-7 | Are harmonics distinguished from lattice peaks in the Fourier analysis? | ad hoc (moiré Fourier analysis); unverified judgement | Fig. 2 |
| P-8 | Are phase relations measured on the same pixels? | ad hoc (phase analysis); unverified judgement | Figs. 2, 3 |
| P-9 | Is the moiré assignment consistent with the two lattices? | C-CONSISTENCY | Fig. 1 |
| P-10 | Is the number of independent samples, areas and tips stated? | C-STATISTICS | all |
| P-11 | Is there a comparison where the effect should be absent? | C-CONTROLS | all |
| P-12 | Is the model stated and tested against data? | C-EVIDENCE | p. 10 |
| P-13 | Are novelty statements checked against prior work? | C-EVIDENCE | Introduction |
| P-14 | Are the data available? | C-AVAILABILITY | p. 13 |
| P-15 | Is every processing step described? | C-PROCESSING | Figs. 2-4 |

No user concerns (standard review).

## Part B: Reference triage

Records were looked up with verify_citations.py (identifiers taken from the publisher's reference list where the work appears there, otherwise supplied and confirmed by the lookup). 67 of 69 references match; [22] (Larkin 1965) has no identifier and is not checked; [69] is a DataCite record, confirmed through the Zenodo API. One first-pass mismatch on [10] was a wrong identifier entered by this review, not an error in the paper. No notices were reported.

| Reference | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [1] Kong 2025 | definition of CPDM | p. 2 | matches | none found | high |
| [57] Cho 2019 | basis of the superfluid-density method | p. 6, 12 | matches | none found | high |
| [44] Yi 2023 | Tc, lattice tuning, multiband | pp. 4, 8, 10 | matches | none found | high |
| [43] Liang 2020 | Tc of Sb2Te3/FeTe | pp. 4, 8, 10 | matches | none found | medium |
| [45] He 2014 | Tc of Bi2Te3/FeTe | pp. 8, 10 | matches | none found | medium |
| [46] Yi 2024 | multiband superconductivity | p. 10 | matches | none found | medium |
| [58] Kimura 2008 | cuprate anticorrelation | p. 8 | matches | none found | medium |
| [59] Joo 2019 | cuprate anticorrelation | p. 8 | matches | none found | medium |
| [41] Koz 2013 | FeTe lattice constant | p. 4 | matches | none found | medium |
| [42] Mansour 2014 | Sb2Te3, Bi2Te3 constants | pp. 4, 8 | matches | none found | medium |
| [34] Liu 2021, [36] Chen 2021, [37] Deng 2024 | Josephson method | p. 6 | matches | none found | medium |
| [56] Fujita 2014, [65] Lawler 2010 | phase lock-in and drift correction | pp. 6, 12 | matches | none found | medium |
| [68] Ternes 2006 | SIS tunneling | p. 12 | matches | none found | medium |
| [69] Wang, Zenodo | data deposit | p. 13 | confirmed on Zenodo | none found | medium |

Background, low priority, records match: [2]-[21], [23]-[33], [35], [38]-[40], [47]-[55], [60]-[64], [66], [67]. [22] not checked.

**Incomplete or placeholder citations:** none found.

**Relevant work not cited:** Qin et al., "Moiré superlattice-induced superconductivity in one-unit-cell FeTe", Nano Lett. (2021), doi:10.1021/acs.nanolett.0c04048 [C-002], a moiré between square FeTe and hexagonal Bi2Te3 with superconductivity.
