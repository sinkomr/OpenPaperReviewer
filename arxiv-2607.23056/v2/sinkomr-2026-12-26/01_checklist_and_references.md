# Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: high-pressure transport, in-field transport (Hc2), dc magnetization (Hc1, derived lengths), composition-averaged "cocktail" comparison, structural assignment. Ad hoc items were written for all five.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and analysis available? | C-AVAILABILITY | whole paper |
| P-2 | Do headline numbers carry uncertainties, propagated into derived ones? | C-UNCERTAINTY | Figs. 1–7, Table 1 |
| P-3 | Are pressure and magnetometry calibrations described? | C-UNCERTAINTY | methods |
| P-4 | Are fits, criteria and extractions described and robust? | C-PROCESSING | Figs. 2, 5, 7 |
| P-5 | Do controls separate the claimed effect from apparatus, sample or composition effects? | C-CONTROLS | Fig. 7, structure claim |
| P-6 | Are alternatives to headline interpretations tested? | C-CONTROLS | pp. 13–15 |
| P-7 | Are conclusions no stronger than the results? | C-EVIDENCE | abstract, conclusion |
| P-8 | Do values exceed established limits or published ones without comment? | C-EVIDENCE | Figs. 4, 6 |
| P-9 | Do text, figures and tables agree and recompute? | C-CONSISTENCY | Table 1, Figs. 3, 4, 5, 7 |
| P-10 | How many samples and runs stand behind each result? | C-STATISTICS | all |
| P-11 | Is the sample's structure and composition shown for the pieces measured? | ad hoc (benchmark C-001) | p. 4, Table 1 |
| P-12 | Is Hc2 shown to be insensitive to the Tc criterion, above all for broad transitions? | ad hoc (unverified judgement) | Figs. 2, 3 |
| P-13 | Is Hc1 extraction checked against the shielding expected for the sample, with demagnetization? | ad hoc (unverified judgement) | Figs. 4, 5 |
| P-14 | Are lambda and kappa consistent with independent values on the same composition? | ad hoc (benchmark C-002) | Fig. 5 |
| P-15 | Are pressure points, including ambient, measured on one sample in one setup, and are fits shown? | ad hoc (unverified judgement) | Fig. 7 |
| P-16 | Are the elemental reference values of the composition average stated and correct? | ad hoc (benchmark C-003) | Table 1 |

Dropped: none of the core cards; blinding and randomization within C-CONTROLS do not apply.

## Part B: Reference triage

Record checks by `verify_citations.py` on DOIs supplied by this review (the paper lists none). Notices: none reported by that lookup for any record checked.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [31] Marik 2019 | source of synthesis, structure labels, x = 0.56 Hc1; comparison of Tc | pp. 3–12 | matches | high |
| [30] Motla 2022 | prior x = 0.10 results | pp. 3, 4 | matches | high |
| [29] Sereika 2025 | hcp-to-bcc at 44 GPa; motivation | pp. 3, 14, 15 | exists (DOI 10.1103/zsmk-3vnt, found in Phase 4) | medium |
| [37] Adachi 2017 | support for coupled electronic-structural suppression | p. 5 | matches | medium |
| [38] Collignon 2017 | same | p. 5 | matches | medium |
| [19] Wu 2020 | highest Tc and Hc2 among HEAs; analogy | pp. 2, 5 | matches | medium |
| [48] Liu 2024 | cocktail ratios and method | pp. 11, 12 | matches | medium |
| [10] Sun and Cava 2019 | HEA types; compression trend | p. 3 | matches | low |
| [26] Guo 2017, [27] Pristáš 2023, [28] Wu 2024 | pressure background | p. 3 | match | low |
| [36] Collver 1973 | amorphous-alloy Tc curve | pp. 4, 11 | matches | low |

Background, low priority: [18], [35], [39], [40], [43], [45] (records match); [1]–[9], [11]–[17], [20]–[25], [32]–[34], [41], [42], [44], [46], [47], [49]–[61] not checked (no identifier given in the paper).

Incomplete or placeholder citations: none found.

Relevant work not cited:
- G. C. Jose, K. Chakrabarty, Y. K. Vohra, Phys. Rev. B 114, 094508 (2026): pressure study of superconducting hexagonal Re0.6(HfZrNbTi)0.4, published before v2 (C-004).
- D. K. Finnemore et al., Phys. Rev. 149, 231 (1966): Tc of pure Nb (C-003), needed for Table 1.
