# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards applied: availability, uncertainty, controls, processing, evidence, consistency, statistics. Dropped: the randomization/blinding item of C-CONTROLS is kept only in the form "analysis fixed in advance"; the duplicate-image purpose of C-CONSISTENCY item 4 applies only to Figs. 3a/12 and 16a, which are declared replots.

| Item | Source | Question | Where |
|---|---|---|---|
| P-1 | C-AVAILABILITY 1 | Are the spectra or limit curve available? | whole paper |
| P-2 | C-AVAILABILITY 2 | Is the analysis described well enough to repeat? | App. E–G |
| P-3 | C-UNCERTAINTY 1 | Do headline quantities carry uncertainties? | Figs. 2b, 4 |
| P-4 | C-UNCERTAINTY 2 | Are gain and coupling uncertainties propagated? | Figs. 4, 18 |
| P-5 | C-UNCERTAINTY 3 | Are calibrations described and consistent? | App. A–C |
| P-6 | C-CONTROLS 1 | Is there a null in which a signal should be absent? | search |
| P-7 | C-CONTROLS 3 | Are alternatives for excesses and peaks tested? | Figs. 2b, 16 |
| P-8 | C-CONTROLS 2 | Was the analysis (thresholds, exclusions) fixed in advance? | App. E–F |
| P-9 | C-PROCESSING 1 | Is every processing step given with parameters? | App. E |
| P-10 | C-PROCESSING 2–3 | Are raw data shown, and are results robust to choices? | Figs. 11, 12 |
| P-11 | C-EVIDENCE 1–2 | Is evidence for tier-3 claims proportionate, with a second line? | sensitivity, limits |
| P-12 | C-EVIDENCE 3 | Do abstract statements match results? | abstract, summary |
| P-13 | C-EVIDENCE 4 | Is any value beyond established bounds? | Figs. 4, 9 |
| P-14 | C-CONSISTENCY 1 | One value per quantity everywhere? | ranges, factors |
| P-15 | C-CONSISTENCY 2 | Do derived numbers recompute? | η, M_in, B_ps, projections |
| P-16 | C-CONSISTENCY 3 | Do figures show what the text says? | Figs. 8–10 |
| P-17 | C-STATISTICS 2–3 | Are threshold decisions backed by effect sizes and disclosed choices? | App. F |
| P-18 | C-STATISTICS 4 | Is the scatter of excesses consistent with noise? | Figs. 3b, 16 |
| P-19 | ad hoc (haloscope analysis) | Is the veto/threshold set from a false-negative rate? Benchmark: Palken et al., arXiv:2003.08510 | App. F |
| P-20 | ad hoc (haloscope analysis) | Are signal lineshape and filter attenuation accounted for? Unverified judgement (the standard reference for the latter was not opened) | App. E |
| P-21 | ad hoc (spin-based haloscope) | Is the effective-field normalization consistent with the stated coupling? Benchmark: Gao et al., arXiv:2509.24553, Eq. 2 | Eq. 2 |
| P-22 | ad hoc (SQUID flux transformer) | Does the coupling budget respect inductance matching? Unverified judgement (derived from circuit theory in B and F blocks) | Eq. 3, outlook |
| P-23 | ad hoc (ferromagnetic-core magnetometer) | Is the gain checked end to end with a known field, independently of the model? Benchmark: Gramolin et al., arXiv:2003.03348 | App. C |

Techniques: SQUID flux-transformer magnetometry, ferrite flux concentration, haloscope spectral analysis; items P-19 to P-23 cover them.

## Part B: Reference triage

Record check by `verify_citations.py` on 41 references with DOIs or arXiv ids.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [33] Gramolin | comparison for sensitivity; method for η | pp. 3 | matches | none | high |
| [41] Palken | basis of threshold/veto rule | p. 4 | matches | none | high |
| [24] Terrano 2015 | previous best limit | p. 4 | matches | none | high |
| [26] Capozzi & Raffelt | astrophysical comparison | p. 4 | matches | correction on record (2021) | medium |
| [22] Crescini FAI | prior coverage of the band | pp. 2, 4 | matches (year not given) | none | high |
| [37] Kimball | shields do not screen axion signals | p. 3 | matches ("D. F. J. Kimball" is indexed as "Jackson Kimball") | none | high |
| [16] Cazzaniga | axion and muon g−2 | p. 1 | matches | none | medium |
| [17], [18] | pseudomagnetic field (Eq. 2) | p. 1 | matches | none | medium ([17] no open copy) |
| [21] QUAX | prior haloscope; field convention | p. 1 | matches | none | medium |
| [20] Terrano 2019 | prior haloscope | p. 1 | matches | none | medium |
| [19] Bloch | comagnetometer limits | p. 1 | matches | none | medium |
| [27], [28], [29] | astrophysical limits can be evaded | pp. 2, 4 | matches | none | medium |
| [32] Lee & Romalis | ferrite noise simulation | App. D | matches | none | medium |
| [38] Xie | S_tot = S_SQUID/G | p. 3 | matches by DOI; printed "66(2), 30", record gives pages 127–132 | none | medium (no open copy) |
| [39], [40], [31] | analysis method, filter, SQUID theory | pp. 2–3 | matches | none | low |

Background, low priority: [2]–[6], [8]–[15], [23], [25], [35], [36] match their records; [1], [7], [34] have no identifier and were not checked. [30] is the supplement placeholder "url".

- Incomplete citations: [30] ("at url").
- Uncited relevant work: C. Gao et al., arXiv:2509.24553 (2025), proposes ferrite flux concentrators to convert the axion wind on electrons into a real field, the principle used here. LZ solar-axion limit on g_ae (arXiv:2307.15753), relevant to "most stringent terrestrial".
