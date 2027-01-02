# Checklist and reference triage

Techniques central to the headline: layer-resolved capacitance, nanoSQUID-on-tip magnetometry, low-temperature transport (superconductivity and Pauli-limit comparison). Ad hoc items were written for all three. Hartree and Hartree-Fock modelling is supporting and covered by core cards.

## Part A: Checklist

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available, with enough analysis detail to repeat it? | C-AVAILABILITY | whole paper |
| P-2 | Do the main quantities carry uncertainties, carried into derived values (c0/c, ε⊥, T_c, m)? | C-UNCERTAINTY | pp. 3-8, S6 |
| P-3 | Is each instrument's calibration described (capacitance offsets and c, SQUID scale)? | C-UNCERTAINTY | Methods |
| P-4 | Is there a comparison where the effect should be absent? | C-CONTROLS | Figs. 2-4, S8 |
| P-5 | Are ordinary alternatives tested by measurement for each headline interpretation? | C-CONTROLS | Figs. 2-4 |
| P-6 | Are processing steps described (offset subtraction, gate-modulation contrast, derivatives)? | C-PROCESSING | Methods, Fig. 4d |
| P-7 | Is the strength of evidence in proportion for the tier-3 claim? | C-EVIDENCE | D = 0 picture |
| P-8 | Does more than one independent measurement support each headline claim? | C-EVIDENCE | abstract |
| P-9 | Do conclusions match the results in scope? | C-EVIDENCE | abstract, discussion |
| P-10 | Do samples, values and labels agree across text, captions and figures? | C-CONSISTENCY | whole paper |
| P-11 | Can quoted numbers be recomputed? | C-CONSISTENCY | pp. 3-9 |
| P-12 | Do separate panels show separate data? | C-CONSISTENCY | figures |
| P-13 | Number of independent devices behind each result? | C-STATISTICS | Devices 1-3 |
| P-14 | Is the capacitance scale fixed independently of the effect it is used to show? | ad hoc (capacitance; four-plate model, unverified judgement) | p. 10 |
| P-15 | Is spin magnetization separated from in-plane orbital and background signals? | ad hoc (SQUID; unverified judgement) | Fig. 2e |
| P-16 | Does each superconducting pocket show T dependence, nonlinear V-I and small-B⊥ suppression? | ad hoc (transport; benchmark: Kumar et al., arXiv:2507.18598) | Figs. 3, 4, S6, S7 |
| P-17 | Is the Pauli ratio formed from a stated T_c with B_p = 1.86 T_c and g = 2? | ad hoc (transport; benchmark: Yang et al., arXiv:2510.10873) | Figs. 3, S6 |

No core card was dropped. "Protection against expectation" (randomization, blinding) does not apply to gate-map transport and was dropped within C-CONTROLS.

## Part B: Reference triage

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 20 (Kumar et al.) | comparison; prior dual-surface superconductivity; residual resistance | intro, p. 5 | matches | none found | high |
| 3 (Shi et al.) | prior work on thick RG | intro | matches | none found | high |
| 16 (Holleis et al.) | benchmark for Curie temperature | p. 5 | matches | none found | high |
| 23, 24, 25 | basis for surface states at large N | abstract, intro | match | none found | high (24, 25) |
| 6 | comparison, spin-polarized triplet superconductor | p. 6 | matches | none found | high |
| 7, 22 | comparison, field-enhanced superconductivity | p. 6 | match | none found | medium |
| 19, 21 | prior hexalayer superconductivity | intro | 19 matches; 21: arXiv record now has a different title and first-listed author (later version retitled), identifier correct | none found | medium |
| 41 | DOS comparison | p. 3 | matches | none found | medium |
| 42, 44, 46, 30, 31, 52 | background or method | intro, pp. 3-8 | match | none found | low |

Other references (background, low priority): 1, 2, 4, 8-15, 17, 26-29, 32-40, 43, 45, 47-51, 53-65: not checked, except ref 5 (record matches; carries a published correction, doi:10.1038/s41586-021-04181-z; no claim leans on it).

Incomplete or placeholder citations: none found. Refs 10, 13, 14 give no volume and "1" as page (advance-online form).

Relevant work not cited: none that changes a verdict. Kumar et al., "Pervasive spin-triplet superconductivity in rhombohedral graphene" (arXiv:2511.16578), field-induced superconductivity in a heptalayer, is near-simultaneous and related.
