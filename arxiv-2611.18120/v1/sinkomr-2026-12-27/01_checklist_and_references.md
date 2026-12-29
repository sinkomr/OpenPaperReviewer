# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques that matter: uniaxial tensile testing, DIC, PCA of strain fields. Ad hoc items are given for all three. No core card was dropped.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code available, and the analysis repeatable? | C-AVAILABILITY | whole paper |
| P-2 | Do values and yield strains carry uncertainties and calibration? | C-UNCERTAINTY | Figs. 3, 5, 6 |
| P-3 | Is there a control or null in which the signature should be absent? | C-CONTROLS | Figs. 5, 6 |
| P-4 | Are processing steps stated and robust to parameters? | C-PROCESSING | Sec. 2.2 |
| P-5 | Is the evidence proportionate and are conclusions matched to results? | C-EVIDENCE | abstract, Sec. 5 |
| P-6 | Do strains, sample lists and figures agree with each other? | C-CONSISTENCY | Figs. 3-6, p. 4 |
| P-7 | Number of independent specimens, and choices made after seeing the data? | C-STATISTICS | p. 4, Sec. 3 |
| P-8 | Is specimen strain measured over the gauge section (extensometer or virtual extensometer), not from crosshead travel? | ad hoc; unverified judgement (ASTM E8 not opened) | p. 4 |
| P-9 | Are DIC subset, step, strain window and static noise floor reported? | ad hoc; unverified judgement | Sec. 2.2 |
| P-10 | Is the arbitrary sign of each singular vector fixed by a stated rule? | ad hoc; benchmark C-003 | Figs. 5, 6 |
| P-11 | Is centring stated and consistent with the signs of the outputs? | ad hoc; follows from linear algebra | Eqs. 2-4 |

## Part B: Reference triage

Record checks were made by DOI lookup with the method's script. No correction or retraction notice was reported on any record.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [13] Mäkinen et al. 2022 | basis of the method; PCA2-peak yield detection | pp. 2, 5, 10 | no DOI in list; opened as arXiv:2211.04794 | high |
| [14] Mammadli et al. 2025 | basis of preprocessing and failure prediction | pp. 2, 5, 12 | matches | high |
| [18] Sekhar et al. 2019 | precipitation interpretation | pp. 3, 10 | matches | medium |
| [17] Khadyko et al. 2019 | DIC localization in heat-treated AA6063 | pp. 3, 10 | matches | medium |
| [27] Muñoz et al. 2020 | same | p. 10 | matches (surname form differs) | medium |
| [15], [16], [23] | precipitation background | pp. 3, 10 | match | low |

Background, low priority: [1]-[6], [8]-[12], [19]-[22], [24]-[26], [28]-[30]; DOI records match where a DOI is given (differences of author-name form only for [19] and [21]; [24]-[26] not checked). [7] is printed without its authors (the DOI record lists Li and five others).

Incomplete citations: [7] lacks authors.

Uncited relevant work: the sign-ambiguity literature (C-003) bears directly on reading a component's maximum.
