# Checklist and reference triage

## A. Checklist

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data deposited for the main results? | C-AVAILABILITY 1 | Figs. 2-10 |
| P-2 | Can the analysis be repeated from the code and description? | C-AVAILABILITY 2 | fits |
| P-3 | Same samples and values everywhere? | C-CONSISTENCY 1 | abstract, Table 1, text |
| P-4 | Do quoted numbers recompute? | C-CONSISTENCY 2 | ratios, resistances |
| P-5 | Do figures show what the text says? | C-CONSISTENCY 3 | Figs. 4-10 |
| P-6 | Do separate panels show separate data? | C-CONSISTENCY 4 | Figs. 5-9 |
| P-7 | Is there a comparison where the effect should be absent? | C-CONTROLS 1 | substrate effect |
| P-8 | Are ordinary alternatives tested by measurement? | C-CONTROLS 3 | interpretations |
| P-9 | Is there a second independent measurement? | C-EVIDENCE 2 | heating |
| P-10 | Do conclusions match results? | C-EVIDENCE 3 | abstract, Sec. V |
| P-11 | Are values within established limits? | C-EVIDENCE 4 | F values |
| P-12 | Is every processing step described? | C-PROCESSING 1 | spectra |
| P-13 | Is unprocessed data available? | C-PROCESSING 2 | spectra |
| P-14 | Do results survive reasonable processing choices? | C-PROCESSING 3 | band |
| P-15 | Number of independent devices stated? | C-STATISTICS 1 | substrate comparison |
| P-16 | Are analysis choices disclosed? | C-STATISTICS 3 | bands, Γ grid |
| P-17 | Does scatter fit the stated errors? | C-STATISTICS 4 | Figs. 5-9 |
| P-18 | Uncertainty stated and propagated? | C-UNCERTAINTY 1-2 | F, Γ, a |
| P-19 | Calibration described and checked, including zero-bias Johnson noise of each device? | C-UNCERTAINTY 3; ad hoc (noise thermometry), benchmark C-003 | all noise |
| P-20 | Are series resistance and reservoir heating quantified? | ad hoc (noise thermometry), benchmark C-003 | short wires |
| P-21 | Is substrate temperature rise measured under bias? | ad hoc (noise thermometry), benchmark C-003 | long wires |
| P-22 | Are the fitted thermal parameters identifiable from the data? | ad hoc (electron-phonon fit), benchmark C-008 | Figs. 8-10 |
| P-23 | Is electron temperature checked against a second thermometer, such as resistance? | ad hoc (electron-phonon fit), unverified judgement | long wires |

Ad hoc items were written for two techniques: cross-correlation noise thermometry and electron-phonon heating fits. Dropped core items: blinding and randomization (C-CONTROLS 2) and exceptional-claim strength (C-EVIDENCE 1; no tier-3 claim). C-STATISTICS 2 is covered by P-18.

## B. Reference triage

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [10] Steinbach 1996 | prior work on the same trend | Secs. I, II, V | matches | none found | high |
| [11] Henny 1999 | basis of contact-heating and substrate-heating forms | Secs. I-V | matches | none found | high |
| [26] Chen 2023 | source of the bare-Si control wire | Table 1, p. 13 | matches | none found | high |
| [13] Henny 1997 | source of Γ for Au | p. 7 | matches | none found | medium |
| [38] Pohl 2002 | SiO2 thermal conductivity, supports toy model | p. 23 | matches | none found | high |
| [28] Ma 2010 | Debye temperature of thin Au | p. 7 | matches | none found | low |
| [12] Wellstood 1994 | basis of the T^5 form | p. 6 | matches | none found | medium |
| [39] Zenodo | data | p. 24 | not in Crossref; record opened on Zenodo | none found | high |

Background, low priority: [1]-[9], [14]-[25], [27], [29]-[37]. Records checked for [3], [5], [7]-[9], [19], [25], [29], [30]: all match. [1], [2], [4], [6], [14]-[18], [20]-[24], [27], [31]-[37]: not checked.

Incomplete or placeholder citations: none seen.

Relevant work not cited: Liefrink et al., Phys. Rev. B 49, 14066 (1994), reduced shot noise in diffusive wires of order the energy relaxation length [C-002].
