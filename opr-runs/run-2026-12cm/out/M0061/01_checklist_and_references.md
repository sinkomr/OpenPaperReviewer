# Checklist and reference triage

## Part A: Checklist

Techniques: STM topography; STS (dI/dV); STM-induced electroluminescence (spectra and APD maps); far-field PL; tight-binding/BSE modelling. Ad hoc items are written for STS, STM-EL and the near-field model.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are the data and code available? | C-AVAILABILITY | p. 20 |
| P-2 | Do headline and derived values carry uncertainties and calibration? | C-UNCERTAINTY | Figs. 1–4 |
| P-3 | Is there a control in which the emission should be absent or present, and are alternatives measured? | C-CONTROLS | Fig. 2 |
| P-4 | Are background subtraction, smoothing and map colour scaling described? | C-PROCESSING | Figs. 1–4 |
| P-5 | Does the evidence match the generality of each conclusion, with independent lines? | C-EVIDENCE | abstract, conclusion |
| P-6 | Do text, figures and methods agree, and do separate panels show different data? | C-CONSISTENCY | all |
| P-7 | How many regions, nanobubbles, tips and samples, and how were examples chosen? | C-STATISTICS | Figs. 1–4 |
| P-8 | STS: are band edges extracted by a stated procedure, with states of large in-plane momentum considered? | ad hoc (Ugeda et al. 2014, ref. 39; Zhang et al. 2015, ref. 43) | Figs. 3, 4 |
| P-9 | STM-EL: is the excitonic origin separated from tip-plasmon and junction effects (bias onset, polarity, plasmon spectrum, same-tip comparison)? | ad hoc (López et al. 2023, ref. 23) | Figs. 1, 2, 4 |
| P-10 | STM-EL: is a null region measured with a tip verified to be plasmonically active before and after? | ad hoc (unverified judgement) | Fig. 2e |
| P-11 | Model: are fitted inputs separated from predictions, and is sensitivity to them shown? | ad hoc (unverified judgement) | p. 19 |

No core card was dropped.

## Part B: Reference triage

Records were looked up with scripts/verify_citations.py and Crossref. Notices: refs. 1 and 4 each carry a published correction (background citations; no claim leans on the corrected content). Ref. 31 differs only in the accent in the first author's name.

| Ref. | Role | Claims | Record | Priority |
|---|---|---|---|---|
| 44 Wilson 2017 | benchmark for binding energy; model band offsets | C-09, C-10 | matches | high |
| 42 Nieken 2022 | comparison for flat-region gap | C-03 | matches | high |
| 38 Yu 2018 | basis for spin-flip assignment | D-06 | matches | high |
| 43 Zhang 2015 | Γ-state weighting in STS | D-07, E-04 | matches | high |
| 23 López 2023 | STM-EL method, band-edge procedure | C-01, E-04 | matches | high |
| 39 Ugeda 2014 | band-edge procedure | C-01, C-07 | matches | medium |
| 2 Seyler 2019 | sharp moiré PL lines | B-02 | matches | medium |
| 28 Rivera 2015 | interlayer PL assignment | B-01 | matches | medium |
| 29 Binder 2019 | electrical versus optical pathways | B-04 | matches | low |
| 37 Shabani 2022 | strain in nanobubbles | E-02 | matches | low |
| 34 Lorchat 2020 | substrate transfer quenching | E-02 | matches | low |

Background, low priority, record matches: 1, 3–13, 15–22, 25–27, 30–33, 35, 36, 40, 41, 45, 46, 49–51. Not checked (no identifier found in this run): 14, 24, 47, 48.

Incomplete citations: none in the reference list; the text has unresolved "??" cross-references to figures and supplementary sections.

Relevant uncited work: none named.
