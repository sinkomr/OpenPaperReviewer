# Phase 1: Checklist and reference triage

## Part A: Checklist

No core card was dropped. No user concerns (standard review).

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data for the main results available in a stated place? | C-AVAILABILITY 1 | p. 8 |
| P-2 | Is the analysis (edge fits, background filter) described well enough to redo? | C-AVAILABILITY 2 | pp. 4, 7 |
| P-3 | Does each resolution, width and rotation carry an uncertainty with a stated origin? | C-UNCERTAINTY 1 | Figs. 2, 4, S4, S6 |
| P-4 | Are calibration uncertainties carried into the widths? | C-UNCERTAINTY 2 | Discussion |
| P-5 | Are the lateral and Kerr-angle calibrations described? | C-UNCERTAINTY 3 | pp. 3, S9 |
| P-6 | Is there a same-conditions no-SIL control for each claimed improvement? | C-CONTROLS 1 | Figs. 2-4, S4, S6 |
| P-7 | Were profiles chosen by a stated rule? | C-CONTROLS 2 | Figs. 4, S4, S6 |
| P-8 | Are ordinary alternatives tested (sampling, noise, different region, gap, magnetic history)? | C-CONTROLS 3 | Figs. 3, 6 |
| P-9 | Is every processing step described with parameters? | C-PROCESSING 1 | p. 7 |
| P-10 | Are unprocessed data shown for headline results? | C-PROCESSING 2 | all images |
| P-11 | Do features survive other processing choices? | C-PROCESSING 3 | Fig. S3 |
| P-12 | Is each tier-3 claim backed by evidence that excludes ordinary explanations? | C-EVIDENCE 1 | abstract, last sentence |
| P-13 | Does more than one measurement support each headline claim? | C-EVIDENCE 2 | resolution |
| P-14 | Is each concluding statement stated no more strongly than its result? | C-EVIDENCE 3 | abstract, Sect. III, V |
| P-15 | Does any value pass an established limit? | C-EVIDENCE 4 | Figs. 2, 4 |
| P-16 | Are samples and values the same everywhere? | C-CONSISTENCY 1 | 180/185, 360/359, 200 |
| P-17 | Can derived numbers be recomputed? | C-CONSISTENCY 2 | fits, ratios, deviations |
| P-18 | Do figures show what the text says? | C-CONSISTENCY 3 | Figs. 2, 3, 6, S9 |
| P-19 | Do separate measurements show separate data? | C-CONSISTENCY 4 | Figs. 3, 5, S3 |
| P-20 | Is the number of independent profiles or images stated? | C-STATISTICS 1 | Figs. 2, 4, S4-S6 |
| P-21 | Are conclusions based on effect sizes with uncertainties? | C-STATISTICS 2 | S6 |
| P-22 | Are choices of representative data disclosed? | C-STATISTICS 3 | Figs. 3, 4 |
| P-23 | Is the scatter in keeping with the stated uncertainties? | C-STATISTICS 4 | Figs. 2d, 4c, S4c |
| P-24 | Is resolution given by a two-point or MTF measure, or an edge response along more than one direction relative to the polarization? | ad hoc (SIL): review's optics reasoning; a linearly polarized high-NA spot is elongated | Figs. 2, 4 |
| P-25 | Is the SIL-sample gap measured or bounded, given that NA above 1 couples evanescently? | ad hoc (SIL): Keatley et al., near-field TRSKM paper, introduction, C-004 | Sect. II A, S10 |
| P-26 | Is the MOKE resolution compared with the best conventional (immersion) Kerr microscopy? | ad hoc (Kerr microscopy): McCord 2015, C-001 | abstract, Sect. V |

Techniques that matter: solid-immersion microscopy and Kerr microscopy; ad hoc items P-24 to P-26 cover both.

## Part B: Reference triage

The paper prints no DOIs. Each record was looked up by a DOI supplied by the reviewer and checked with `verify_citations.py`; a failed lookup from a wrong guess says nothing about the paper.

| Ref | Role; where cited | Record | Notices | Priority |
|---|---|---|---|---|
| 4 McCord 2015 | MOKE background; p. 1. Bears on the "beyond conventional" claim | matches | none found | high (added by the review) |
| 15 Mansfield & Kino 1990 | basis of SIL method and twofold comparison; pp. 1, 3 | matches | none found | high |
| 16 Terris et al. 1994 | SIL data storage; super-hemisphere scaling; pp. 2, 7 | matches | none found | high |
| 20 Stotz & Freeman 1997 | prior SIL magneto-optic microscopy; polarization compatibility; p. 2 | matches | none found | high |
| 25 Lim et al. 2011 | SIL compatible with polarized light; p. 2 | matches | none found | medium |
| 23 Saleh & Teich | Eq. 1; p. 2 | not checked (book, no DOI) | - | medium |
| 24 Siegman 1993 | M²; p. 2 | matches | none found | medium |

Background, low priority: 1-3, 5-14, 17-19, 21, 22, 26-48, 50, 49 (patent, not checked). Notices found: ref 30 (erratum, doi:10.1038/nnano.2017.165) and ref 32 (correction, doi:10.1063/1.3251780); neither carries a claim of this paper's argument.

Record lookups: refs 1-7, 10-13, 15-21, 24-30, 32-40, 43-48 and 50 matched at the first DOI supplied; 8, 9, 14, 22 (doi:10.1038/s41467-025-58065-1) and 31 (doi:10.1038/s41467-021-24114-8) matched after the reviewer's guessed DOI was corrected. Refs 41 and 42 were not record-checked by DOI. Ref 41's title, venue and pages appear in a Crossref title search (doi:10.1109/TMAG.1986.1064482).

- **Placeholder citations.** None found.
- **Uncited relevant work.** P. S. Keatley et al., "A platform for time-resolved scanning Kerr microscopy in the near-field", arXiv:1707.09412, a research paper whose introduction surveys near-field Kerr microscopy and reports the earlier ~200 nm result of ref 20 [C-004].
