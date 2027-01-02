# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: MBE growth, XPS/LEED, STM/STS and nc-AFM, magnetic-field STS, tight-binding modelling, DFT. Ad hoc items are written for STS edge spectroscopy, magnetic-field STS and the tight-binding model.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data and code behind the results available? | C-AVAILABILITY | Data statement |
| P-2 | Do quantities carry uncertainties, carried into derived values? | C-UNCERTAINTY | gaps, slopes, decay lengths |
| P-3 | Is there a control where the effect should be absent (unreconstructed HfTe5, wide ribbon, graphene tip reference)? | C-CONTROLS | edge spectra |
| P-4 | Are ordinary alternatives tested by measurement? | C-CONTROLS | mechanism |
| P-5 | Are processing steps (fits, normalization) described and robust? | C-PROCESSING | Figs. 2d, 3c–e |
| P-6 | Is evidence proportionate, with independent lines, for tier-3 claims? | C-EVIDENCE | abstract, conclusions |
| P-7 | Do conclusions match results? | C-EVIDENCE | abstract, conclusions |
| P-8 | Are values and samples consistent across figures and text? | C-CONSISTENCY | Figs. 2, 3, text |
| P-9 | Can derived numbers be recomputed? | C-CONSISTENCY | Fig. 3, model |
| P-10 | Is the number of ribbons and spectra stated? | C-STATISTICS | reproducibility |
| P-11 | Are zero-bias dips from correlations (Coulomb gap, Luttinger liquid) excluded, for example by temperature or lineshape dependence? Benchmark: C-005, C-006 | ad hoc (STS) | central gap |
| P-12 | Is finite-size interedge coupling tested against width with the expected exponential law? Benchmark: C-004 | ad hoc (STS) | central gap |
| P-13 | Are confined states along a finite ribbon excluded by spatial mapping over a length larger than the wavelength? Benchmark: none (unverified judgement) | ad hoc (STS) | sharp peaks |
| P-14 | Does the field evolution discriminate helical edge states from any other spinful state? Benchmark: none (unverified judgement) | ad hoc (B-field STS) | Fig. 3 |
| P-15 | Does each perturbation in the model have the symmetry the text assigns it, and the period the structure has? Benchmark: C-002 | ad hoc (modelling) | Eqs. (1)–(11) |

No core card was dropped. Protection against expectation (randomization, blinding) does not apply to this kind of measurement.

## Part B: Reference triage

Record check by `verify_citations.py` on all 57 entries (DOI lookups).

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [20] Weng 2014 | theoretical basis for QSH phase and gap of HfTe5 | pp. 3, 4, 8 | matches | none | high |
| [24] Xu 2024 | same reconstruction in ZrTe5; contrast with "nearly-flat" gapless edges; decay length | pp. 3, 6, 8 | matches | none | high |
| [54] Chen 2024 | basis of the model's σx⊗τx term | p. 16 | matches | none | high |
| [55] Qin 2025 | form of the periodic SOC potential | p. 17 | matches | none | medium |
| [38] Zhou 2008 | finite-size gap theory | pp. 3, 12 | matches | none | high |
| [8] Brüne 2012 | spin-polarized helical edges | pp. 3, 10 | matches | none | medium |
| [9] Knez 2011 | helical edge modes | pp. 3, 10 | matches | none | medium |
| [10] Stühler 2020 | background (also a zero-bias alternative) | p. 3 | matches | none | medium |
| [42] Liu 2019 | HfTe5 step-edge states | pp. 4, 8 | matches | none | low |

Background, low priority (record matches unless noted): [1]–[7], [11]–[19], [21]–[23], [25]–[37], [39]–[41], [43]–[53], [56], [57]. [49]: the script reports a first-author mismatch ("C. Efferen" cited, "van Efferen" in the record; a surname particle, same work). [53]: the record carries a correction (doi:10.1063/1.123265); it is cited only for the qPlus sensor.

Incomplete citations: none found. The growth method is referred to "Supplemental Materials", not supplied.

Relevant work not cited: Song et al., Nat. Commun. 9, 4071 (2018) [C-005], a Coulomb gap pinned at E_F in a quantum spin Hall candidate measured by STS; a reader would expect it to be discussed as an alternative for a zero-bias suppression.
