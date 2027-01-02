# Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: low-temperature four-terminal magnetotransport on dual-gated moiré Hall bars (ad hoc items P-16 to P-19); Středa-slope identification of Chern states (P-17); Arrhenius gap extraction (P-19). No user concerns.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data available, and in what form? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY | Methods, Figs. 2, 3, S2 |
| P-3 | Do headline quantities carry uncertainties, propagated? | C-UNCERTAINTY | Rxy, Δ, C, ν, B_C, twist |
| P-4 | Are the ν, E, n_M and twist calibrations described? | C-UNCERTAINTY | Methods |
| P-5 | Is there a control where the effect should be absent? | C-CONTROLS | region IV, Device II |
| P-6 | Are ordinary alternatives tested by measurement? | C-CONTROLS | Kondo-breakdown link, twist |
| P-7 | Are processing steps described (symmetrization, boundary tracing, fits)? | C-PROCESSING | Figs. 1–4, S2 |
| P-8 | Do headline features survive processing choices; are raw data shown? | C-PROCESSING | Figs. 2, 3 |
| P-9 | Does the evidence match the size of each claim? | C-EVIDENCE | headline claims |
| P-10 | Is each headline supported by independent lines of evidence? | C-EVIDENCE | headline claims |
| P-11 | Are conclusions stated no more strongly than the results? | C-EVIDENCE | abstract, discussion |
| P-12 | Same samples and values everywhere; do numbers recompute? | C-CONSISTENCY | a_M, n_M, B_C |
| P-13 | Do figures show what the text says; are separate panels distinct data? | C-CONSISTENCY | all figures |
| P-14 | Number of devices and unit of replication stated, with data? | C-STATISTICS | Supp. Fig. 4 |
| P-15 | Are analysis choices and selections (cut E, devices shown) disclosed? | C-STATISTICS | Figs. 2, 4 |
| P-16 | Are Rxx and Rxy separated by measuring at ±B? | ad hoc; benchmark [18], which states it symmetrizes and antisymmetrizes (C-001) | Methods |
| P-17 | Is the Chern number read from a fitted Středa slope of the incompressible feature? | ad hoc; benchmark [31] (C-012) | Fig. 2a,b |
| P-18 | Is edge transport or bulk incompressibility shown beyond local Rxy? | ad hoc; benchmark [21], which uses nonlocal and compressibility data (C-002) | Device I |
| P-19 | Is the activated fit made over a range wide enough to fix the gap, with the formula given? | ad hoc; unverified judgement | Fig. 2f |

No core card was dropped. The effect-size item of C-STATISTICS (thresholds) and the scatter item are covered by P-3 and P-13.

## Part B: Reference triage

Record checks were run with `verify_citations.py` on identifiers assigned by the reviewer from the reference text (the paper prints none except arXiv links).

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| 18 | Basis of heavy-fermion/Kondo-breakdown picture; moiré-density expectation; sharpening at low T | pp. 2–7 | matches | none | high |
| 21 | Chern metal near breakdown; sole support for item 3 of p. 3 | pp. 2–3 | matches | none | high |
| 22 | Topological Kondo insulator; heavy-fermion consistency | pp. 2–5 | matches | none | high |
| 20 | Breakdown as quantum phase transition | p. 7 | matches | none | medium |
| 23, 24 | Theory of chiral Kondo interaction | pp. 3, 6 | match | none | high |
| 39 | Berry-curvature statement | p. 6 | matches | none | medium |
| 26, 27, 30 | Band-alignment phases, ν = 1 states, fabrication | pp. 2–7 | 26, 27 match; 30 found by DOI search (10.1103/gt9l-954n) and read on arXiv | none found | medium |
| 19 | Earlier reports; fabrication | pp. 2, 7 | matches (10.1038/s41567-024-02636-4) | none found | medium |
| 31 | Topological charge density waves | p. 4 | matches | none | medium |

Background, low priority, records checked and matching: 1, 3–9, 11–17, 25, 28, 29, 32–36, 38, 40–44. Ref 2 is listed as 2021; the registry gives 2020 (online date; volume year 2021), not treated as an error. Ref 10 has a published erratum (doi:10.1038/natrevmats.2016.66); no claim leans on it. Ref 37 has no identifier and was not checked.

**Incomplete citations.** Ref 30 has no volume or article number. No placeholders.

**Uncited work.** None named.
