# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: RHEED spot-intensity thermometry of a surface transition; Debye–Waller analysis; Debye-model thermodynamics. Ad hoc items are written for the last two. Their benchmarks could not be opened in this run, except where noted, so they are unverified judgement (textbook physics checked by calculation).

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and analysis inputs available? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY, C-PROCESSING | p.3 Debye analysis |
| P-3 | Does each quantity carry an uncertainty with its origin? | C-UNCERTAINTY | ΘD, Tc, ΔE0 |
| P-4 | Are model and systematic uncertainties propagated? | C-UNCERTAINTY | ΔE0 |
| P-5 | Is temperature calibration described? | C-UNCERTAINTY | p.2 |
| P-6 | Is there a control for drift, adsorption and beam effects? | C-CONTROLS | Fig. 2 |
| P-7 | Are alternatives tested by measurement? | C-CONTROLS | adsorption, spot choice |
| P-8 | Are spot selection and weighting disclosed? | C-PROCESSING, C-STATISTICS | p.3 |
| P-9 | Do results survive other processing choices (fit window, branch)? | C-PROCESSING | Fig. 2 |
| P-10 | Do conclusions match results in strength? | C-EVIDENCE | abstract, conclusion |
| P-11 | Is there an independent line of evidence for ΔE0? | C-EVIDENCE | p.4–5 |
| P-12 | Do values compare sensibly with established values, and is the difference discussed? | C-EVIDENCE | ΔE0 vs DFT, ΘD vs [39] |
| P-13 | Is each value the same everywhere, and recomputable? | C-CONSISTENCY | all |
| P-14 | Do figures show what the text says? | C-CONSISTENCY | Figs. 2, 3 |
| P-15 | How many independent preparations and cycles? | C-STATISTICS | Fig. 2 |
| P-16 | Is the Debye–Waller fit free of multiple-scattering and anisotropy effects (spot-to-spot and branch-to-branch spread)? | ad hoc; benchmark: standard diffraction texts [38], unverified | p.3 |
| P-17 | Is the same dimensionality used to extract ΘD and to use it? | ad hoc; benchmark: [38], [42], unverified | Eqs. 4, 5 |
| P-18 | Are the number of atoms and modes per cell stated and justified? | ad hoc; unverified judgement | Eq. 5 |
| P-19 | Is the zero-point difference quantified before comparing with static DFT? | ad hoc; unverified judgement | p.4 |

Panels presented as separate measurements (Fig. 2b and 2c) show different data (different spots and shapes). No core card was dropped; the blinding part of C-CONTROLS does not apply.

## Part B: Reference triage

Record checks used `verify_citations.py` with the DOIs and arXiv id linked in the PDF.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 14 | source of DFT ΔE_PES and Eb; Fig. 1 | p.1–2, 4 | matches | none | high |
| 28 | theoretical basis (entropy stabilises HT) | p.2, 3 | matches | none | high |
| 39 | comparison for both ΘD | p.3 | matches | none | high |
| 23 | hysteresis rate-independence, first order | p.2 | matches | none | medium |
| 24 | hysteresis rate-independence | p.2 | matches | none | medium |
| 42 | basis of 2D Debye model | p.4 | matches | none | medium |
| 38 | Debye–Waller formula | p.3 | not checked (book) | not checked | medium |
| 43 | domain-wall formation energy | p.4 | matches (re-run in Phase 7 with the full reference text; arXiv v1 is dated 1 Dec 2020) | none | medium |
| 40, 41 | phonon blue shift | p.3 | matches | none | medium |
| 15, 16 | novelty comparison | p.1–2 | matches | none | medium |
| 17, 27, 29, 30 | range of gap values | p.2 | matches | none | low |

Background, low priority: [1]–[13], [18]–[22], [25], [26], [31]–[37]. All with a DOI linked in the PDF match; [7] has a published erratum (doi:10.1038/nmat2077); [8], [10] and [13] have no DOI or arXiv identifier and were not checked.

Incomplete or placeholder citations: none found.

Relevant work not cited: Kim and Cho, "Driving Force of Phase Transition in Indium Nanowires on Si(111)", arXiv:1303.1001 (opened). It reports that the static 8×2–4×1 energy difference changes sign with the functional, which bears on the comparison with a single DFT value. Ref. [20], by the same group, is cited only for the gap.
