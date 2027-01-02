# Checklist and reference triage

## A. Checklist

Techniques: field-modulation dHvA with LK analysis, piezo uniaxial stress, capacitive dilatometry (quantum oscillations in magnetostriction), DFT. Ad hoc items were written for the first three.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data for the main results available? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY 2 | FFTs, fits |
| P-3 | Are samples and values the same everywhere? | C-CONSISTENCY 1 | all |
| P-4 | Can derived numbers be recomputed? | C-CONSISTENCY 2 | Table I, Luttinger, gamma_el |
| P-5 | Do figures show what the text says? | C-CONSISTENCY 3 | Figs. 2-5, 7, 9 |
| P-6 | Is there a comparison where the effect is absent? | C-CONTROLS 1 | zero-stress data |
| P-7 | Are alternatives tested by measurement? | C-CONTROLS 3 | amplitude loss, mass change |
| P-8 | Do independent methods support headlines? | C-EVIDENCE 2 | slopes, masses |
| P-9 | Are conclusions stated no more strongly than results? | C-EVIDENCE 3 | abstract, summary |
| P-10 | Are processing steps and their robustness shown? | C-PROCESSING 1, 3 | FFT windows, fit ranges |
| P-11 | Is raw data shown? | C-PROCESSING 2 | Fig. 2a |
| P-12 | Is sample size stated? | C-STATISTICS 1 | one crystal |
| P-13 | Are effect sizes given with uncertainties? | C-STATISTICS 2, C-UNCERTAINTY 1 | masses, ratios, sigma_crit |
| P-14 | Are uncertainties carried through, including calibration? | C-UNCERTAINTY 2, 3 | stress axis |
| P-15 | Are LK masses stable against the temperature window, and is thermometry checked? (benchmark: Bergemann et al. 2003, C-009, abstract only) | ad hoc | Fig. 3 |
| P-16 | Are frequencies assigned by a stated criterion above noise and resolution? (unverified judgement) | ad hoc | Fig. 2 |
| P-17 | Is the stress scale tied to a force measurement? (benchmark: Jerzembeck et al. 2022, C-001) | ad hoc | Table II |
| P-18 | Is amplitude loss under stress quantified (Dingle analysis) before it is assigned to inhomogeneity? (unverified judgement) | ad hoc | Fig. 2 |

Dropped: C-CONSISTENCY 4 (no panel presented twice as separate measurements; Fig. 7 replots Fig. 3 data, which its caption allows), C-CONTROLS 2 (blinding does not apply), C-EVIDENCE 1 and 4 (no tier-3 claim or value beyond limits), C-STATISTICS 3 and 4 as separate items (covered by P-10 and P-16).

## B. Reference triage

| Ref | Role | Cited | Record | Priority |
|---|---|---|---|---|
| 16 Jerzembeck 2022 | stress scale, DFT critical stress, Hc2 comparison, warping | pp. 1, 2, 6-8 | matches | high |
| 11 Sunko 2019 | contrast with in-plane stress | pp. 1, 5 | matches | high |
| 37 (listed as Perdew, Burke, Ernzerhof 1996) | DFT functional | p. 9 | matches the listed paper | medium |
| 25 Burganov 2016 | similar mass enhancement | pp. 2, 5, 6 | matches | medium |
| 22 Mackenzie 1996, 23 Bergemann 2003, 24 Forsythe 2002 | zero-stress frequencies and masses; gamma_el formula | pp. 2, 5, 6 | matches | medium |
| 17 Mackenzie and Maeno 2003 | mass enhancement 3-5.5 | p. 1 | matches | low |

Background, records matching, no notices reported by the lookup: 9, 12, 13, 14, 15, 18, 19, 20, 21, 33, 35, 42. Ref. 1 was not checked (the identifier first tried was wrong). Refs. 2-8, 10, 26-32, 34, 36, 38-41 were not checked (no identifier in the list; background or textbook).

Incomplete citations: the statement that the behaviour "is consistent with previous thermodynamic studies under uniaxial stress" (p. 6) has no citation.

Relevant work not cited: D. Shoenberg and B. R. Watts, The effect of tension on the Fermi surfaces of the noble metals, Philos. Mag. (1967), doi:10.1080/14786436708222763. It reports dHvA under uniaxial tension and bears on the novelty statement in the abstract.
