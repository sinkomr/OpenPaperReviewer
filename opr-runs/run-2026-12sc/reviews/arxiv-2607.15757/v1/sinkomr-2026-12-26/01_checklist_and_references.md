# Phase 1: checklist and reference triage

## Part A: checklist

Techniques behind the headline: THz-FDS Drude mapping; THz-TDS conductivity with Mattis-Bardeen (MB) analysis; van der Pauw transport. Ad hoc items written for the first two.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data or a repository for the maps and spectra given? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis (Drude fit, MB fit) described well enough to repeat? | C-AVAILABILITY | Sec. II, III |
| P-3 | Same samples and values everywhere? | C-CONSISTENCY | Table I, Figs. 1–5 |
| P-4 | Can derived numbers be recomputed? | C-CONSISTENCY | p. 3 ranges, Lk |
| P-5 | Do figures show what the text says? | C-CONSISTENCY | Figs. 3–5 |
| P-6 | Do separate panels show different data? | C-CONSISTENCY | Figs. 2–5 |
| P-7 | Is there a comparison in which the effect should be absent (repeat map, on-wafer against diced)? | C-CONTROLS | Fig. 1c |
| P-8 | Are ordinary alternatives for headline interpretations tested? | C-CONTROLS | device and diameter comparisons |
| P-9 | Do two independent methods support each headline claim? | C-EVIDENCE | Rs, Tc, Lk |
| P-10 | Are conclusions stated no more strongly than the results? | C-EVIDENCE | abstract, IV |
| P-11 | Any value beyond established limits (2Δ0/kTc, Lk against ħRs/πΔ)? | C-EVIDENCE | Fig. 5 |
| P-12 | Are all processing steps described? | C-PROCESSING | FDS and TDS |
| P-13 | Is raw data shown for headline results? | C-PROCESSING | Figs. 1c, 4 |
| P-14 | Do results survive other processing choices (fit range, Gaussian width)? | C-PROCESSING | Std, 2Δ |
| P-15 | Number of independent wafers or pieces per result stated? | C-STATISTICS | Table I, Fig. 5 |
| P-16 | Effect sizes with uncertainties? | C-STATISTICS | δLk0, δΔ0, Std |
| P-17 | Does the scatter fit the measurement noise? | C-STATISTICS | Figs. 3, 5b |
| P-18 | Are uncertainties stated? | C-UNCERTAINTY | all quantities |
| P-19 | Are they carried into derived quantities? | C-UNCERTAINTY | Lk0, 2Δ0 |
| P-20 | Is calibration described? | C-UNCERTAINTY | FDS, TDS |
| P-21 | Are substrate parameters (thickness, index) measured for the sample rather than assumed? Benchmark: Pracht et al. 2013 [39], substrate parameters "have to be determined beforehand in a separate experiment" | ad hoc (FDS, TDS) | Eq. 1, Rs fit |
| P-22 | Are data below about 10 cm⁻¹ treated as affected by diffraction and standing waves? Benchmark: [39] | ad hoc (TDS) | Fig. 4b, c |
| P-23 | Is sub-gap σ1 above the MB prediction recognised and kept out of the gap fit? Benchmark: Pracht et al. 2016 [40] (seen in granular Al; "the fit on σ1 disregards the low-frequency range") | ad hoc (TDS) | Fig. 4b |

No core card dropped. No user items (standard review).

## Part B: reference triage

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [57] Zhang 2015 | sole support for the 20 nm initial layer | III.A | matches (DOI 10.1063/1.4931943) | none seen in the lookup | high |
| [40] Pracht 2016 | source of the ns relation and dirty-limit relation | III.B | matches | none seen | high |
| [39] Pracht 2013 | basis of FDS/TDS analysis | Sec. I, II | matches | none seen | high |
| [37] Thoen 2017 | prior wafer-uniformity work; "needs contacting or lithography" | I | matches | none seen | medium |
| [53] Neu 2018 | Tinkham formula | II | matches | none seen | low |
| [60] Sheahen 1966 | gap temperature law | III.B | matches | none seen | low |
| [48] Driessen 2012 | NbTiN as material | II | matches (title carries markup) | none seen | low |
| [49] Hong 2013 | NbTiN gap in THz range | II | matches | none seen | low |
| [47] Khan 2023, [50] Bos 2017 | gap range; growth method | II | not checked (no identifier printed in the paper) | — | low |
| [58] Tinkham book, [59] Zimmermann 1991 | MB theory, two-fluid law | III.B | not checked (no identifier printed) | — | low |

Background, low priority, not checked (no DOI printed): [1]–[36] except those above, [38], [41]–[46], [51], [52], [54]–[56].

Incomplete or placeholder citations: none seen. [50] is cited for growth of the present films; it describes another group's sputter process.

Relevant work not cited: THz-TDS non-contact sheet-conductance wafer mapping has been demonstrated for graphene, e.g. J. D. Buron et al., Nano Letters 12, 5074 (2012), "Graphene Conductance Uniformity Mapping" (abstract read: proposes THz-TDS "for mapping ... on wafer-scale graphene"). A reader would expect it because the present method is room-temperature wafer mapping of sheet resistance by THz transmission. The paper claims no priority, so no verdict depends on this.
