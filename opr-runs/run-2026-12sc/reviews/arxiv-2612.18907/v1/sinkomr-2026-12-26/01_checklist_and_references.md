# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: soft point-contact Andreev-reflection spectroscopy and BTK fitting. Ad hoc items are written for both.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and is the analysis described well enough to repeat? | C-AVAILABILITY | whole paper, S1 |
| P-2 | Do headline quantities carry uncertainties with a stated origin, carried into derived values? | C-UNCERTAINTY | Δ, Tc, ratio |
| P-3 | Is calibration and measurement of dI/dV and temperature described? | C-UNCERTAINTY | Sec. II |
| P-4 | Is there a control where the effect should be absent (above Tc, field)? | C-CONTROLS | Fig. 3a |
| P-5 | Are ordinary alternatives to the Andreev interpretation tested by measurement? | C-CONTROLS | Fig. 2 |
| P-6 | Is each processing step (normalization, fit, derivative) described and robust? | C-PROCESSING | Figs. 2, 3 |
| P-7 | Is the evidence proportionate, with more than one line for headline claims? | C-EVIDENCE | abstract |
| P-8 | Are samples, values and units the same everywhere, and recomputable? | C-CONSISTENCY | Figs. 1–3 |
| P-9 | Do figures show what the text says? | C-CONSISTENCY | Figs. 1–3 |
| P-10 | Is the number of junctions stated and the representative one justified? | C-STATISTICS | Sec. III |
| P-11 | Is the contact shown to be ballistic or diffusive (resistance, size against mean free path, no dips)? Benchmark C-002, C-003 | ad hoc, PCAR | Sec. II, III |
| P-12 | Does the BTK model with the stated parameters reproduce the whole spectrum, amplitude included, and are scale factors disclosed? Benchmark C-003, C-006 | ad hoc, PCAR | Fig. 2b |
| P-13 | Is the junction's own critical temperature determined and used for the gap ratio? Benchmark C-003 (see also C-001 for bulk values) | ad hoc, PCAR | Fig. 3 |
| P-14 | Are Δ, Γ, Z shown to be separately constrained at each temperature? Benchmark unverified judgement | ad hoc, BTK | Fig. 3 |

No core card was dropped. Randomization and blinding (C-CONTROLS 2) do not apply.

## Part B: Reference triage

Record checks used `verify_citations.py` (Crossref records); 14 of the paper's 16 references carry an identifier that was looked up. No notices were returned for any.

| Ref | Role and where cited | Record | Priority |
|---|---|---|---|
| [6] Kim et al., WBe2 | sole source of sample, preparation, Tc values and prior superconductivity (Secs. I–III) | matches | high |
| [10] Daghero and Gonnelli | method basis; "consistent with Andreev reflection" (Secs. II, III) | matches | high |
| [13] Chen, Huang, Chien | cited at the BTK analysis (Sec. III) | matches | medium |
| [9] Blonder, Tinkham, Klapwijk | BTK framework (Secs. I, II) | matches | medium |
| [14] Sheet et al. | junction-specific transport contributions (Sec. III) | matches | high (bears on the dips) |
| [15] Daghero et al. 2023 | same | matches (doi:10.1063/10.0019702) | medium |
| [2] Lim et al. | WB2 pressure superconductivity | matches | low |
| [5] Dee et al. | structure comparison with WB2 | matches | low |

Background, low priority: [1], [3], [4], [8], [9], [12], [16] match their records; [7] Tinkham and [11] Naidyuk and Yanson are books with no identifier, not checked.

Incomplete or placeholder citations: none. A stray "K ." before the period in "near 1 K ." (Sec. III) has no citation where one may have been intended. Ref. [13] is placed where the BTK model itself is named; its subject is series resistance.

Relevant work not cited: none that the review can name for WBe2. Searches in this run found no earlier gap measurement of WBe2.
