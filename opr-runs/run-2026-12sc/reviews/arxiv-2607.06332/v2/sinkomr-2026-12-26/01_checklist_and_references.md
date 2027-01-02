# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards: all seven apply. Items dropped: protection against expectation (C-CONTROLS 2; randomization and blinding do not apply to a single transport measurement) and effect sizes against significance thresholds (C-STATISTICS 2; no tests are used).

Techniques: dilution-refrigerator thermal conductivity (ad hoc items written), field extrapolation with a vortex-state model (ad hoc items written), comparison with specific heat, ARPES and quantum oscillations (core items only).

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and analysis code available or described well enough to repeat? | C-AVAILABILITY | whole paper |
| P-2 | Does each reported quantity carry an uncertainty with its components? | C-UNCERTAINTY | pp. 3–4 |
| P-3 | Are uncertainties, including model assumptions, carried into derived numbers? | C-UNCERTAINTY | Fig. 2, pp. 3–4 |
| P-4 | Are thermometer and geometry calibrations described? | C-UNCERTAINTY | Methods |
| P-5 | Is there a comparison in which the effect should be absent (another doping, sample or compound measured the same way)? | C-CONTROLS | Fig. 3 |
| P-6 | Is each ordinary alternative for the large vF/vΔ tested? | C-CONTROLS | p. 4 |
| P-7 | Are all processing steps (temperature fit, field fit) described? | C-PROCESSING | Figs. 1, 2, 4 |
| P-8 | Do the results survive other fit ranges and forms? | C-PROCESSING | Figs. 1, 2 |
| P-9 | Is evidence for tier-3 claims strong enough to exclude ordinary explanations? | C-EVIDENCE | pp. 4–5 |
| P-10 | Does more than one independent measurement support each headline claim? | C-EVIDENCE | abstract |
| P-11 | Do conclusions go no further than results? | C-EVIDENCE | Conclusion |
| P-12 | Does any value lie beyond established limits or best values, and is it accounted for? | C-EVIDENCE | Fig. 3 |
| P-13 | Are samples and values consistent throughout? | C-CONSISTENCY | whole paper |
| P-14 | Can quoted derived numbers be recomputed? | C-CONSISTENCY | pp. 3–4 |
| P-15 | Do figures show what the text says? | C-CONSISTENCY | Figs. 1–4 |
| P-16 | Are separate measurements shown by separate data? | C-CONSISTENCY | Figs. 1, 4 |
| P-17 | Is the number of samples stated and sufficient? | C-STATISTICS | Methods |
| P-18 | Are analysis choices disclosed? | C-STATISTICS | pp. 2–3 |
| P-19 | Is the scatter in keeping with the measurement? | C-STATISTICS | Fig. 1 |
| P-20 | Is the scattering level shown to lie in the universal limit for Eq. 1? Benchmark: C-002 (Durst and Lee), C-003 (Taillefer et al.) | ad hoc | p. 3 |
| P-21 | Is the B → 0 extrapolation shown to be insensitive to the vortex-state model and its regime (dirty or clean)? Benchmark: C-007 (Kübert and Hirschfeld) | ad hoc | Fig. 2 |
| P-22 | Is electron–phonon decoupling excluded or modelled where κ0 is extracted, with contact quality reported? Benchmark: C-010 (Smith et al.) | ad hoc | Appendix |
| P-23 | Is the gap slope vΔ obtained independently, or an assumption for it stated, before a large vF/vΔ is assigned to extra nodes? Benchmark: C-006 (Sutherland et al.) | ad hoc | p. 4 |

## Part B: Reference triage

Record checks were run with verify_citations.py on DOIs supplied by the reviewer (the paper prints none, except for Ref. 56). Where a supplied DOI returned no or a different record, the reference is marked not checked: that reflects the lookup, not the paper.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| 3 | basis of Eq. 1 | p. 1 | matches | none | high |
| 4 | universality against scattering | pp. 1, 3 | matches | none | high |
| 8 | YBCO comparison, method | pp. 2–4 | matches | none | high |
| 21 | specific heat, second leg of the argument | pp. 1–5 | matches | none | high |
| 24 | cleanliness, same sample, vF | pp. 2–3 | not checked (no DOI supplied; arXiv copy opened) | none seen | high |
| 27 | field-dependence model | p. 3 | matches | none | high |
| 32 | universality against scattering | p. 3 | matches | none | high |
| 34 | YBCO comparison values | pp. 3–4 | matches (preprint title differs) | none | high |
| 35 | Hg1201 ARPES comparison | p. 3 | matches | none | high |
| 26 | decoupling model | pp. 3, 5 | matches | none | medium |
| 14 | pocket mass | pp. 1, 4 | matches | none | medium |
| 15 | Nernst, reconstruction | pp. 2–4 | matches | none | medium |
| 36 | Bi2212 comparison | p. 3 | matches | none | medium |
| 44 | "shortest" CDW correlation length | p. 4 | matches | none | medium |
| 31 | quantum oscillations in Hg1201 | pp. 3–4 | not checked (arXiv preprint opened) | none seen | medium |
| 46, 47 | YBCO specific heat | p. 4 | matches | none | medium |
| 52 | Yamaji effect | p. 4 | matches | none | medium |
| 54 | quantum oscillations | p. 4 | not checked by identifier (arXiv preprint opened) | none seen | low |

Background, low priority: 1, 2, 5, 6, 7, 9, 10, 11, 12, 13, 16, 17, 18, 20, 23, 25, 28, 29, 30, 33, 37, 39, 40, 41, 42, 43, 45, 48, 49, 50, 51, 53, 55, 56, 57 (records that resolved match; Ref. 50 carries a correction, doi:10.1073/pnas.2510049122, on which no claim here rests; Ref. 55 is printed as 2026 and its arXiv record is 2025). Not checked: 19, 22, 38.

Incomplete or placeholder citations: none seen. Ref. 33 lacks a volume number.

Relevant work not cited: M. Le Tacon et al., Nature Physics 2, 537 (2006) (C-008), Raman scattering on Hg1201 reporting that the nodal energy scale falls with Tc on underdoping. A reader would expect it because it bears directly on vΔ in this compound.
