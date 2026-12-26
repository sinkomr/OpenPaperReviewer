# Checklist and reference triage

## Part A: Checklist

Core cards (all apply): C-AVAILABILITY, C-UNCERTAINTY, C-CONTROLS, C-PROCESSING, C-EVIDENCE, C-CONSISTENCY, C-STATISTICS. Techniques: multidimensional THz spectroscopy (ad hoc items written), THz time-domain reflectivity (one item), Gaussian time-dependent Ginzburg-Landau theory (none).

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Do peak positions, widths and channel amplitudes carry uncertainties from repeated scans? | C-UNCERTAINTY, C-STATISTICS | Figs. 3, 4 |
| P-2 | Is a resonant or fluctuation response separated from features that follow the pulse spectrum, for example by changing the drive? | ad hoc; benchmark [17], [29] | Figs. 3-5 |
| P-3 | Are lineshape decompositions documented and compared with simpler models? | C-PROCESSING | Fig. 4 |
| P-4 | Is the noise floor defined, with error bars on points near it? | C-UNCERTAINTY, ad hoc; benchmark [29] (artefact control) | Fig. 5 |
| P-5 | Are linear optical properties, fields and model inputs measured or stated for this crystal? | ad hoc; benchmark [39], [31] | Figs. 1, 5; Methods |
| P-6 | Are theory and literature statements within the conditions of their sources? | C-EVIDENCE | pp. 2, 7, 8 |
| P-7 | Is third-order (perturbative) scaling with field shown? | ad hoc; benchmark [39] | Methods |
| P-8 | Do composition, temperatures and numbers agree throughout? | C-CONSISTENCY | whole paper |
| P-9 | Are data, code and supplementary material available? | C-AVAILABILITY | whole paper |
| P-10 | Are controls shown where the effect should be absent (high temperature, known sample)? | C-CONTROLS | Fig. 5c |
| P-11 | Are tier-3 claims supported by more than one independent line of evidence? | C-EVIDENCE | abstract |
| P-12 | Are analysis choices (integration regions, selected temperatures and maps) disclosed? | C-STATISTICS, C-PROCESSING | Figs. 3-5 |

## Part B: Reference triage

Record checks were run with verify_citations.py and, for misses, a Crossref or OpenAlex title search. No correction or retraction notice was reported.

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| [17] | theoretical basis of the mechanism | p. 4, 6 | matches (surname form "Gómez Salvador") | high |
| [21] | method basis; same compound | p. 4 | matches doi:10.1038/s41567-024-02643-5 | high |
| [31] | source of the mean-field law | p. 8 | matches doi:10.1016/0921-4534(95)00198-0 | high |
| [30] | comparison | p. 7 | matches | medium |
| [39] | field threshold | p. 10 | matches | medium |
| [29] | reading of non-resonant lineshape | p. 6 | matches doi:10.1364/OE.529152 | medium |
| [7], [8], [16] | background on fluctuations and in-plane nonlinearity | pp. 2, 3 | [7], [8] match; [16] matches (v2 dated 2026) | medium |
| [13] | JPR and ns; reflectivity reference | pp. 2, 3 | matches; pages absent from the list entry | medium |

Background, low priority: [1]-[6], [9]-[12], [14], [15], [18]-[20], [22]-[28], [32]-[39 except those above]. Records matched by DOI or title search; [34], [35], [38] not checked (no identifier at hand).

Incomplete citations: several entries lack page or article numbers ([5], [6], [13], [15]); no placeholders in the text.

Uncited work a reader would expect: none named.
