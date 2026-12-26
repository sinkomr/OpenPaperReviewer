# Checklist and reference triage

## Part A: Checklist

Techniques: flux-biased single-tone resonator spectroscopy; two-tone spectroscopy; circuit-QED avoided-crossing measurement. Ad hoc items written for all three.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data for the main results deposited with an identifier? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis code available or the analysis reproducible from the text? | C-AVAILABILITY | Figs. 2-4 |
| P-3 | Do quoted quantities carry uncertainties and their origin? | C-UNCERTAINTY | ED, ESO, g, κ, γs |
| P-4 | Are uncertainties and model assumptions carried into derived values? | C-UNCERTAINTY | predicted g, scaled EZ |
| P-5 | Are calibrations (field, flux period, power) described? | C-UNCERTAINTY | Figs. 3, 4 |
| P-6 | Is there a comparison where the effect should be absent? | C-CONTROLS | Fig. 2 |
| P-7 | Are ordinary alternatives tested by measurement? | C-CONTROLS | spin splitting, coupling |
| P-8 | Is every processing step described? | C-PROCESSING | Figs. 3, 4 |
| P-9 | Do headline features survive without processing or other choices? | C-PROCESSING | Fig. 4 |
| P-10 | Is each tier-3 claim backed proportionately? | C-EVIDENCE | none tier 3 |
| P-11 | Do independent methods support headline claims? | C-EVIDENCE | ESO, spin |
| P-12 | Are conclusions no stronger than results? | C-EVIDENCE | abstract, discussion |
| P-13 | Do values exceed established limits? | C-EVIDENCE | g, ESO |
| P-14 | Same values and samples throughout? | C-CONSISTENCY | whole paper |
| P-15 | Can derived numbers be recomputed? | C-CONSISTENCY | Eqs. 1, 7, 8 |
| P-16 | Do figures show what the text says? | C-CONSISTENCY | Figs. 2-4 |
| P-17 | Do panels presented as separate show different data? | C-CONSISTENCY | Figs. 2-4 |
| P-18 | Number of devices and configurations, and how chosen? | C-STATISTICS | whole paper |
| P-19 | Are analysis and selection choices disclosed? | C-STATISTICS | gate configurations |
| P-20 | Is scatter consistent with the measurement? | C-STATISTICS | Fig. 4c-e |
| P-21 | Is the spin splitting seen by a second, direct transition measurement and followed with field angle? (benchmark: C-002, C-016) | ad hoc (flux spectroscopy) | Figs. 2, 3 |
| P-22 | Are drive or probe powers and temperature given, so that linewidths and populations can be judged? (benchmark: C-002) | ad hoc (two-tone) | Figs. 2g, 4 |
| P-23 | Is strong coupling shown with g, κ and γ each determined, at matching conditions? (benchmark: C-015) | ad hoc (cQED) | Fig. 4 |

No core-card item was dropped; P-10 has no tier-3 claim to apply to.

## Part B: Reference triage

Record checks were made with verify_citations.py (Crossref, arXiv). All 41 references were found and match; no correction or retraction notice was reported.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 3 | theoretical basis of Eq. 2 | p. 2 | matches | high |
| 5 | source for III-V coherence limit | p. 1 | matches | medium |
| 6 | III-V comparison of ESO; coherence | pp. 1, 3, 6 | matches | high |
| 11 | prior platform work, gap, device recipe | pp. 1, 2 | matches | medium |
| 16 | prior Ge spectroscopy without spin | p. 1 | matches | high |
| 17 | prior Ge spectroscopy without spin | p. 1 | matches | high |
| 18 | prior Ge QDJJ spectroscopy | p. 1 | matches | high |
| 19 | strain suppression | p. 1 | matches | high |
| 20 | strain suppression | p. 1 | matches | high |
| 21 | strain suppression | p. 1 | matches | high |
| 22 | Rashba SOI in shallow QW | p. 1 | matches | medium |
| 23 | prediction of spin-dependent velocity | p. 1 | matches | medium |
| 25 | III-V comparison; spin splitting theory and data | pp. 1, 3, 6 | matches | high |
| 34 | III-V comparison | pp. 3, 6 | matches | high |
| 38 | strong-coupling benchmark | p. 6 | matches | medium |

Background, low priority, records match: 1, 2, 4, 7, 8, 9, 10, 12, 13, 14, 15, 24, 26-33, 35-37, 39-41.

Incomplete or placeholder citations: none in the reference list. The funding statement reads "[grant DOI, e.g. 10.55776/PAT7682124 and 10.55776/PAT5619124]", which looks like template text left in place.

Uncited relevant work: none that can be named as prior to this paper. arXiv:2612.29201 (17 Dec 2026) is later and cites it.
