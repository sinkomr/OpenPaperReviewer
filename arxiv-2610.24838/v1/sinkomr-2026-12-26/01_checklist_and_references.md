# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: (i) SIS intersecting-lines analysis, (ii) shot-noise calibration of the IF chain, (iii) DSB sideband reconstruction, (iv) Y-factor noise measurement. Ad hoc items were written for all four.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data behind the main results available? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis described well enough to rewrite? | C-AVAILABILITY | Secs. II-B to II-E |
| P-3 | Do reported quantities carry uncertainties with a stated origin? | C-UNCERTAINTY | Figs. 3-7, Sec. III |
| P-4 | Are calibration and model uncertainties carried through? | C-UNCERTAINTY | TRF, τ |
| P-5 | Is each calibration described, and how it enters? | C-UNCERTAINTY | Secs. II-A, II-C |
| P-6 | Is there a control where the effect should be absent (repeat without insertion)? | C-CONTROLS | Sec. II-E |
| P-7 | Were analysis choices protected against expectation? | C-CONTROLS | window vs FEM |
| P-8 | Is every ordinary alternative tested by measurement? | C-CONTROLS | loss attribution |
| P-9 | Is every processing step described? | C-PROCESSING | stitching, smoothing, rejection |
| P-10 | Are unprocessed data shown for headline results? | C-PROCESSING | Figs. 3, 6 |
| P-11 | Do features survive reasonable processing changes? | C-PROCESSING | Fig. 6 |
| P-12 | Is the evidence proportional to the claim; is there more than one independent line? | C-EVIDENCE | headline claims |
| P-13 | Are conclusions stated no more strongly than the results? | C-EVIDENCE | abstract, Sec. III |
| P-14 | Do values agree everywhere, and can derived numbers be recomputed? | C-CONSISTENCY | whole paper |
| P-15 | Do figures show what the text says, with labels? | C-CONSISTENCY | Figs. 4-7 |
| P-16 | Are separate measurements shown as separate data? | C-CONSISTENCY | Figs. 6a, 7a |
| P-17 | Is the number of independent measurements stated and repeats made? | C-STATISTICS | crossing cloud, window |
| P-18 | Does the scatter fit the stated measurement? | C-STATISTICS | Figs. 6b, 7 |
| P-19 | Is mixer output noise constancy over the used pump range tested in a way able to detect a gain-proportional term? Benchmark: Shan 2024 [C-005]; Tong et al. 2008 [C-003] | ad hoc | Sec. II-C |
| P-20 | Is the intersecting temperature separated from quantum and mixer-match contributions before it is called optical loss? Benchmark: Tong et al. 2008 [C-003] | ad hoc | Sec. III |
| P-21 | Is receiver linearity/compression with the 295 K load checked? Benchmark: unverified judgement | ad hoc | Sec. II-B |
| P-22 | Is the sensitivity of TRF to load temperatures stated? Benchmark: unverified judgement (derived in Phase 5) | ad hoc | Sec. II-B |
| P-23 | Is the shot-noise calibration corrected for mismatch or its bias bounded? Benchmark: unverified judgement (derived in Phase 3) | ad hoc | Sec. II-A |
| P-24 | Is sideband gain ratio measured or its effect bounded? Benchmark: unverified judgement | ad hoc | Sec. II-D |
| P-25 | Is a component-loss result compared with an independent measurement of the same component? Benchmark: Tong et al. 2020 [C-004] | ad hoc | Sec. II-E |

No core card was dropped. No user concerns.

## Part B: Reference triage

Record checks were run with `verify_citations.py` and Crossref/OpenAlex lookups on 2026-12-26.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [8] Ke, Feldman 1994 | theoretical basis | Intro | matches (first-author field flagged only for "Qing Ke" vs "Ke") | none found | high |
| [9] Tong et al. 2008 | basis of method; with/without technique | Intro, II | exists (OpenAlex, title and authors); no DOI | not checked | high |
| [10] Tong et al. 2020 | basis of relative-loss method | Intro | matches | none found | high |
| [11] Shan 2024 | theoretical basis (Eq. 1) | Intro, II-C | matches | none found | high |
| [16] Joint et al. 2026 | window and its model | II-A, II-E | title and authors confirmed via Crossref (doi:10.1109/tthz.2026.3655493) | none found | high |
| [6] Filinis et al. 2026 | support for difficulty of direct loss measurement | Intro | matches | none found | medium |
| [7] Blundell et al. 1992 | basis of method | Intro | matches | none found | medium |
| [15] López-Fernández et al. 2024 | IF amplifier | II-A | matches by Crossref (doi:10.1109/tthz.2024.3370893) | none found | low |
| [18] Honingh et al. 1997 | intercept contains IF term | II-B, II-C | not checked (no identifier; host not reachable) | not checked | medium |

Background, low priority: [1] (first-author string mismatch only: "Graauw" for "de Graauw"), [2], [3], [4] (match), [5] (title and first author matched in OpenAlex, doi:10.1109/tthz.2011.2177734), [12], [13], [17] (not checked, no identifier), [14] (matches).

- **Placeholder citations:** none found. Entry [6] prints "22&thinsp;GHz", an unrendered HTML entity.
- **Relevant work not cited:** none that the review can name from a source opened in this run.
