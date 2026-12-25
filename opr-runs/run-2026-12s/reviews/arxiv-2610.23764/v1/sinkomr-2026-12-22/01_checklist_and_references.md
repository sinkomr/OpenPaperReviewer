# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: spin pumping with dc voltage detection (FMR/ISHE); thin-film XRD; magnetometry of the Morin transition. Ad hoc items are written for all three.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data or analysis code available? | C-AVAILABILITY | whole paper |
| P-2 | Is there a control in which the transmitted spin current should be absent? | C-CONTROLS | Figs. 3–5 |
| P-3 | Are ordinary alternatives (rectification, thermal voltages, leakage) tested by measurement? | C-CONTROLS | pp. 5–6 |
| P-4 | Do the samples and values agree between text, tables and figures, and can derived numbers be recomputed? | C-CONSISTENCY | Table 1, Figs. 4, 5 |
| P-5 | Is each headline conclusion matched to a result, with evidence in proportion? | C-EVIDENCE | abstract, conclusion |
| P-6 | Are processing steps (fit model, baseline, fit ranges, exclusions) described? | C-PROCESSING | Figs. 4, 5 |
| P-7 | Is the number of independent samples per condition stated? | C-STATISTICS | whole paper |
| P-8 | Do reported quantities carry uncertainties that support the differences claimed? | C-UNCERTAINTY | Table 1, damping, g↑↓ |
| P-9 | Is the symmetric voltage separated from rectification by field reversal, angle or phase analysis? Benchmark: Bai et al. 2013 | ad hoc | Eq. 2, Fig. 4 |
| P-10 | Is there a control that removes the ISHE channel (insulating barrier, no spin Hall metal, bare Py damping reference)? Benchmark: Mosendz et al. 2010 | ad hoc | Figs. 3–5, Eq. 4 |
| P-11 | Is the voltage normalized for resistance, rf field or precession angle before comparing temperatures and samples? Benchmark: Mosendz et al. 2010 | ad hoc | Fig. 5 |
| P-12 | Is the Fe2O3 phase and orientation identified by a reflection distinct from Pt(111)? Benchmark: Kozioł-Rachwał et al. 2022 (phase identification by several methods) | ad hoc | Fig. 1d |
| P-13 | Is the Morin transition located by a measurement that resolves it (field, background and data range stated), for each thickness compared? Benchmark: Park et al. 2013 | ad hoc | Fig. 2a |

No core card was dropped.

## Part B: Reference triage

Records were checked with `verify_citations.py` for the references below that carry weight (identifiers found through Crossref; the paper prints none). 17 matched; [13] lookup was rate-limited and was confirmed through its OpenAlex record; [20] differs only in the first-author diacritics. No retraction or correction notice was returned.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 5 (Wang, NiO) | support for AFM transmission | p. 2 | matches | medium |
| 6, 7, 8, 9 | support for transmission through oxide AFMs incl. "Fe2O3" | p. 2 | matches | medium |
| 13 (Park) | Morin in thin films; reason for low TM | pp. 2, 4, 7 | matches (OpenAlex) | high |
| 17 (Lebrun) | transport in hematite; c-axis state; "spin pumping by hematite" | pp. 2, 4 | matches | high |
| 19 (Song) | magnon transport in epitaxial α-Fe2O3; XRD consistency | pp. 2, 4 | matches | medium |
| 20 (Kozioł-Rachwał) | Morin sensitivity | pp. 2, 4 | matches (diacritics) | high |
| 21 (Fritjofson) | spin pumping by hematite | p. 2 | matches | medium |
| 24 (Torres-Castanedo) | Pt epitaxy on sapphire | p. 3 | matches | medium |
| 32 (Nibarger), 33 (Shaw) | g and Meff "consistent with permalloy" | p. 5 | matches | high (33) |
| 34 (Mosendz) | Eq. 4, ISHE analysis | pp. 6, 8 | matches | high |
| 28 (Bai), 38, 44, 45 | rectification, Ms | pp. 5, 6, 8 | matches | medium |
| 46 (Wang) | magnetic-state dependence | p. 8 | matches | medium |

Background, low priority, record not checked: [1]–[4], [10]–[12], [14]–[16], [18], [22], [23], [25]–[27], [29]–[31], [35]–[37], [39]–[43], [47]. The paper prints no identifiers for them.

Placeholder or missing citations: none seen.

Relevant work not cited: none that a claim turns on.
