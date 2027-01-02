# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards applied: C-AVAILABILITY, C-UNCERTAINTY, C-CONTROLS, C-PROCESSING, C-EVIDENCE, C-CONSISTENCY, C-STATISTICS. Core items about human or animal subjects, blinding, and pre-registered comparisons do not apply and are dropped. There are no user concerns. Ad hoc items were written for reflection THz time-domain spectroscopy, Fano line-shape analysis and anharmonic phonon fitting.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and analysis available or described well enough to redo? | C-AVAILABILITY | whole paper |
| P-2 | Do quantities carry uncertainties, and are they propagated into derived values? | C-UNCERTAINTY | Figs. 2-4 |
| P-3 | Is there a control that isolates the claimed cause? | C-CONTROLS | Fig. 8 |
| P-4 | Is every processing step from raw field to plotted quantity described? | C-PROCESSING | Figs. 3-7 |
| P-5 | Do the features survive reasonable processing and fit-model choices? | C-PROCESSING | Figs. 2d, 4 |
| P-6 | Is the evidence strong enough for the tier-3 claims, and independent? | C-EVIDENCE | abstract |
| P-7 | Do values lie beyond established limits or far from previous values? | C-EVIDENCE | Figs. 3-4 |
| P-8 | Do text, figures and panels agree with each other? | C-CONSISTENCY | whole paper |
| P-9 | Is the number of independent samples and repeats stated; is scatter consistent with errors? | C-STATISTICS | Figs. 2-4 |
| P-10 | Is the conductivity extraction from reflection specified (reference, phase, angle, polarization), and is Re sigma non-negative for a passive sample? | ad hoc: benchmark unverified (judgement from linear-response theory) | Figs. 3, 4, 7 |
| P-11 | Are Re sigma and Im sigma mutually consistent (Kramers-Kronig)? | ad hoc: benchmark unverified (textbook relation) | Figs. 4a, 7 |
| P-12 | Is the electronic background treated before or inside the Fano fit? | ad hoc: Xu et al., Nat. Commun. 8, 14933 (2017) | Fig. 4 |
| P-13 | Is the anharmonic baseline constrained well enough to extrapolate to low T? | ad hoc: benchmark unverified (judgement) | Fig. 4c,d |
| P-14 | Is the observed mode identified against independent phonon data for this material and surface? | ad hoc: Kalish et al., PRL 122, 116101 (2019) | Figs. 3c, 4 |
| P-15 | Are the reflectance and conductivity consistent with the transport properties of the crystals? | ad hoc: Dziawa et al., Nat. Mater. 11, 1023 (2012) | Fig. 3 |

## Part B: Reference triage

The paper prints no DOIs; identifiers were looked up by the reviewer. Records were checked with `verify_citations.py` (39 of 42 matched on first pass). The other three came from wrong identifiers supplied by the reviewer for [10], [20] and [21]; Crossref searches then found 10.1038/s41598-017-01128-1, 10.1088/1367-2630/ad4fba and 10.1134/S1063782618010177. These are not errors in the paper. No notice was reported on any record.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [23] Kalish 2019 | SV mode existence and identification of the 1 THz mode; theoretical picture | Sec. I, App. E | matches | high |
| [27] Xiao 2022 | coupling of the mode to Dirac states; bulk mode at 1.8 THz | Sec. I, App. C, E | matches | high |
| [18] Dziawa 2012 | crystal growth; TCI phase; Tp | Secs. I-III, App. E | matches | high |
| [22] Krizman 2018 | gap against T (Fig. 1e); Tp | Sec. III | matches | high |
| [29] Xu 2017 | Fano form (Eq. 1) and e-ph width (Eq. 3) | Sec. III | matches | high |
| [20] Woźny 2024 | e-ph coupling and thermoelectric background | Sec. I | matches (published title) | medium |
| [31] Zhu 2011 | definition of Kohn anomaly | Sec. I | matches | medium |
| [37] Wojek 2014 | Tp | Sec. III | matches | medium |
| [39]-[41] | anharmonic forms | Sec. III | matches | medium |

Background, low priority (records match): [1]-[17], [19], [21], [24]-[26], [28], [30], [32]-[36], [38], [42].

Incomplete or placeholder citations: none found. Relevant uncited work: none named; the key conflicting results are in works the paper already cites.
