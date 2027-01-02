# Phase 1: Checklist and reference triage

## Part A: Checklist

Dropped: C-STATISTICS item 2 (effect sizes against thresholds; the paper runs no significance tests). Techniques with ad hoc items: UHV graphitization of SiC, cross-sectional STEM stacking identification, ARPES, STM/STS. SEM, AFM, LEED, Raman and tight binding get none.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data behind Figs. 1–4 available? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY | EDC, FFT, simulation, tight binding |
| P-3 | Do headline numbers carry uncertainties? | C-UNCERTAINTY | layer number, E_CNP, 13.4 meV |
| P-4 | Are uncertainties carried into derived values? | C-UNCERTAINTY | Fig. 3g |
| P-5 | Are temperature, length and energy calibrations described? | C-UNCERTAINTY | growth, STM, ARPES |
| P-6 | Is there a control where the effect should be absent? | C-CONTROLS | on-axis substrate; Bernal comparison |
| P-7 | Was anything done against expectation bias? | C-CONTROLS | stacking and thickness readings |
| P-8 | Is each ordinary alternative tested by measurement? | C-CONTROLS | stacking, near-E_F weight, Kekulé |
| P-9 | Is each processing step described? | C-PROCESSING | STEM, FFT, STM, ARPES |
| P-10 | Are raw data shown for headline results? | C-PROCESSING | Figs. 2–4 |
| P-11 | Do features survive other processing choices? | C-PROCESSING | FFT spots |
| P-12 | Is the evidence proportionate for tier-3 claims? | C-EVIDENCE | thickness, ABC, correlation |
| P-13 | Does more than one technique support each headline? | C-EVIDENCE | all |
| P-14 | Are conclusions stated no more strongly than results? | C-EVIDENCE | abstract, conclusion |
| P-15 | Does any value exceed established benchmarks? | C-EVIDENCE | layers against temperature |
| P-16 | Same samples in every list? | C-CONSISTENCY | Figs. 2, 3 |
| P-17 | Do quoted numbers recompute? | C-CONSISTENCY | step height, lattice, 13.4 meV |
| P-18 | Do figures show what the text says? | C-CONSISTENCY | Figs. 2a, 2b, 4 |
| P-19 | Do separate panels hold separate data? | C-CONSISTENCY | images and maps |
| P-20 | Is the number of independent samples stated? | C-STATISTICS | all |
| P-21 | Is the choice of "representative" data disclosed? | C-STATISTICS | Figs. 2, 4b |
| P-22 | Is the scatter in keeping with the measurement? | C-STATISTICS | Figs. 2h, 3g |
| P-23 | Is the projected layer shift measured and compared with ABC and with Bernal? Benchmark: Norimatsu and Kusunoki used HRTEM stacking analysis on SiC [C-005]. Comparison with Bernal is a matter of logic. | ad hoc, STEM | Fig. 2a |
| P-24 | Are experimental FFT spots above noise and compared with simulations of both stackings? No outside benchmark: unverified judgement. | ad hoc, STEM | Fig. 2b,g |
| P-25 | Are growth temperatures calibrated and consistent with known UHV graphitization windows? Benchmark: [C-001]. | ad hoc, growth | Fig. 2h |
| P-26 | Is thickness mapped over an area, not one location? Benchmark: coexisting thicknesses shown by area-resolved microscopy [C-002]. | ad hoc, growth | Fig. 2h |
| P-27 | Is ABC compared with Bernal in ARPES? Benchmark: [C-006]. | ad hoc, ARPES | Fig. 3 |
| P-28 | Are photon energy, temperature and resolution stated? Benchmark: [C-006] states them. | ad hoc, ARPES | Fig. 3 |
| P-29 | Is the STM length scale consistent with graphene's 0.246 nm lattice constant? Benchmark: [C-007]. | ad hoc, STM | Fig. 4c,d |
| P-30 | Are defects and strain excluded for a √3×√3 pattern? Benchmark: [C-007]. | ad hoc, STM | Fig. 4 |
| P-31 | Is the pattern's dependence on bias or filling shown? Benchmark: [C-007]. | ad hoc, STM | Fig. 4 |

## Part B: Reference triage

The reference list gives no DOIs. Identifiers for the records checked were supplied by the reviewer and matched on first author and year with `verify_citations.py`; no correction or retraction was reported on any matched record.

| Ref | Role | Where cited | Record check | Priority |
|---|---|---|---|---|
| 28 Norimatsu 2010 | one of several supports: ABC on SiC | p. 1 | matches | high |
| 29 Pierucci 2015 | one of several supports; prior epitaxial rhombohedral graphene | p. 1 | matches | high |
| 31 Hajlaoui 2016 | one of several supports: ABC reported via SiC | p. 1 | matches | high |
| 34 Zhao 2026 | comparison; mechanism contrast | p. 1, 2 | matches (title and pages found by DOI lookup) | medium |
| 35–38 | basis of the growth mechanism | p. 2 | 35, 37, 38 match; 36 not checked (reviewer could not confirm an identifier) | medium |
| 1–5 | theoretical basis | p. 1 | match | medium |
| 39–43 | interface screening | p. 3 | match | low |

Background, low priority: 6 (matches); 7–27, 30, 32, 33 (30 and 32 match; 7–27 and 33 not checked, no identifier given).

**Incomplete citations:** none found. "Supplementary Fig. S1" and the Supporting Information are referred to but not supplied.

**Relevant uncited work:** Henck et al., flat bands in about 14 ABC layers by nano-ARPES, with a Bernal comparison [C-006]: a reader would expect it as the ARPES comparison for thick rhombohedral films.
