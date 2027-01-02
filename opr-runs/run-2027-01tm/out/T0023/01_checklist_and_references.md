# Phase 1: Checklist and references

## Part A: Checklist

Core items not applicable and dropped: C-CONTROLS 2 (blinding/randomisation), C-STATISTICS 2 (significance thresholds), C-CONSISTENCY 4 as a separate item (folded into P-4).

Techniques used: RHEED, XRD/XRR/φ-scan, TEM/STEM/4D-STEM, EDX, SQUID-VSM magnetometry, exchange bias. Ad hoc items were written for thin-film magnetometry, XRD/XRR and exchange bias.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and analysis code available with a location? | C-AVAILABILITY 1-2 | Methods |
| P-2 | Are the same samples, thicknesses and values used everywhere? | C-CONSISTENCY 1 | all |
| P-3 | Can derived numbers be recomputed from the inputs? | C-CONSISTENCY 2 | p.2-6, S |
| P-4 | Do figures show what the text says, with separate measurements showing separate data? | C-CONSISTENCY 3-4 | figures |
| P-5 | Are there controls (bare substrate/Ru, direct-growth film, no-cap film)? | C-CONTROLS 1 | growth, magnetometry |
| P-6 | Is each ordinary alternative tested by a measurement? | C-CONTROLS 3 | Sec. III D |
| P-7 | Do independent methods support each headline claim? | C-EVIDENCE 1-2 | headlines |
| P-8 | Are conclusions stated no more strongly than results? | C-EVIDENCE 3 | abstract, Sec. IV |
| P-9 | Does any value lie far outside established values without comment? | C-EVIDENCE 4 | M(H), XRR density, TN |
| P-10 | Are subtraction, fitting and normalisation steps described and raw data shown? | C-PROCESSING 1-3 | Fig. 5, S2, S11, S12 |
| P-11 | Is the number of independent films stated and results replicated? | C-STATISTICS 1, 3 | all |
| P-12 | Is scatter consistent with the quoted uncertainties? | C-STATISTICS 4 | values |
| P-13 | Do quantities carry propagated uncertainties, including calibration? | C-UNCERTAINTY 1-3 | values |
| P-14 | Is the substrate (and seed-layer) background measured or modelled, with its uncertainty, and shown to be small compared with the reported film signal or slope? | ad hoc; benchmark M. A. Garcia et al., J. Appl. Phys. 105, 013925 (2009) [C-010] | Fig. 5, S12 |
| P-15 | Is the Scherrer size quoted with its constant and instrumental-width correction, and are XRR fit densities physical? | ad hoc; unverified judgement, with X-ray densities computed from the paper's lattice constants | S2, S11 |
| P-16 | Is the exchange-bias field defined as the loop-centre shift from zero, with cooling history and a control for a second magnetic phase? | ad hoc; unverified judgement | S13 |

## Part B: Reference triage

Record checks by DOI lookup (scripts/verify_citations.py and OpenAlex/Crossref). The paper gives no DOI for many entries; DOIs for [10] and [14] were taken from a Crossref title search.

| Ref. | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [2] Kiyohara 2016 | bulk magnetisation; Mn excess | intro, III C | matches | none | high |
| [3] Nayak 2016 | bulk M(H), benchmark | intro, III D | matches | none | high |
| [5] Zhang 2017 | spin Hall outlook | intro, IV | matches | none | high |
| [7] Hong 2020 | prior growth; Mn:Ge 5:1; prior film saturation | intro, II, III | matches | none | high |
| [9] Kurt 2012 | D022 comparison | III A, D | matches | none | medium |
| [12] X. Wang 2022 | prior single-target work | intro, IV | matches | none | high |
| [13] X. Wang 2025 | prior single-target work | intro, IV | matches | none | high |
| [14] X. Wang 2021 | reverse transition on STO | intro, IV | matches | none | medium |
| [23] Garg 2025 | small coercivity at ultra-thin limit | III D | matches | none | medium |
| [26] Yamada 1988 | bulk TN 360 K, 0.007 µB/Mn | III D | matches | none | high |
| [28] Markou 2018 | prior film saturation | III D | matches | none | high |
| [29] Cota-Martínez 2026 | prior film saturation | III D | matches | none | high |
| [31] Qian 2014 | bulk exchange bias | III D | matches | none | high |

Background, low priority (records match where a DOI was checked): [1], [4], [6], [8], [10], [11], [15], [16], [17], [18], [19], [21], [22], [24], [25], [27], [30]. Notices on the record: [19] Soh et al. has a registered correction; [24] Yamada 1990 has an addendum (10.1143/JPSJ.59.4199). No claim's verdict rests on either. [17], [21], [22], [25] not checked (no identifier given).

Incomplete citations: [20] is a placeholder URL. [22] lacks publisher. Relevant uncited work: none named.
