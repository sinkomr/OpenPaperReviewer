# Phase 1: Checklist and reference triage

## A. Checklist

Techniques behind the headline: in situ micro-Raman under bias (frequency and intensity), two-terminal DC transport. Ad hoc items are written for both.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and supplementary material available? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is the analysis described well enough to redo? | C-AVAILABILITY 2, C-PROCESSING 1 | fits, ratios |
| P-3 | Do plotted frequencies and intensities carry defined uncertainties and calibration? | C-UNCERTAINTY 1-3 | Figs. 3-5 |
| P-4 | Is there a comparison where the effect should be absent (above TP, bare Si, reversed polarity, inactive mode)? | C-CONTROLS 1 | Figs. 3-5 |
| P-5 | Was bias order randomised or swept both ways? | C-CONTROLS 2 | Figs. 3-5 |
| P-6 | Are alternatives (heating, strain, focus drift, sample motion) tested? | C-CONTROLS 3 | all headline claims |
| P-7 | Is raw data shown for headline results? | C-PROCESSING 2 | Figs. 3-5 |
| P-8 | Do the features survive other line shapes and fit windows? | C-PROCESSING 3 | fits |
| P-9 | Do more than one kind of measurement support each headline claim? | C-EVIDENCE 2 | headline |
| P-10 | Do abstract and conclusion match the results? | C-EVIDENCE 3 | abstract |
| P-11 | Are values and lists consistent across text and figures? | C-CONSISTENCY 1-3 | Figs. 3-5, p. 15 |
| P-12 | Are separate panels separate data? | C-CONSISTENCY 4 | Figs. 3-5 |
| P-13 | How many independent devices per result? | C-STATISTICS 1 | all |
| P-14 | Are effect sizes compared with scatter? | C-STATISTICS 2, 4 | Figs. 3-5 |
| P-15 | Are excluded or selected spectra disclosed? | C-STATISTICS 3 | all |
| P-16 | Is the frequency precision shown to be finer than the claimed shift (and finer than the null results' bound)? | ad hoc (Raman); unverified judgement | Figs. 3b,d, S9a, S10a |
| P-17 | Is laser and Joule heating measured in each device and bias range? | ad hoc (Raman); benchmark Li et al., Adv. Opt. Mater. 2023 [C-005] | Figs. 3-5 |
| P-18 | Is a substrate reference used under the same optical path, with focus stability shown? | ad hoc (Raman); unverified judgement | Figs. 4c,d, 5c,d |
| P-19 | Is threshold voltage defined by a stated criterion (dV/dI) and measured with contacts accounted for? | ad hoc (transport); unverified judgement | Figs. 3-5 |
| P-20 | Is possible CDW-induced sample motion or torsion excluded? | ad hoc (CDW devices); benchmark Pokrovskii et al. 2007 [C-007] | o-TaS3 and intensity results |

Core-card items dropped: C-EVIDENCE 1 (no tier-3 claim) and C-EVIDENCE 4 (no value is near an established limit).

## B. Reference triage

Record checks were made by OpenAlex title/DOI lookup where listed; Phase 7 confirms records.

| Ref | Role | Where | Record | Notices | Priority |
|---|---|---|---|---|---|
| 28 Sood & Gruner 1985 | prior result for the softening claim | pp. 4, 8 | matches | none seen | high |
| 29 Li et al. 2023 | prior bias-Raman on (TaSe4)2I | p. 4 | matches | none seen | medium |
| 23, 24 Tsang 1978, Sugai 1984 | 290 cm-1 assignment, temperature behaviour | pp. 8, 14 | matches | none seen | medium |
| 35-37 elastic | support for elastic anomaly in o-TaS3 | pp. 13, 15 | matches (35, 37) | none seen | medium |
| 38 Xiang & Brill 1989 | NbSe3 anomaly two orders smaller | p. 16 | matches | none seen | high |
| 53 Brill et al. 1986 | o-TaS3 elastic anomaly | pp. 15, 16 | matches | none seen | medium |
| 54, 55 Suzuki 1988, Britel 1993 | (TaSe4)2I anomaly size | p. 16 | matches | none seen | high |
| 11 Mayorga-Martinez 2018 | naming of polymorph | p. 3 | matches | none seen | low |
| 40, 41 Brill 2005, Rai 2004 | optical changes on depinning | p. 18 | matches | none seen | medium |
| 46 Taheri 2026 | narrow-band frequencies | p. 14 | matches | none seen | low |

Background, low priority, not checked: [1-10], [12-22], [25-27], [30-34], [36], [39], [42-45], [47-52], [56-60].

Incomplete or garbled entries: [5] first author string "Exists, S."; [51] "Gor'kov, L. P.; Gor'kov; P., L.; Gor'kov; P., L.".

Relevant work not cited: Pokrovskii, Zybtsev and Gorlova, "Torsional strain of TaS3 whiskers on the charge-density wave depinning", Phys. Rev. Lett. 98, 206404 (2007) [C-007]. A reader would expect it because it reports that the current above threshold mechanically deforms o-TaS3 (shown for samples with one contact free), which bears on a long wire measured under a micron-sized laser spot.
