# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques that matter to the headline: TDTR, SIMS, Raman. Ad hoc items were written for all three. No core card was dropped.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data behind the main results available? | C-AVAILABILITY | Data statement |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY | pp. 8–9 |
| P-3 | Are samples, values and units consistent everywhere? | C-CONSISTENCY | all |
| P-4 | Do derived numbers recompute? | C-CONSISTENCY | Eq. (1), ppm values |
| P-5 | Do figures show what the text says, with units and labels? | C-CONSISTENCY | Figs. 1–4 |
| P-6 | Do separate measurements show separate data? | C-CONSISTENCY | Figs. 1a, 2b, 3 |
| P-7 | Is there a control or reference comparison? | C-CONTROLS | TDTR |
| P-8 | Protection against expectation? | C-CONTROLS | fitting |
| P-9 | Are alternatives to the headline interpretation tested? | C-CONTROLS | p. 11 |
| P-10 | Is every processing step described, with robustness? | C-PROCESSING | TDTR fits, Raman fits |
| P-11 | Is evidence proportionate to the claim? | C-EVIDENCE | deficit, vacancies, priority |
| P-12 | Independent lines of evidence per headline claim? | C-EVIDENCE | κ, 13C |
| P-13 | Do conclusions match results? | C-EVIDENCE | Abstract, Summary |
| P-14 | Do values exceed established limits or best values? | C-EVIDENCE | κ, 13C |
| P-15 | Number of independent samples and positions stated? | C-STATISTICS | TDTR |
| P-16 | Is the scatter consistent with the quoted bars? | C-STATISTICS | Fig. 3b |
| P-17 | Uncertainty stated, propagated, calibration described? | C-UNCERTAINTY | κ, 13C, Raman |
| P-18 | TDTR: is an uncertainty budget given including transducer heat capacity and thickness and spot size? Benchmark: Jiang, Qian, Yang, tutorial, arXiv:1807.01258 | ad hoc (TDTR) | p. 9 |
| P-19 | TDTR: are sensitivities and parameter correlation (κ, TBC, Al thickness) shown? Benchmark: same tutorial | ad hoc (TDTR) | Fig. 3 |
| P-20 | TDTR: are spot-size and frequency conditions shown to be diffusive and layer-limited? Benchmark: Wilson and Cahill, APL 2015 | ad hoc (TDTR) | pp. 8–9 |
| P-21 | SIMS: is the isotope ratio referenced to a standard of known abundance, with detection limit and uncertainty? Benchmark: Yamamoto et al., arXiv:2604.07439 | ad hoc (SIMS) | Figs. 1a, 2b |
| P-22 | Raman: is the peak position calibrated and the linewidth compared with instrument resolution and literature values? Benchmark: Behr et al., APL 1993 (literature linewidths; unverified judgement for the calibration part) | ad hoc (Raman) | Figs. 1b, 2a |

## Part B: Reference triage

Records were checked by DOI or title lookup in this run (verify_citations.py and Crossref/OpenAlex). Title-search mismatches were resolved by direct DOI lookup. No retraction or correction notice was reported for the records checked.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 29 Burgemeister & Ammerlaan 1980 | basis of vacancy argument | p. 11 | matches | high |
| 28 Katcho et al. 2014 | basis of vacancy argument | p. 11 | matches | high |
| 6 Zhou et al. 2024 | source of ~3500; >3000 | pp. 3, 11 | matches | high |
| 27 Inyushkin et al. 2025 | source of ~3500, Callaway | pp. 10–11 | matches | high |
| 14 Anthony et al. 1990 | comparison data; >3000 | pp. 3, 10 | matches (checked by DOI) | medium |
| 13 Wei et al. 1993 | comparison data | pp. 3, 10 | matches | medium |
| 26 Inyushkin et al. 2018 | comparison data | p. 10 | matches | medium |
| 17 Behr et al. 1993 | Raman shift; cited for TDTR model | pp. 5, 8 | matches | medium |
| 21 Wilson & Cahill 2015 | quasi-ballistic attribution | p. 8 | matches | medium |
| 22 Wilson & Cahill 2014 | quasi-ballistic attribution | p. 8 | matches | medium |
| 11, 15, 16, 24, 25 | comparison data | pp. 3, 10 | matches | medium |

Background, low priority (records match by DOI or title, none with a notice seen): 1, 2, 3, 4, 5, 7, 8, 9, 10, 12, 18, 19, 20, 23.

Incomplete citations: in the reference list, entry 27 is run on from entry 26 (formatting). No placeholder citations.

Relevant work not cited: N. K. Ravichandran and D. Broido, unified first-principles theory with four-phonon scattering (OSTI 1540951), which computes κ of isotopically purified diamond near room temperature (Fig. 6c there); a reader would expect it where the paper states what theory predicts.
