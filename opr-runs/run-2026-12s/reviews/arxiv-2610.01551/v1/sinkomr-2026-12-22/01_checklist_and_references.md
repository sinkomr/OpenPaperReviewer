# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: DC/VSM magnetometry on single crystals; variable-temperature single-crystal XRD; heat capacity; resistivity. Ad hoc items written for magnetometry and XRD. All core cards apply.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and crystallographic files available? | C-AVAILABILITY | whole paper |
| P-2 | Is analysis described enough to repeat? | C-AVAILABILITY | Figs. 2, 4 |
| P-3 | Are uncertainties given and realistic? | C-UNCERTAINTY | Figs. 2–5 |
| P-4 | Is there a control where the effect should be absent? | C-CONTROLS | Fig. 2a, S2 |
| P-5 | Are ordinary alternatives tested by measurement? | C-CONTROLS | 45° anomaly |
| P-6 | Are processing steps (background, fits) described and robust? | C-PROCESSING | Figs. 2c, 4, S2 |
| P-7 | Does evidence match the size of tier-3 claims? | C-EVIDENCE | abstract, summary |
| P-8 | Do independent measurements support each headline? | C-EVIDENCE | abstract |
| P-9 | Do values lie beyond established limits? | C-EVIDENCE | Figs. 2, 3 |
| P-10 | Are values consistent across figures, text and tables? | C-CONSISTENCY | Figs. 2, 4, S2, Table S1 |
| P-11 | Do figures show what the text says? | C-CONSISTENCY | Figs. 2–4 |
| P-12 | How many independent crystals and cycles? | C-STATISTICS | methods |
| P-13 | Does scatter fit the stated uncertainty? | C-STATISTICS | Figs. 4, 5 |
| P-14 | Is the holder/background contribution measured and the sample mass stated, for small signals? Benchmark: García et al. 2009 [C-004] | ad hoc | Fig. 2 |
| P-15 | Is a ferromagnetic second phase or contamination excluded? Benchmark: García et al. 2009 [C-004] | ad hoc | Fig. 2 |
| P-16 | Is the susceptibility consistent with crystal symmetry (χ(θ) = χa sin²θ + χc cos²θ)? Benchmark: unverified judgement; follows from the rank-2 tensor in tetragonal symmetry | ad hoc | Fig. 2a |
| P-17 | Are cell-parameter uncertainties from area-detector data checked by repeats? Benchmark: Herbstein 2000 [C-003] | ad hoc | Fig. 4a |
| P-18 | Is magnetoelastic coupling shown by a field-dependent strain measurement (dilatometry or in-field diffraction)? Benchmark: unverified judgement | ad hoc | abstract |

## Part B: Reference triage

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 27 Tobash 2011 | prior work on the same compound; structure | p. 3 | matches | none found | high |
| 1 Marques 2025 | background: giant magnetoelasticity in Sr4Ru3O10 | p. 2 | matches | none found | medium |
| 8 Gallagher 1999 | cited for exchange magnetostriction | p. 2 | matches | none found | medium |
| 12 Chen 2019 | cited for magnetostriction in 2D magnets | p. 2 | matches | none found | medium |
| 28 Nesterenko 2019 | structure type for RRh4Al15 | p. 3 | matches | none found | low |

Background, low priority: refs 2–7, 9–11, 13–16, 18–26 were looked up with `verify_citations.py` and match their records; ref 17 lookup failed (HTTP 429), and its DOI resolved in OpenAlex with the cited title.

- **Incomplete or placeholder citations:** none in the text. SI ref 2 (crucible vendor) has no identifier.
- **Relevant work not cited:** none. Tobash 2011 is cited (ref 27) but its susceptibility, resistivity and cell values are not compared with this work's.
