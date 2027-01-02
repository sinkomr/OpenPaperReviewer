# Phase 1: Checklist and reference triage

## A. Checklist

Core cards: availability, uncertainty, controls, processing, evidence, consistency, statistics. Dropped: blinding/randomization (C-CONTROLS item 2, not meaningful for transport on single devices) and code availability (no analysis code beyond plotting).

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are the data behind the main results available? | C-AVAILABILITY | whole |
| P-2 | Do Ic, fields and periods carry uncertainties? | C-UNCERTAINTY | Figs. 3–6 |
| P-3 | Is field calibration/remanence established? | C-UNCERTAINTY | Sec. III |
| P-4 | Is there a control device where the effect should be absent? | C-CONTROLS | Figs. 3–6 |
| P-5 | Is each ordinary alternative tested by measurement? | C-CONTROLS | Sec. IV |
| P-6 | Are processing steps for Ic and colour maps stated? | C-PROCESSING | Figs. 4, 6 |
| P-7 | Is evidence proportionate to the tier-3 claims? | C-EVIDENCE | abstract |
| P-8 | Do independent lines support each headline? | C-EVIDENCE | abstract |
| P-9 | Do conclusions match results in scope? | C-EVIDENCE | Secs. IV, V |
| P-10 | Do values agree across text and figures? | C-CONSISTENCY | whole |
| P-11 | Can quoted numbers be recomputed? | C-CONSISTENCY | Sec. III |
| P-12 | Do figures show what the text says, with legends? | C-CONSISTENCY | Figs. 2–6 |
| P-13 | Are separate measurements separate data? | C-CONSISTENCY | Figs. 2b, 3b, 4a |
| P-14 | Number of independent devices stated? | C-STATISTICS | whole |
| P-15 | Is the Ic difference larger than its scatter? | C-STATISTICS | Fig. 4b inset |
| P-16 | Spin valve: is the hysteresis shown to vanish or differ where magnetism-coupled supercurrent is absent, and offsets separated from trapped flux? | ad hoc; benchmark C-003 (Jeon et al. check the normal state), C-009 (trapped vortex effects) | Figs. 3, 4 |
| P-17 | Diode: is ΔIc = Ic+(B) − \|Ic−(B)\| at the same field shown, antisymmetric in B, and larger than scatter? | ad hoc; benchmark C-010 | Fig. 4b |
| P-18 | Diode: are self-field and trapped-vortex origins excluded? | ad hoc; benchmark C-009 | Fig. 4b |
| P-19 | FFLO: is a Zeeman or exchange splitting of order the gap present and varying on the observed field scale? | ad hoc; benchmark C-006 | Sec. IV |
| P-20 | Surface-state attribution: is surface transport separated from bulk, on a face known to host the states? | ad hoc; benchmark C-011, C-012 | Sec. IV |

Techniques with ad hoc items: Josephson spin-valve magnetotransport, critical-current nonreciprocity, Andreev spectroscopy, surface-state attribution.

## B. Reference triage

Record check by `verify_citations.py` on the identifiers (DOI or arXiv, looked up by this review where the paper gives none).

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| 29 | own-group spin-valve precedent; diode | III.A, IV | matches | Crossref lists a generic "Erratum to: Several Articles in JETP Letters" (content not opened) | high |
| 30 | diode | III.A, IV | matches | none | high |
| 31 | diode, 3-point method | III | matches | none | medium |
| 50, 82 | "remagnetization can at most shift" | IV | matches | none | high |
| 63 | spin-valve precedent | III.A, IV | matches | none | high |
| 72, 73 | CrSb topological surface states | I, IV | matches | none | high |
| 74 | M(H) hysteresis width | III.A, IV | arXiv record matches (the reference gives no year) | none | high |
| 80 | In critical field, gap | III | matches | none | high |
| 81 | subgap structures predicted | III.B | arXiv record matches (no year given) | none | medium |
| 83, 84 | finite momentum, FFLO and diode | IV | matches | none | high |
| 25 | long-junction supercurrent | III, IV | matches | none | medium |
| 79 | In critical current density | III.A | matches | none | medium |

Background, low priority: 1–24, 26–28, 32–49, 51–62, 64–73, 75–78, 85–88. Refs. 5, 11, 21, 32, 64, 67, 71 were record-checked and match; 10, 13, 38 match their arXiv records (no year given); the others were not checked. Reference 23 repeats the journal citation inside the title field; references 40 and 84 are the same paper (Yuan and Fu, PNAS 2022); refs. 9 and 12 spell one author name two ways.

Incomplete citations: none in the text. Work not cited that a reader would expect: Golod and Krasnov, Nat. Commun. 13, 3658 (2022), on a Josephson diode produced by self-field and a trapped Abrikosov vortex [C-009].
