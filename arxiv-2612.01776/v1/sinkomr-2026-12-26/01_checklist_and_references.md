# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques that matter to the headline: (a) beam-test efficiency measurement with a tracking telescope, (b) bias scan with plateau/saturation inference, (c) dark-count measurement, (d) waveform readout and thresholding. Ad hoc items were written for (a), (b) and (c); waveform readout is covered by core cards.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data behind the main results available? | C-AVAILABILITY | whole paper |
| P-2 | Is analysis code or full analysis detail available? | C-AVAILABILITY | §4 |
| P-3 | Same samples and values everywhere? | C-CONSISTENCY | abstract, §4.2, §5 |
| P-4 | Can derived numbers be recomputed? | C-CONSISTENCY | efficiencies, Table 1 |
| P-5 | Do figures show what the text says? | C-CONSISTENCY | Figs. 4–9 |
| P-6 | Do separate measurements show separate data? | C-CONSISTENCY | Figs. 4–9 |
| P-7 | Is there a region or condition where signal should be absent, and is it? | C-CONTROLS | Fig. 7 |
| P-8 | Blinding or analysis fixed in advance? | C-CONTROLS | §4 |
| P-9 | Are ordinary alternatives for headline interpretations tested? | C-CONTROLS | §4.2 |
| P-10 | Is evidence proportionate to each claim? | C-EVIDENCE | headline claims |
| P-11 | More than one line of evidence per headline claim? | C-EVIDENCE | headline claims |
| P-12 | Are conclusions stated no more strongly than results? | C-EVIDENCE | abstract, §5 |
| P-13 | Any value beyond established limits or best prior values? | C-EVIDENCE | efficiencies |
| P-14 | Is every processing step described (cuts, windows, fits)? | C-PROCESSING | §4 |
| P-15 | Unprocessed data available for headline results? | C-PROCESSING | §4 |
| P-16 | Do features survive reasonable changes of cuts? | C-PROCESSING | §4.2 |
| P-17 | Are independent sample sizes stated? | C-STATISTICS | Figs. 6–8 |
| P-18 | Are effect sizes given with uncertainties? | C-STATISTICS | §4.2 |
| P-19 | Are analysis choices (which pixel, which point) disclosed? | C-STATISTICS | §4.2 |
| P-20 | Does scatter fit the quoted uncertainties? | C-STATISTICS | Fig. 8 |
| P-21 | Uncertainty stated and its origin given? | C-UNCERTAINTY | efficiencies, currents |
| P-22 | Uncertainties carried into derived quantities? | C-UNCERTAINTY | maxima, trends |
| P-23 | Is each instrument's calibration described? | C-UNCERTAINTY | current, telescope |
| P-24 | Is the tracker resolution at the sensor plane measured, and is the fiducial region set from it? | ad hoc (a); benchmark: same-group beam test C-001, which corrects for smearing | §3, §4.2 |
| P-25 | Is an off-sensor (accidental) efficiency quantified and subtracted or bounded? | ad hoc (a); unverified judgement | Fig. 7 |
| P-26 | Is a plateau shown by several bias points flat within errors, against a stated criterion? | ad hoc (b); benchmark: C-004 (long photon-count-rate plateau) | Fig. 8 |
| P-27 | Is efficiency compared at stated, matched conditions (DCR or I/Isw) across devices? | ad hoc (b); unverified judgement | §4.2 |
| P-28 | Is DCR reported at every bias for which a headline efficiency is quoted? | ad hoc (c); benchmark: C-002 (efficiency and DCR overlaid) | Figs. 8–9 |

No core card was dropped.

## Part B: Reference triage

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [26] Peña et al., JINST 20 (2025) P03001 | earlier 3 nm result; comparison | §1, §2 | matches (arXiv record year 2024, preprint; no other difference) | none found | high |
| [27] Wang et al., JINST 20 (2025) P12033 | earlier 4.7 nm result; comparison | §1, §2 | matches | none found | high |
| [34] Marvinney et al., SUST 34 (2021) 035020 | mechanism of pulse distortion | §4.1 | matches | none found | medium |
| [35] Paul et al., Nano Lett. 26 (2026) 10227 | plateau means saturated internal efficiency | §4.2 | matches | none found | medium |
| [36] Chen et al., Opt. Express 26 (2018) 14859 | same, co-support | §4.2 | matches | none found | medium |
| [31] Heller et al., JINST 17 (2022) P05001 | LGAD edge sharpness used for resolution | §3 | matches | none found | medium |

Background, low priority, records checked where an identifier was available: [11], [13], [14], [15], [17], [19], [20], [30], [33] match (some arXiv records carry the preprint year). [1]–[10], [12], [16], [18], [21]–[25], [28], [29], [32], [37] not checked (the paper prints no DOI or arXiv identifier for them).

Incomplete citations: [12] and [28] lack article numbers ("(2017) .", "(2015) ."). No placeholder citations in the text.

Relevant uncited work: none named.
