# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques that matter to the headline: finite-temperature scaling of gate-tuned transitions; millikelvin lock-in transport; weak-(anti)localization fitting. Ad hoc items are written for all three. No user concerns.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data or code available, and is the analysis described well enough to repeat? | C-AVAILABILITY | whole paper |
| P-2 | Do α and ρ_C carry uncertainties that include the choice of crossing point, T range and geometry? | C-UNCERTAINTY | Figs. 3, S2–S4 |
| P-3 | Is the two-terminal sheet-resistivity conversion calibrated in the regime where it is used? | C-UNCERTAINTY | Eq. (S1) |
| P-4 | Is there a control showing that the excitation does not shift ρ in each regime where it is used? | C-CONTROLS | Fig. S1(c) |
| P-5 | Are ordinary alternatives (heating, electron-temperature saturation, parallel metallic conduction) tested by measurement? | C-CONTROLS | Secs. on scaling |
| P-6 | Are smoothing, offset corrections and fit windows stated and harmless? | C-PROCESSING | Figs. 4, S2–S4 |
| P-7 | Do the conclusions in the abstract match specific results, no more strongly? | C-EVIDENCE | abstract, summary |
| P-8 | Do α and ρ_C agree between text, figures and both devices? | C-CONSISTENCY | Figs. 3, S4 |
| P-9 | How many devices and points carry each trend, and is the spread compatible with the errors? | C-STATISTICS | Figs. 3, S4 |
| P-10 | Do the isotherm slopes follow one power law over a stated range, and does the collapse cover that range? | ad hoc (Sondhi et al., RMP 69, 315, 1997: finite-temperature scaling) | Figs. S2, S3, 3 |
| P-11 | Does ρ(T) saturate at low T (anomalous metal or poor thermalization) in the range used for scaling? | ad hoc (Sasmal et al., PRL 135, 156301, 2025) | Figs. S2(a), S3(a) |
| P-12 | Are the universality-class reference exponents the right ones for a zero-field SIT, with z established? | ad hoc (Lee, Wang, Kivelson, PRL 70, 4130, 1993; Slevin and Ohtsuki, PRB 80, 041304, 2009) | Fig. 3 |
| P-13 | Is the single-wire interference formula valid for a network whose cell is smaller than l_φ? | ad hoc (Texier, Delplace, Montambaux, arXiv:0907.3133) | Fig. 4, Eq. (S3) |

Dropped: none of the core cards.

P-10: its benchmark (Sondhi et al.) was opened in Phase 7 as arXiv:cond-mat/9609279v1 (citations table, C-009).

## Part B: Reference triage

Record checks: all 49 entries with a DOI or arXiv identifier (refs 1–40, 42–50; ref 41 is the Supplemental Material) were looked up with `verify_citations.py` on 2026-12-26 and match; no correction or retraction was reported.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 3 Fisher, Grinstein, Girvin 1990 | theoretical basis of self-dual ρ_C | intro, p. 4 | matches | high |
| 4 Cha et al. 1991 | support for "disorder enhances ρ_C" | p. 4, intro | matches | high |
| 5 Wallin et al. 1994 | deviations from ρ_Q | intro | matches | medium |
| 6 Swanson et al. 2014 | deviations from ρ_Q | intro | matches | low |
| 22 Steiner et al. 2008 | disorder and ρ_C; SMT analogy | intro, p. 4 | matches | high |
| 23 Breznay et al. 2017 | weak disorder behaviour | intro | matches | medium |
| 33 Bøttcher et al. 2018 | prior gated arrays | intro | matches | medium |
| 34 Sasmal et al. 2025 | two-terminal validation, mean free path, platform | p. 4, p. 7, p. 10 | matches | high |
| 42 Sondhi et al. 1997; 43 Marković 1999; 13 Fisher 1990 | scaling form | p. 3 | matches | medium |
| 44 den Nijs 1979 | classical percolation exponent | p. 3 | matches | medium |
| 45 Lee et al. 1993; 46 Dubi et al. 2005 | quantum percolation exponent | p. 3 | matches | high |
| 47 Spivak et al. 2008; 48 Gupta et al. 2024 | SMT in conducting systems | p. 4 | matches | medium |
| 49 Hansen et al. 2005 | interference model | p. 4, p. 9 | matches | medium |
| 50 Witt et al. 2023 | spin-orbit splitting vs density | p. 4 | matches | medium |
| 39 Cheah 2023; 40 Zhang 2023 | mobility nonmonotonicity | p. 3–4 | matches (40: title contains markup, compared by hand) | medium |
| 1, 2, 7–12, 14–21, 24–32, 35–38 | background | intro, methods | match | low |

Incomplete or placeholder citations: none found.

Relevant work not cited: K. Slevin and T. Ohtsuki, PRB 80, 041304 (2009), arXiv:0905.1163 (numerical ν for the quantum Hall network model, relevant to the "quantum-percolation estimate").
