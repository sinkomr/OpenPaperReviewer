# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques used: sputter deposition; SEM/STEM; magnetometry and MFM; four-probe pulsed I–V with a voltage criterion; R(T) and Hc2(T) analysis; depairing-current estimate. Ad hoc items written for the pulsed I–V and diode-efficiency analysis and for the depairing estimate.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code available, and is anything referred to missing? | C-AVAILABILITY | p. 9 |
| P-2 | Do quoted quantities carry uncertainties, and are error bars defined? | C-UNCERTAINTY | Table 1, Fig. 6 |
| P-3 | Is there a control without the magnet, and is it quantified? | C-CONTROLS | Fig. 4 |
| P-4 | Are fits and extrapolations described, and do they reach beyond the data? | C-PROCESSING | Figs. 6, 7; methods |
| P-5 | Is each general statement backed by data for every sample it covers? | C-EVIDENCE | abstract, conclusion |
| P-6 | Do text, figures, table and conclusion agree numerically? | C-CONSISTENCY | throughout |
| P-7 | How many devices were measured, and is the spread shown? | C-STATISTICS | p. 2 |
| P-8 | How does η depend on the voltage criterion, and how does it compare with a switching-current efficiency? Benchmark: Nadeem et al. review (arXiv:2301.13564), which defines η from critical currents; comparison with another criterion (5 μV in arXiv:2610.30556). | ad hoc | Eq. (1), Fig. 7a |
| P-9 | Is geometric or edge-barrier rectification excluded, with both field signs? Benchmark: Hou et al. (arXiv:2205.09276); Porrati et al. (doi:10.1002/smtd.202501430). | ad hoc | Section 3.2 |
| P-10 | Do the depairing estimate and formula follow the dirty-limit standard, and which Tc is used for the bilayers? Benchmark: Clem and Kogan (arXiv:1207.6421). | ad hoc | p. 4 |
| P-11 | Is the preparation protocol (temperature, trapped flux) given? Unverified reviewer judgement. | ad hoc | p. 2 |

No core card was dropped.

## Part B: Reference triage

Record check by `verify_citations.py` (2026-12-22): 24 of 25 DOI/arXiv records match; the lookup for [16] failed with HTTP 429 (its record was then confirmed at OpenAlex). [24] (textbook) and [27] (Larkin–Ovchinnikov, no identifier) not checked. No retraction or correction notice was reported.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [20] Hofer 2023 | Sole support for W–N structure and growth conditions | pp. 2, 3 | matches | none seen | high |
| [14] Cruz 2026 (arXiv) | Theoretical basis: stray fields, edge-entry picture, Mo2N comparison | pp. 2, 5, 6, 9 | matches | none seen | high |
| [15] Zapata 2026 (arXiv) | Same, NbN comparison | pp. 2, 5, 6, 9 | matches | none seen | high |
| [26] Clem, Kogan 2012 | Basis of depairing estimate | p. 4 | matches | none seen | medium |
| [8] Porrati 2025 | Sole support for edge-indentation ratchet | pp. 2, 5 | matches | none seen | medium |
| [18] Álvarez 2015 | Support for FePt stripe threshold and behaviour | pp. 2, 3 | matches | none seen | medium |
| [19] Blatter 2024 | Same | p. 2 | matches | none seen | medium |
| [21] Hofer 2019 | One of two supports for W–N film properties | p. 3 | matches | none seen | medium |
| [12] Aladyshkin 2010 | Background for vortex-free channel | p. 1 | matches | none seen | low |

Background, low priority: [1]–[7], [9]–[11], [13], [16], [17], [22]–[25], [27].

Incomplete or placeholder citations: none found. Uncited work: Hou et al., Phys. Rev. Lett. 131, 027001 is already cited as [6]; no other omission is asserted.
