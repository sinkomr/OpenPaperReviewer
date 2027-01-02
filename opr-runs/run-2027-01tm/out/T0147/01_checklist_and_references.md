# 01 Checklist and references

## Part A: Checklist

Core cards: all seven apply. Dropped as not applicable: blinding/randomization part of C-CONTROLS §2 (single-device physics measurement; analysis pre-specification is kept).

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and analysis code available, or described well enough to repeat? | C-AVAILABILITY | whole paper |
| P-2 | Do headline quantities carry uncertainties with stated origin, and are lever arm, DAC step and fit errors carried through? | C-UNCERTAINTY | Figs. 4–6 |
| P-3 | Is there a control in which each effect should be absent (low-visibility flux with injection off; Al device under same conditions)? | C-CONTROLS | Fig. 6; p. 8 |
| P-4 | Is every ordinary alternative to the parity and topological readings tested by a measurement? | C-CONTROLS | Secs. 2–4 |
| P-5 | Are thresholds, fits and level classification stated and shown to be robust? | C-PROCESSING | Figs. 5, 6 |
| P-6 | Does tier-3 evidence exclude ordinary explanations, with more than one line of evidence? | C-EVIDENCE | abstract, Sec. 5 |
| P-7 | Does each abstract and conclusion statement trace to a result of the same scope? | C-EVIDENCE | pp. 1, 8–9 |
| P-8 | Do any quoted values exceed established limits or earlier records, and is this accounted for? | C-EVIDENCE | τ_Z, ∆T, E_M |
| P-9 | Are samples and values the same everywhere, and do derived numbers recompute? | C-CONSISTENCY | whole paper |
| P-10 | Does each figure show what the text says, with separate panels showing separate data? | C-CONSISTENCY | Figs. 2–6 |
| P-11 | Are the number of devices, wires, traces and events stated, with selection rules? | C-STATISTICS | Figs. 3–6 |
| P-12 | Does the scatter (dwell histogram) agree with the fitted distribution? | C-STATISTICS | Fig. 6(e) |
| P-13 | TGP: are the gap map, both-junction zero-bias data, cutter settings and lever arm shown for the region claimed? | ad hoc [C-002] | Fig. 3 |
| P-14 | rf spectroscopy: is the E_M resolution demonstrated (error budget, null or injected-offset test) and not only estimated? | ad hoc [C-003] | Figs. 4, 5 |
| P-15 | Parity lifetime: is the dwell distribution tested for goodness of fit, with censoring handled and field and temperature stated? | ad hoc [C-001] | Fig. 6(d,e) |
| P-16 | Interferometry: is the flux period compared with h/2e and h/e from the loop area? | ad hoc [C-003] | Fig. 6(b) |

Techniques used: DC transport/TGP, SdH and Hall characterization, TEM, rf dispersive spectroscopy, interferometric parity time traces. Ad hoc items were written for TGP, rf spectroscopy, parity-lifetime statistics and interferometry.

## Part B: Reference triage

Record check by `verify_citations.py` on the 46 references with an identifier taken or added for lookup. Year-only mismatches arise where the entry cites the journal year and the arXiv record carries the preprint year; old-style arXiv ids of [2] and [5] failed on lookup because the text extraction dropped a hyphen. The script reported no notices. Phase 7 found one in Crossref: a publisher correction (2024-03-29) to [60].

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [59] Aghaee et al. 2025, tetron lifetimes | Al baseline (τ_Z, E_M), τ_X scaling | pp. 1, 2, 4, 7–9 | matches | high |
| [60] Aghaee et al. 2023, TGP | basis of method; Al gap and region baseline | pp. 1, 3, 4 | matches (year differs: preprint) | high |
| [61] Aghaee et al. 2025, single-shot parity | Al baseline; C_Q model | pp. 1, 5, 7, 8 | matches (year differs: preprint) | high |
| [78] Zimmerman et al. 2026, SdH | source of α and analysis | pp. 2, 3 | matches | medium |
| [53] Kanne et al. 2021 | Pb islands 2e-periodic | pp. 1, 2 | matches | medium |
| [62] Aumentado 2004; [68] Barends 2011; [89] Wilson & Prober 2004 | support for "higher gap suppresses quasiparticle generation" | p. 8 | match (year of [68] as preprint) | medium |

Background, low priority (record checked where an identifier exists, otherwise not checked): [1]–[52], [54]–[58], [63]–[67], [69]–[77], [79]–[88].

Incomplete or placeholder citations: none seen.

Relevant work not cited: none named.
