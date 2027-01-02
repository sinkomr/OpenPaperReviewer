# Checklist and reference triage

## Part A: Checklist

Techniques: harmonic lock-in transport (items P-19 to P-23); angle-dependent transport on a 12-electrode disc (P-22); model calculation of Berry-curvature multipoles (P-23). Benchmarks for ad hoc items are listed by source: Zhang et al. (ref [42] of the paper, C-001), Li et al. MnBi2Te4 third-order transport (ref [26], C-002), Gao et al. (ref [11], C-003).

Dropped core items: protection against expectation (randomization and blinding do not apply to a single-device transport measurement); image-duplication part of "separate measurements" was kept as P-13.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results available? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY | pp. 5–9 |
| P-3 | Do quantities carry uncertainties? | C-UNCERTAINTY | Figs. 2, 3 |
| P-4 | Are uncertainties carried into derived values? | C-UNCERTAINTY | efficiencies, onsets |
| P-5 | Are instruments and their harmonic floor characterized? | C-UNCERTAINTY | p. 5 |
| P-6 | Is there a condition where the effect should vanish, and does it? | C-CONTROLS | Fig. 3b |
| P-7 | Is each alternative tested by a measurement? | C-CONTROLS | p. 7, Suppl. Note 3 |
| P-8 | Is every processing step described? | C-PROCESSING | all figures |
| P-9 | Do the features survive other processing choices, and is raw data shown? | C-PROCESSING | Figs. 2, 3 |
| P-10 | Is the evidence in proportion for tier-3 claims, with independent lines? | C-EVIDENCE | abstract |
| P-11 | Do conclusions match results? | C-EVIDENCE | abstract, p. 11 |
| P-12 | Same samples and values everywhere; can numbers be recomputed? | C-CONSISTENCY | text, Figs. 2, 3 |
| P-13 | Do figures show what the text says, and are separate panels separate data? | C-CONSISTENCY | Figs. 2–4 |
| P-14 | Is any value beyond established limits? | C-EVIDENCE | Fig. 3 |
| P-15 | Number of independent samples stated? | C-STATISTICS | pp. 8–9 |
| P-16 | Effect sizes with uncertainties? | C-STATISTICS | Fig. 3c |
| P-17 | Are choices of angle, gate and device disclosed? | C-STATISTICS | Figs. 2, 3 |
| P-18 | Does the scatter fit the measurement? | C-STATISTICS | Fig. 2 |
| P-19 | Is each harmonic shown to follow I^N, with phase, frequency independence and a source-harmonic check? | ad hoc (C-002) | Fig. 2a–c |
| P-20 | Is resistive self-heating or electron heating quantified against the harmonic signals? | ad hoc (C-002) | p. 7 |
| P-21 | Does the Hall-type response reverse with magnetic state, as a time-reversal-odd mechanism requires? | ad hoc (C-002, C-003) | p. 11 |
| P-22 | Does the angle dependence have the form the crystal symmetry allows for the proposed tensor? | ad hoc (C-001) | Fig. 2d, p. 10 |
| P-23 | Does the model predict the measured angle, order and gate dependence, with a magnitude? | ad hoc (C-001) | Fig. 4 |

Phase 3 note: the published supplement was obtained during this run (see 00_extraction.md, section 5) and used to answer P-5, P-7, P-15 and P-20.

## Part B: Reference triage

Record checks were run by DOI with verify_citations.py on the reference list (DOIs taken from the published version's reference list). No retraction or correction was reported for any. Titles that the script could not match automatically are MathML or markup artefacts; first author and year agree.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [42] Zhang, PRB 107, 115142 | theoretical basis of the mechanism | pp. 3, 10, 11 | matches | high |
| [26] Li, Nat. Commun. 15, 7779 | comparison: third order in MnBi2Te4 needs a field | pp. 4, 11 | matches | high |
| [10] Wang, Nature 621, 487 | second order in MnBi2Te4 | p. 4 | matches | medium |
| [11] Gao, Science 381, 181 | second order in MnBi2Te4 | p. 4 | matches | medium |
| [49] Wang, APL 124, 153102 | NLHE above TN in Sb-MnBi4Te7 | p. 4 | matches | medium |
| [50] Chen, Nat. Commun. 10, 4469 | Fermi level and topology at x = 0.3 | p. 5 | matches | high |
| [52] Yan, PRB 100, 104409 | A-type order, structure | p. 5 | matches | medium |
| [53]–[55] | TN about 24 K | p. 5 | matches ([54] no DOI) | medium |
| [56]–[58] | support for twofold symmetry from Sb doping | p. 7 | [56], [58] match; [57] no DOI | high |
| [63], [65] | layer-resolved multi-Dirac model | p. 11 | matches | low |
| [68] Yang, PRX 11, 011003 | suppressed top-layer moment | p. 11 | no DOI; found on arXiv | medium |

Background, low priority (records match or no identifier to check): [1]–[9], [12]–[25], [27]–[41], [43]–[48], [51], [59]–[62], [64], [66], [67]. No DOI: [2], [39], [54], [57], [68].

Incomplete or placeholder citations: none seen. Relevant work not cited: none named (the searches run found no earlier experimental report of fifth- or seventh-order Hall voltages).
