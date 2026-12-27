# Checklist and reference triage

Techniques: non-local lateral spin valve (spin absorption, spin-charge conversion), AHE/SQUID magnetometry, sputtered multilayer. Ad hoc items cover the first.

## Part A: checklist

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and analysis inputs available? | C-AVAILABILITY | whole paper |
| P-2 | Are uncertainties stated and propagated, including model inputs? | C-UNCERTAINTY | θ, λ, σ |
| P-3 | Is there a control where the effect should be absent? | C-CONTROLS | Figs. 3, 4 |
| P-4 | Is each ordinary alternative tested by measurement? | C-CONTROLS | MSHE |
| P-5 | Are offsets and processing steps described? | C-PROCESSING | Figs. 3, 4 |
| P-6 | Is each conclusion no stronger than its result? | C-EVIDENCE | abstract, conclusion |
| P-7 | Are the same samples and values named everywhere? | C-CONSISTENCY | devices, dimensions |
| P-8 | Can quoted numbers be recomputed? | C-CONSISTENCY | Tables S1, S2 |
| P-9 | Do figures show what the text says? | C-CONSISTENCY | Fig. 2b |
| P-10 | Is the number of devices stated, and the scatter consistent with errors? | C-STATISTICS | Table S1 |
| P-11 | Is reciprocity checked for full resistances, not only steps? (benchmark: Büttiker 1986, C-006; unverified beyond record) | ad hoc | Figs. 3, 4 |
| P-12 | Is the absorber's spin diffusion length physically consistent with its layer structure? (benchmark: Sagasta 2016, C-003) | ad hoc | Note 2 |
| P-13 | Is the hard-axis versus easy-axis magnetic state of the absorber accounted for in each configuration? (benchmark: Dolan et al., C-005) | ad hoc | Fig. 4 |

The core card item on blinding/randomization was dropped as not applicable.

## Part B: reference triage

| Ref | Role | Where | Record | Notices | Priority |
|---|---|---|---|---|---|
| [14] Chuang 2020 | closest prior experiment | Intro | matches | none | high |
| [6] Humphries 2017 | T-odd contributions reported | Intro | matches | none | high |
| [17] Sagasta 2016 | Pt benchmark; parameters for S1 | Results, SI | matches | none | high |
| [13]/[5] Salemi 2022 | theory basis, prediction in Fe, Ni, Co | Intro | matches | none | high |
| [21] Dolan 2025 | anisotropy precedent | SI | not checked (no identifier in paper; arXiv:2510.15809 read) | none seen | medium |
| [16] Morota 2011 | basis of Eq. (S2) | SI | matches | none | medium |
| [9] Kimata 2019 | MSHE in antiferromagnets | Intro, conclusion | matches | publisher correction (doi:10.1038/s41586-019-0907-y) | medium |
| [24] Petitjean 2012 | anisotropy theory | Results | matches | none | medium |
| [7] Wang 2021 | theory prediction | Intro | arXiv:2008.05303 read | none seen | medium |

Background (record matched, no notice): [1]–[4], [8], [10], [11], [15], [18]–[20], [22], [23]. [12]: record confirmed through OpenAlex. [25], [26]: records match under corrected page numbers (below).

Citation form: [5] and [13] are the same paper; [25] is Phys. Rev. Lett. 57, 1761 (printed "57, 14"); [26] is IBM J. Res. Dev. 32, 317 (printed "32, 3").

Related work not cited: none named beyond what the paper cites; Refs. [6] and [14] already report the closest precedents.
