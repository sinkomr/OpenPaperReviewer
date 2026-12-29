# Phase 1: Checklist and reference triage

## A. Checklist
| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data available and their location stated? | C-AVAILABILITY 1 | data statement |
| P-2 | Is code or analysis detail enough to rewrite it? | C-AVAILABILITY 2 | fitting, model |
| P-3 | Same samples and values everywhere? | C-CONSISTENCY 1 | all |
| P-4 | Can quoted numbers be recomputed? | C-CONSISTENCY 2 | fluence, Table S1 |
| P-5 | Do figures show what the text says? | C-CONSISTENCY 3 | Figs. 2-4, S3 |
| P-6 | Do separate measurements show separate data? | C-CONSISTENCY 4 | spectra, STEM |
| P-7 | Is there a comparison where the effect should be absent? | C-CONTROLS 1 | OES, films |
| P-8 | Protection against expectation? | C-CONTROLS 2 | peak choice, films |
| P-9 | Ordinary alternatives tested by measurement? | C-CONTROLS 3 | all headlines |
| P-10 | Evidence proportionate (tier 3)? | C-EVIDENCE 1 | none is tier 3 |
| P-11 | Independent lines of evidence per headline? | C-EVIDENCE 2 | composition |
| P-12 | Conclusions matched to results? | C-EVIDENCE 3 | abstract, conclusion |
| P-13 | Values beyond established limits? | C-EVIDENCE 4 | resolution, I002/I001 |
| P-14 | Processing steps described? | C-PROCESSING 1 | OES, EELS, XRD |
| P-15 | Unprocessed data shown? | C-PROCESSING 2 | OES, EELS |
| P-16 | Robust to processing choices? | C-PROCESSING 3 | line choice, background |
| P-17 | Sample size and unit of replication? | C-STATISTICS 1 | all |
| P-18 | Effect sizes with uncertainties? | C-STATISTICS 2 | Figs. 2e, 3 |
| P-19 | Analysis choices disclosed? | C-STATISTICS 3 | representative spectra |
| P-20 | Scatter fits the measurement? | C-STATISTICS 4 | Fig. 2e |
| P-21 | Uncertainty stated? | C-UNCERTAINTY 1 | all quantities |
| P-22 | Uncertainty propagated? | C-UNCERTAINTY 2 | composition inference |
| P-23 | Calibration described? | C-UNCERTAINTY 3 | spectrometer, XRD, EELS |
| P-24 | OES: are the lines identified and unblended at the instrument's real resolution? | ad hoc, OES (Simon et al., arXiv:1303.5233) | Figs. 2, S1 |
| P-25 | OES: is excitation temperature measured or cancelled before a line ratio is read as a number ratio? | ad hoc, OES (Harilal et al.) | Fig. 2e |
| P-26 | PLD films: is composition measured directly (RBS, ICP, EDS, XPS with standards)? | ad hoc, PLD (Wicklein et al.) | films |
| P-27 | SrCuO2: are oxygen content and thickness controlled before c and transport are read as Sr content? | ad hoc, cuprate films (Hadjimichael et al.; Kuiper et al.) | Figs. 3, 4 |
| P-28 | Plume model: are free parameters fixed independently and is the outcome robust to them? | ad hoc, plume modelling (Packwood et al.) | Fig. 5, S4 |

Techniques listed: OES, PLD, XRD, STEM-EELS, XAS, transport, plume model. Ad hoc items written for OES, PLD composition, cuprate films, plume model. No core card was dropped.

## B. Reference triage
Record check: the 52 references were run through `verify_citations.py`. All DOIs that could be parsed matched their records (title compared by hand for [48] and [50], which carry markup). [44] (NIST database DOI) is not in the registry the script queries. Entries the text extraction had merged ([11], [12], [23], [24], [52]) were re-entered and checked through the open-copy lookup. Notice found: [43] carries a correction record.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [6] Norton 1993 | sole support for the XRD-to-Sr-content mapping and transport reading | 2.3, 2.4, Methods | matches | high |
| [34] Packwood 2013 | basis of the model | 2.2, 2.5, S4 | matches | high |
| [31] Wicklein 2012 | heavier-Sr spreading | 2.2 | matches | high |
| [29] Droubay 2010 | spot shape and species distribution | 2.2, S4 | matches | high |
| [21] Ojeda-G-P 2018 | same | 2.1, 2.2 | matches | medium |
| [25] Tyunina 2000 | spot size and shape | 2.1 | matches | medium |
| [42] Hadjimichael 2022 | SrCuO2 structure, sensitivity | 1, 2.3, 2.4 | matches | high |
| [48] Zhong 2018 | c-axis and Sr deficiency | 2.3 | matches | high |
| [43] Harilal 2022 | what OES ratios mean | 2.1, 2.2 | matches; correction recorded | high |
| [44] NIST ASD | line identification | 2.2, Methods | not found (dataset DOI) | high |
| [39] Harris 2024 | autonomous PLD | 1 | matches | medium |
| [50-52] | EELS assignments | 2.4 | matches | medium |

Background, low priority: [1]-[5], [7]-[20], [22]-[24], [26]-[28], [30], [32], [33], [35]-[38], [40], [41], [45]-[47], [49].

Incomplete or placeholder citations: none found. Uncited work a reader would expect: Simon et al. (arXiv:1303.5233), which tabulates Sr I lines in the same wavelength window used here for Cu.
