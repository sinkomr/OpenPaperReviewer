# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headlines: PPMS transport (Tc, Hc2), Raman boron estimation, SEM grain analysis, gas-phase dosing. Ad hoc items were written for transport, Raman and SEM. No core card was dropped; code availability matters only for the fitting and image analysis.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are the data and a location for them given? | C-AVAILABILITY | p. 18 |
| P-2 | Are fitting and image-analysis procedures reproducible? | C-AVAILABILITY | pp. 4, 11 |
| P-3 | Do Tc, Hc2, [B], grain size carry uncertainties, propagated? | C-UNCERTAINTY | Tables 1, 2 |
| P-4 | Is each instrument and empirical calibration described and in range? | C-UNCERTAINTY | Eqs. 1, 2 |
| P-5 | Is there a comparison where superconductivity should be absent? | C-CONTROLS | 6k |
| P-6 | Are ordinary alternatives (thickness, run-to-run, contacts) tested? | C-CONTROLS | pp. 6–17 |
| P-7 | Were analysis choices protected against expectation? | C-CONTROLS | p. 14 |
| P-8 | Are normalisation, fitting and smoothing steps described? | C-PROCESSING | Figs. 2–4 |
| P-9 | Are unprocessed data shown or available? | C-PROCESSING | Figs. 2–5 |
| P-10 | Does evidence match claim size; independent lines? | C-EVIDENCE | headlines |
| P-11 | Do conclusions match results without outrunning them? | C-EVIDENCE | abstract, p. 17 |
| P-12 | Is any value beyond established limits? | C-EVIDENCE | Table 2 |
| P-13 | Same samples and values in text, tables, figures? | C-CONSISTENCY | all |
| P-14 | Can derived numbers be recomputed? | C-CONSISTENCY | p. 3, Table 2 |
| P-15 | Do figures show what the text says? | C-CONSISTENCY | Figs. 1–5 |
| P-16 | Do separate measurements show separate data? | C-CONSISTENCY | Figs. 4a, 5 |
| P-17 | Number of independent growths/pieces per result? | C-STATISTICS | pp. 6–15 |
| P-18 | Are differences judged against their scatter? | C-STATISTICS | Table 1 |
| P-19 | Are Tc criterion, transition width and repeat measurement given? (benchmark: mid-point definition as in Ekimov et al., C-001) | ad hoc, transport | p. 6 |
| P-20 | Are Hc2 criterion and temperature stated, and 2 K values kept distinct from Hc2(0)? (C-001) | ad hoc, transport | p. 7 |
| P-21 | Is the Raman [B] relation tied to an independent measurement such as SIMS, for this excitation and film type? (C-006) | ad hoc, Raman | pp. 11–14 |
| P-22 | Are non-diamond carbon bands checked? (unverified judgement) | ad hoc, Raman | Fig. 4a |
| P-23 | Is grain size compared at equal thickness, with counts and distributions? (unverified judgement) | ad hoc, SEM | p. 4 |

## Part B: Reference triage

Record checks were run with verify_citations.py: 20 of the 21 references with a DOI matched (first author, year, title); [15] lookup failed (HTTP 429); [2] has no identifier in the paper and was not checked. No notice was reported for any matched record.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [17] Bennett 2024 | comparison: 2-inch Tc, [B], radial behaviour; sole support | pp. 7, 9, 16 | matches | none found | high |
| [18] Manifold 2021 | sole support for 2-inch optimum at 12k | p. 7 | matches | none found | high |
| [19] Bernard 2004 | basis of the main [B] method | p. 11 | matches | none found | high |
| [3] Ekimov 2004 | source of Tc, Hc2 | p. 2 | matches | none found | medium |
| [8] Takano 2009 | source of 11 K | p. 2 | matches | none found | medium |
| [20]–[22] Mortet | basis of the other two [B] methods | pp. 11, 13 | matches | none found | medium |
| [11], [12], [14] | devices demonstrated | p. 2 | matches | none found | low |

Background, low priority: [1], [2] (not checked), [4]–[7], [9], [10], [13], [15] (not checked: lookup failed), [16].

Incomplete citations: the data-availability sentence lacks its address. No "[ref]" placeholders.

Relevant uncited work: none added.
