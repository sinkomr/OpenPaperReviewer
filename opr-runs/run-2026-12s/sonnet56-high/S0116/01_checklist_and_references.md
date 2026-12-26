# 01 Checklist and reference triage

## Part A: Checklist

Techniques that matter to the headline: (i) static ARPES difference spectra and resonant photoemission, (ii) trARPES, (iii) XPS, (iv) chemical hydrogenation by HCl immersion. Ad hoc items are written for all four.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data behind the main results available? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis (normalization, fits) described well enough to repeat? | C-AVAILABILITY, C-PROCESSING | Figs. 1g, 3, 4, 5 |
| P-3 | Do headline quantities carry uncertainties, propagated into comparisons? | C-UNCERTAINTY | gaps, time constants, XPS shifts |
| P-4 | Are energy calibration and references described? | C-UNCERTAINTY | XPS, ARPES |
| P-5 | Is there a control in which the hydrogen effect should be absent (e.g. non-acidic immersion, annealed-out sample)? | C-CONTROLS | all comparisons |
| P-6 | Are ordinary alternatives (oxide removal, cleave or spot variation, fluence, normalization) excluded by measurement? | C-CONTROLS | headline claims |
| P-7 | Do processing choices (normalization, background) change the features claimed? | C-PROCESSING | Figs. 1g, 4, 5 |
| P-8 | Are conclusions worded no more strongly than the results, and backed by more than one technique? | C-EVIDENCE | abstract, conclusions |
| P-9 | Do values agree between text, figures and captions, and can derived numbers be recomputed? | C-CONSISTENCY | pp. 4-6 |
| P-10 | Do figures show what the text says, with correct labels? | C-CONSISTENCY | Figs. 3, 5 |
| P-11 | Do separate panels show separate data? | C-CONSISTENCY | Figs. 1, 3, 4 |
| P-12 | Are the number of crystals, cleaves and repeats stated? | C-STATISTICS | all |
| P-13 | Does the scatter fit the measurement? | C-STATISTICS | Figs. 3, 5 |
| P-14 | Do values lie beyond established limits? | C-EVIDENCE | XPS fractions, gaps |
| P-15 | ARPES: are intensity comparisons normalization-independent, and are matrix-element and probing-depth effects considered? | ad hoc; Sobota et al. 2021 [C-014] | Figs. 1, 4 |
| P-16 | trARPES: are pump fluence, delay and equivalent conditions matched, and is intensity not read as density of states? | ad hoc; Boschini et al. 2024 [C-015] | Figs. 3, 4 |
| P-17 | XPS: are components fitted with stated line shapes and constraints, and checked against overlapping levels? | ad hoc; Major et al. 2020 [C-016], abstract only | Fig. 5 |
| P-18 | Hydrogenation: is uptake shown independently (mass spectrometry, transport, magnetometry) and surface chemistry checked? | ad hoc; Deng et al. 2022 [C-002] | all treated samples |

No core card was dropped as a whole.

## Part B: Reference triage

Record check: `verify_citations.py` on the DOIs found for 35 of 36 entries; all match on first author and year, no notices returned. Ref. [25] was not located by the bibliographic query: not checked (background).

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [18] Tamanna 2024 | basis of method; main support for hydrogen effects in MST | pp. 1, 2, 5 | matches | high |
| [26] Deng 2022 | basis of method; Te coordination | pp. 2, 5 | matches | high |
| [10] Liu 2021 | source of antisite numbers; gap-composition statement | pp. 1, 4 | matches | high |
| [9] Xiong 2023 | theoretical basis: defects, DOS, binding sites | pp. 1, 2, 4, 5 | matches | high |
| [35] Xi 2022 | comparison for gap values | p. 4 | matches | high |
| [32] Zhao 2016 | theoretical basis of expected band shift | p. 2 | matches | medium |
| [33] Pinto 2014, [34] Zhang 2023 | alkali-doping mechanism | p. 2 | matches | medium |
| [30] Yan 2019, [31] Eremeev 2017 | orbital character | pp. 2, 4 | matches | medium |
| [8] Li 2022, [36] Iwanowski 2010 | Mn 2p assignment | p. 5 | matches | medium |
| [1] Li 2019 | orbital character, MTI background | pp. 1, 2 | matches | medium |
| [6] Zhang 2011 | n-to-p transition | p. 1 | matches | low |
| [13] Xi 2025 | comparison of band structure | pp. 1, 2 | matches | low |

Background, low priority, records matching: [2], [3], [4], [5], [7], [11], [12], [14], [15], [16], [17], [19], [20], [21], [22], [23], [24], [27], [28], [29].

Incomplete or garbled entries: [2] and [4] print the volume as "91"; [22] prints "New Series 323" for Science 323; several entries lack article numbers. No placeholder citations.

Relevant uncited work: none identified that could be named and opened.
