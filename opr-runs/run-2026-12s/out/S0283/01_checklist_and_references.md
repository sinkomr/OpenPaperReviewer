# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques that matter: (i) driven acoustic-lattice spectroscopy with phase-sensitive detection; (ii) finite-element and tight-binding modelling of the lattice. Ad hoc items are written for both. None of the core cards is dropped whole.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data behind the main results available? | C-AVAILABILITY | whole paper |
| P-2 | Is code or analysis detail enough to redo the results, and is referenced supplementary material present? | C-AVAILABILITY | pp. 1, 6 |
| P-3 | Do headline quantities carry uncertainties? | C-UNCERTAINTY | f, Δ, mode frequencies |
| P-4 | Are uncertainties and model assumptions carried into derived quantities? | C-UNCERTAINTY | Δmeas, gap position |
| P-5 | Is calibration of source, microphone and frequency response described? | C-UNCERTAINTY | Methods |
| P-6 | Is there a control where the effect should be absent? | C-CONTROLS | SSH chain 1; trivial corner; 3.9 kHz |
| P-7 | Were expectation-driven choices guarded against (selected frequencies, positions)? | C-CONTROLS | Figs. 2, 4, 5 |
| P-8 | Are ordinary alternatives tested by measurement? | C-CONTROLS | localization, corner peak |
| P-9 | Is every processing step described? | C-PROCESSING | Figs. 4d, 5e |
| P-10 | Are unprocessed data shown or available? | C-PROCESSING | Figs. 4, 5 |
| P-11 | Do features survive reasonable processing choices? | C-PROCESSING | Fig. 4d, Fig. 5e averaging |
| P-12 | Does the evidence for the priority claim match its size? | C-EVIDENCE | abstract |
| P-13 | Is there more than one independent line of evidence per headline claim? | C-EVIDENCE | all |
| P-14 | Do abstract and conclusion stay within the results? | C-EVIDENCE | abstract, p. 4 |
| P-15 | Does any value exceed an established limit? | C-EVIDENCE | all |
| P-16 | Same samples and values everywhere? | C-CONSISTENCY | 72/83 Hz, 5.780/5.782, colour scales |
| P-17 | Can derived numbers be recomputed? | C-CONSISTENCY | gap, mode frequencies |
| P-18 | Do figures show what the text says? | C-CONSISTENCY | Figs. 2e, 4c, 4d, 5 |
| P-19 | Do separate panels show separate data? | C-CONSISTENCY | Figs. 2, 4, 5 |
| P-20 | Number of independent samples and repeats stated? | C-STATISTICS | all |
| P-21 | Are effect sizes reported? | C-STATISTICS | localization contrast, edge contrast |
| P-22 | Are analysis choices (frequencies shown, averaging sets) disclosed? | C-STATISTICS | Figs. 2, 5e |
| P-23 | Is the scatter consistent with the measurement? | C-STATISTICS | Figs. 2, 4 |
| P-24 | Is the resonance linewidth smaller than the gap used to call a band or mode isolated? | ad hoc (driven spectroscopy); benchmark C-005 (spectra of individual cavities shown) and elementary resonance response | Fig. 4d, 5e |
| P-25 | Is the response at the source cavity recorded or accounted for? | ad hoc (driven spectroscopy); unverified judgement | Figs. 4c, 5 |
| P-26 | Is a driven-response simulation, not only an eigenmode one, compared with the maps? | ad hoc (modelling); benchmark C-005, which drives the simulated lattice with a point source | Figs. 4c, 5 |
| P-27 | Are simulation-experiment overlays shown without rescaling, or is the rescaling stated? | ad hoc (modelling); unverified judgement | Fig. 4d |

## Part B: Reference triage

Record checks by `verify_citations.py` on DOI or arXiv identifiers. Identifiers were supplied by the reviewer; all resolved to the cited works (reference 15 by DOI resolution to the publisher page, its registry lookup having been rate-limited). Reference 2 carries a published correction (doi:10.1038/s41586-020-2305-x); no claim here depends on the corrected content as far as the review can tell.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [24] | basis of the extended-kagome design and method | pp. 2-3 | matches | high |
| [15] | support for "handful have experimental support" and for the description of prior method | p. 2 | resolves | high |
| [16] | same | p. 2 | matches | high |
| [2] | OAI definition | p. 1 | matches, correction | medium |
| [9] | filling anomaly | p. 2 | matches | medium |
| [10] | count of predicted OAIs | p. 2 | matches | medium |
| [3] | quantum geometry of obstructed bands | pp. 1, 4 | matches | medium |
| [5] | filling anomaly and quantum geometry | pp. 1-2 | matches | medium |

Background, low priority, records match: [1], [4], [6], [7], [8], [11], [12], [13], [14] (web database, not checked), [17]-[23], [25]-[27].

Incomplete citations: "(see supplementary information)" with no supplement. Reference 14 is a database homepage without an access date.

Relevant uncited work: none named (no source was verified that the paper should have cited).
