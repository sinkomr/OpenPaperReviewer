# Checklist and reference triage

## A. Checklist

Techniques with ad hoc items: SJTM with a superconducting tip; site-resolved STM. Gap fitting has no ad hoc item. No core card was dropped.

| Item | Question | Source | Applies at |
|---|---|---|---|
| P-1 | Are data, and analysis detail, available or sufficient? | C-AVAILABILITY | p.11 |
| P-2 | Do reported values carry uncertainties, and are calibrations described? | C-UNCERTAINTY | Figs. 1-4 |
| P-3 | Is there a control where the contrast should be absent? | C-CONTROLS | ED Figs. 2, 6 |
| P-4 | Are ordinary alternatives tested by measurement or calculation? | C-CONTROLS | p.7-9 |
| P-5 | Is every processing step described, and robust? | C-PROCESSING | Fig. 4, gap fits |
| P-6 | Is the evidence in proportion, with independent lines? | C-EVIDENCE | abstract |
| P-7 | Do abstract and conclusions match the results? | C-EVIDENCE | abstract, p.10 |
| P-8 | Are samples and values consistent, and separate panels separate data? | C-CONSISTENCY | all figures |
| P-9 | Are the number of samples, tips, points and selection rule stated? | C-STATISTICS | Figs. 3, 4 |
| P-10 | Is the Josephson origin checked by its scaling with junction conductance (gJ ∝ GN²)? | ad hoc; C-003, C-004 | Fig. 2 |
| P-11 | Is the map corrected for setpoint / normal-resistance variation (Im·RN²)? | ad hoc; C-004 | Fig. 4 |
| P-12 | Are site assignments registered to the lattice and self-consistent? | ad hoc; C-006 (barrier-layer site geometry) | Figs. 3, 4 |
| P-13 | Is the measured pattern compared quantitatively with the model (contrast, symmetry-equivalent sites)? | ad hoc; C-001 | Fig. 4 |

## B. Reference triage

Record check by `verify_citations.py` (refs 1-27, 29-32): all 31 records with an identifier match; several titles containing mathematics had to be compared by hand. Ref. 28 (Ivanchenko and Zil'berman 1969) has no DOI: not checked. No notice was seen on the records looked up; OpenAlex marks none of those queried as retracted.

| Ref | Role | Cited at | Record | Priority |
|---|---|---|---|---|
| 25 | theoretical basis | p.2, 8-9 | matches | high |
| 23 | prior demonstration of the method | p.2 | matches | high |
| 31 | invariance of the Wannier factor | p.8 | matches | medium |
| 14 | prior SJTM on a cuprate; phase diffusion; Ic² scaling | p.5 | matches | medium |
| 13, 15, 28-30 | basis for gJ, Im ∝ Ic² | p.5 | matches (28 not checked) | medium |
| 7-9 | c-axis tunnelling background | p.2 | matches | low |
| 10-12 | twist-junction background | p.2 | matches | low |
| 26, 27 | gap fitting and two-gap spectra | p.3, 11 | matches | medium |

Other references (1-6, 16-22, 24, 32): background, low priority; records match.

**Incomplete citations:** none.

**Uncited relevant work:** O'Mahony et al. (C-004) states the usual normalisation Im·RN² for Josephson maps on a cuprate; a reader would expect it where the maps are interpreted.
