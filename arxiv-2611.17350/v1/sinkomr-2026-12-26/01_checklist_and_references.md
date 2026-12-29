# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: (i) TES single-photon pulse spectroscopy with optimal filtering, (ii) TES small-signal characterization (IV, complex impedance, noise) and noise-limited resolution, (iii) phonon-escape resolution modelling. Ad hoc items written for all three.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data, code and supplementary material available? | C-AVAILABILITY | whole paper |
| P-2 | Do ∆E, R and Table I values carry uncertainties, including run-to-run scatter and calibration? | C-UNCERTAINTY | Table I, Figs. 3-6 |
| P-3 | Is there a null or control measurement (zero-photon events), and does it behave as expected? | C-CONTROLS | Figs. 3, 4 |
| P-4 | Are optimal filtering, energy calibration and event selection described well enough to repeat? | C-PROCESSING | Figs. 3-5 |
| P-5 | Is the evidence proportionate to the record and phonon-trapping claims? | C-EVIDENCE | abstract, Secs. III-V |
| P-6 | Do abstract, text, tables, figures and equations agree? | C-CONSISTENCY | whole paper |
| P-7 | How many devices and runs support each comparison between designs? | C-STATISTICS | Table I, Fig. 7 |
| P-8 | Is the baseline (zero-photon) optimal-filter width consistent with the noise-integral resolution and no larger than the photon-peak width? Benchmark: de Visser et al. 2021, which measures R0 from noise records [C-002]. | ad hoc (i) | Figs. 3, 4, Table I |
| P-9 | Does τ_eff from the stated small-signal formula and parameters match the measured decay? Benchmark: the single-block formula the paper takes from Irwin and Hilton (chapter not opened; unverified judgement). | ad hoc (ii) | Eq. A6, Table I |
| P-10 | Does the integral of measured noise over responsivity reproduce ∆E_noise? Benchmark: standard NEP integral as used by Hattori et al. [C-001] and Eq. A7. | ad hoc (ii) | Fig. 2, Table I |
| P-11 | Are the phonon-model inputs (κ, J) sourced for this material and geometry, with units, and is the excess separated from other noise? Benchmark: de Visser et al. 2021 [C-002] separates signal-to-noise from intrinsic terms in quadrature. | ad hoc (iii) | Eq. 1, Fig. 7 |

No core card was dropped.

## Part B: Reference triage

Record lookups were run on all references with a DOI or arXiv identifier supplied to the lookup script (identifiers for references the paper gives without one were added by the review).

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [6] Hattori 2022 | comparison: previous record; excess noise | pp. 1-3, 7 | matches | none found | high |
| [17] de Visser 2021 | theoretical basis; comparison (MKID) | pp. 2, 5, 7 | matches | none found | high |
| [15] Kozorezov 2006 | theoretical basis and source of κ, J | p. 6 | matches | none found | high |
| [16] Swordy 2026 (IEEE TAS) | basis of the hybrid model; bare-Si W result | pp. 2, 6 | not checked (no DOI known) | not checked | high |
| [24] Zobrist 2022 | comparison (MKID) | p. 7 | matches | none found | medium |
| [23] Lita 2005 | support for Tc-stress statement | p. 6 | matches | none found | medium |
| [1] Irwin & Hilton 2005 | theory basis | throughout | not checked (book chapter) | not checked | medium |

Background, low priority (records match where checked): [3], [7], [8], [9], [14], [18], [21], [22], [25], [26], [30], [31]. Not checked (no identifier looked up): [2], [4], [5], [10], [11], [12], [13], [19], [20], [27], [28]. [29] (Szypryt 2024): the DOI the review supplied from memory returned no record; the paper prints no DOI, so this says nothing about the paper's citation.

Incomplete or placeholder citations in the text: none found. Relevant uncited work: none named.
