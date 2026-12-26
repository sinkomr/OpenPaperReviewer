# Phase 1: checklist and reference triage

## Part A: checklist

Techniques that matter: low-temperature dc/lock-in transport (items P-17 to P-19), Little-Parks phase analysis (P-20, P-21), STEM-EDX (P-22), Hall measurement (no ad hoc item; covered by core cards).

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data behind main results available? | C-AVAILABILITY | whole paper |
| P-2 | Is analysis code or detail sufficient? | C-AVAILABILITY | pp. 19, 22 |
| P-3 | Uncertainties stated? | C-UNCERTAINTY | Tc, n, areas, periods |
| P-4 | Uncertainties propagated? | C-UNCERTAINTY | Eqs. 1–5 |
| P-5 | Calibrations described (field zero, rf power)? | C-UNCERTAINTY | p. 8 |
| P-6 | Control where the effect should be absent? | C-CONTROLS | origin of superconductivity |
| P-7 | Blinding or pre-set analysis? (dropped as not informative for device transport; kept: exclusion rule) | C-CONTROLS | device selection |
| P-8 | Alternatives tested by measurement? | C-CONTROLS | pp. 3–4 |
| P-9 | Processing described; raw data shown; robust? | C-PROCESSING | pp. 19, 22 |
| P-10 | Evidence in proportion; independent lines? | C-EVIDENCE | headline claims |
| P-11 | Conclusions no stronger than results? | C-EVIDENCE | abstract, p. 7 |
| P-12 | Values beyond established limits? | C-EVIDENCE | Tc, vortex picture |
| P-13 | Same samples and values everywhere? | C-CONSISTENCY | Tc, device counts, frequencies |
| P-14 | Derived numbers reproducible; figures show what text says? | C-CONSISTENCY | Figs. 3–7, Eqs. 2–5 |
| P-15 | Number of independent devices per result? | C-STATISTICS | all |
| P-16 | Panels presented as separate show different data? | C-CONSISTENCY | Figs. 3, 4, 12–14 |
| P-17 | Are current-driven phase-slip centres considered for stepped dV/dI in a wire narrower than ξ? Benchmark: Arutyunov, Golubev, Zaikin, Phys. Rep. 464, 1 (2008) [C-007] | ad hoc | pp. 4, 19 |
| P-18 | Does the geometry permit vortices at the fields used? Benchmark: McNaughton et al. 2022 [C-006] | ad hoc | pp. 2, 4 |
| P-19 | Is the superconducting transition shown versus temperature, with a Tc criterion? Benchmark: Zhong et al. 2013 [C-003] as field practice | ad hoc | whole paper |
| P-20 | Can the π-shift test discriminate in loops of this crystallinity? Benchmarks: Li et al. [C-008], Almoalem et al. [C-009] | ad hoc | p. 6 |
| P-21 | Is the zero of magnetic field established to well within a quarter period (remanence control)? Benchmark: Li et al. [C-008] (zero-field cooling, s-wave control rings) | ad hoc | pp. 6, 24–26 |
| P-22 | Is the EDX detection limit below the concentration the claim needs? Benchmark: Erickson et al. 2009 (threshold x ≈ 1.7 %) [C-001] | ad hoc | pp. 4, 16–17 |

No user concerns (standard review). No core card dropped entirely.

## Part B: reference triage

Records were looked up with `verify_citations.py` (DOI) in this run.

| Ref | Role; where | Record check | Notices | Priority |
|---|---|---|---|---|
| [16] Klett 2018 | 120 nm coherence length; p. 3 | matches | none | medium |
| [20] Balakrishnan 2013 | In-SnTe Tc at low x; pp. 2, 4 | matches | none | high |
| [21] Zhong 2017 | same | matches | none | high |
| [24] Zhong 2013 | In-SnTe Tc; pp. 2, 4 | matches | none | high |
| [44] Erickson 2009 | In-SnTe Tc; pp. 4 | matches | none | high |
| [30] Sasaki 2012 | low-x TSC motivation; p. 2 | matches | none | medium |
| [34] Steele 1953, [35] Wang 2018 | Ti Tc < 300 mK; p. 3 | [34] matches; [35] not found under the DOI tried | none | medium |
| [37] Hulm 1968, [38] Allen 1969 | SnTe Tc vs density; pp. 3, 14 | match | none | medium (no open copy) |
| [42] Tang 2014 | interface mechanism; pp. 3–4 | matches | none | medium |
| [59] McNaughton 2022 | vortex channels; p. 4 | matches | none | high |
| [62] Almoalem 2024 | π shift for sign-changing order parameters; p. 6 | not checked by DOI; arXiv:2208.13798 confirms authors | none seen | high |
| [33] Oliveira 2025 | inverse proximity effect; p. 3 | arXiv:2512.02828 confirms authors and title | none seen | medium |

Low (background), records matching: [1]–[3], [5]–[11], [13]–[15], [17], [25], [29], [31], [32], [36], [39], [40], [42], [45], [51]–[53], [56], [63], [68], [69], [72]. [12] matches but carries a publisher correction (doi:10.1038/ncomms2844); it is background only. [61] flags a first-author mismatch that is an artefact of the surname "Babaei Brojeny". [18], [23] not found under the DOIs tried from this review's side (not evidence of an error in the paper's list). Not checked (no identifier looked up): [4], [19], [22], [26]–[28], [41], [43], [46]–[50], [54], [55], [57], [58], [60], [64]–[67], [70], [71], [73].

Placeholder citations: none found.

Relevant work not cited: Arutyunov, Golubev, Zaikin (2008) on phase slips in one-dimensional wires, expected because stepped dV/dI in a wire narrower than ξ is a phase-slip signature candidate; Li, Xu, Chien (2019) on where half-quantum shifts appear in loops.
