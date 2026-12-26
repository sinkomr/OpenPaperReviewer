# Phase 1: Checklist and reference triage

## Part A: Checklist
Techniques that matter: picometre-scale HAADF-STEM displacement mapping (ad hoc items written), Sr-staggering tilt proxy (ad hoc), DFT (ad hoc), SQUID and XRD (core cards only). The ad hoc items have no benchmark source opened in this run and are marked as unverified judgement.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are the data behind the main results available? | C-AVAILABILITY 1 | whole |
| P-2 | Is the analysis code available or described fully enough? | C-AVAILABILITY 2 | supplement |
| P-3 | Do reported quantities carry uncertainties with a stated origin? | C-UNCERTAINTY 1 | Figs. 1-4 |
| P-4 | Are uncertainties of corrections and models carried into derived values? | C-UNCERTAINTY 2 | Eq. 3, mistilt, fits |
| P-5 | Is each instrument or read-out calibrated? | C-UNCERTAINTY 3 | STEM, SQUID |
| P-6 | Is there a comparison in which the effect should be absent? | C-CONTROLS 1 | Ti, multislice, 11/6 |
| P-7 | Were analysis choices protected from expectation? | C-CONTROLS 2 | flat-region rule |
| P-8 | Is each ordinary alternative tested by measurement? | C-CONTROLS 3 | flexo, growth conditions |
| P-9 | Is every processing step described? | C-PROCESSING 1 | STEM |
| P-10 | Are unprocessed data shown? | C-PROCESSING 2 | Fig. S6 |
| P-11 | Do results survive reasonable changes of processing choices? | C-PROCESSING 3 | selection, correction |
| P-12 | Do headline claims have independent lines of evidence? | C-EVIDENCE 2 | whole |
| P-13 | Do conclusions match the results? | C-EVIDENCE 3 | abstract, conclusions |
| P-14 | Are the same samples and values used everywhere; do numbers recompute? | C-CONSISTENCY 1, 2 | whole |
| P-15 | Do figures show what the text says? | C-CONSISTENCY 3 | Figs. 3, 4 |
| P-16 | Is the unit of replication stated? | C-STATISTICS 1 | layer series |
| P-17 | Are conclusions based on effect sizes, with analysis choices disclosed? | C-STATISTICS 2, 3 | Fig. 4 |
| P-18 | Is the scatter in keeping with the measurement? | C-STATISTICS 4 | Fig. S3 |
| P-19 | Are mistilt, scan and read-out biases tested at the size of the signal? | ad hoc (unverified judgement) | p. 8 |
| P-20 | Is the tilt proxy calibrated to an angle and independent of domain population? | ad hoc (unverified judgement) | p. 9 |
| P-21 | Is the calculation compared with the data in magnitude, profile and on both sublattices? | ad hoc (unverified judgement) | Fig. 3 |

Dropped: C-EVIDENCE 1 (no tier-3 claim); C-EVIDENCE 4 and C-CONSISTENCY 4 (no value beyond a known limit; no repeated data panels found).

## Part B: Reference triage
Record checks used DOI or arXiv lookups (verify_citations.py). The paper prints few identifiers; DOIs were supplied by the reviewer and matched against the printed author, year and title.

| Ref | Role | Where | Record | Notices | Priority |
|---|---|---|---|---|---|
| [9] Peng 2024 | comparison; numbers; prior mechanism | pp. 1, 5-6, 9-10 | matches | none reported | high |
| [12] Haria 2026 preprint | basis: rotopolar proposal in SrRuO3 | p. 1 | matches | none reported | medium |
| [23] Morozovska 2012 | theoretical basis | pp. 1, 3 | matches | none reported | high |
| [24] Schiaffino 2017 | theoretical basis | pp. 1, 3 | matches | none reported | high |
| [29] Benedek 2013 | basis of tilt proxy | pp. 3, 8 | matches | none reported | high |
| [34] Bern 2013 | sole support for a number (132 K) | p. 8 | matches | none reported | medium |
| [22] Jeong 2020 | support: thin layers tilt less | pp. 1, 9 | matches | none reported | medium |
| [30] Cho 2021 | support: Hall signals in thin layers | p. 6 | matches | none reported | medium |
| [14] Stengel 2006 | background for dead-layer framing | p. 1 | matches | none reported | medium |
| [15] Stengel 2009 | background for dead-layer framing | p. 1 | matches | none reported | medium |

Background, low priority: [1]-[8], [11], [13], [16]-[21], [25]-[27], [31]-[33], [36], [41], [43] (records match); [10], [28], [35], [37]-[40], [42] not checked. No record lookup returned a notice for the references checked.

Incomplete or placeholder citations: [28] "URL will be inserted by publisher".

Relevant work not cited: G. Gerra, A. K. Tagantsev, N. Setter and K. Parlinski, Phys. Rev. Lett. 96, 107603 (2006), on ionic relaxation in SrRuO3 electrodes, which a reader would expect next to the statement about rigid-electrode dead-layer models.
