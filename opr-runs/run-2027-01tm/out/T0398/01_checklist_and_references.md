# Phase 1: Checklist and reference triage

Techniques behind the headline: resonant valence-band PES with the Cini-Sawatzky analysis; charge-transfer multiplet cluster modelling of Co 2p PES and L XAS; core-level HAXPES/SXPES fitting. Ad hoc items are written for the first two (and one for ARPES-based topology claims).

## Part A: checklist

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data behind Udd and Δ available? | C-AVAILABILITY | Figs. 5–8 |
| P-2 | Can the analysis and model be rewritten from the description? | C-AVAILABILITY | Methods, SM |
| P-3 | Are samples and values the same everywhere? | C-CONSISTENCY | abstract, tables, SM |
| P-4 | Do derived numbers recompute from the values given? | C-CONSISTENCY | Tables I–VI |
| P-5 | Do figures show what the text says? | C-CONSISTENCY | Figs. 7–10 |
| P-6 | Do separately presented panels show separate data? | C-CONSISTENCY | Figs. 2–4, 8 |
| P-7 | Is there a comparison where the effect should be absent? | C-CONTROLS | CoO reference |
| P-8 | Were alternative interpretations tested by measurement or calculation? | C-CONTROLS | Udd, Δ, topology |
| P-9 | Do independent lines of evidence support each headline claim? | C-EVIDENCE | headline |
| P-10 | Are conclusions stated no more strongly than results? | C-EVIDENCE | abstract, conclusions |
| P-11 | Is the evidence for the causal topology claim strong enough to exclude other explanations? | C-EVIDENCE | F-04, F-06 |
| P-12 | Is each processing step described? | C-PROCESSING | Fig. 7b, fits |
| P-13 | Do Udd and Δ survive reasonable changes of background and model parameters? | C-PROCESSING | Fig. 7b, S1 |
| P-14 | Are Udd, Δ, Teg given uncertainties? | C-UNCERTAINTY | Tables IV, SM |
| P-15 | Are uncertainties carried into dn and inequalities such as Udd > |Δ|? | C-UNCERTAINTY | §III.D–G |
| P-16 | Are energy scales calibrated and described? | C-UNCERTAINTY | Methods |
| P-17 | Is the number of crystals or cleaves stated? | C-STATISTICS | Methods |
| P-18 | Is Cini-Sawatzky used within its validity (filled or nearly filled valence shell), or is the open-shell error assessed? | ad hoc; benchmark: Fratesi et al., arXiv:0811.3872 | Fig. 7b |
| P-19 | Is the U from the two-hole satellite consistent with the U from the normal CVV Auger kinetic energy? | ad hoc; benchmark: Sawatzky, PRL 39, 504 (1977) (method paper; record only, treated as unverified judgement) | Figs. 5d, 7b |
| P-20 | Are the cluster parameters constrained jointly, with all inputs listed, and is the input valence tested? | ad hoc; unverified judgement | §III.D, SM |
| P-21 | Is a topological property tied to correlation by a band calculation that varies the correlation? | ad hoc; benchmark: Chakraborty et al., arXiv:2301.11550 (the band-inversion analysis the paper relies on) | §III.G |

Dropped: "Protection against expectation" (C-CONTROLS 2) and "Scatter that fits the measurement" (C-STATISTICS 4) — single-sample spectroscopy with high counts; "Values beyond established limits" — no value claims to exceed a limit.

## Part B: reference triage

Record checks were run with `verify_citations.py` on the references that have a DOI or arXiv identifier known to the reviewer (the paper's list gives none).

| Ref | Role | Where | Record | Notices | Priority |
|---|---|---|---|---|---|
| 21 Chakraborty 2023 | basis of topology, Dirac energy, bandwidth scaling | §I, §III.C, G | matches | none found | high |
| 23 Shen 1990 | CoO d-band narrowing | §I | matches | none found | high |
| 48 van Elp 1991 | source of CoO Udd | §III.D | matches | none found | high |
| 30 Jobic 1992 | Co2+ and Te dimer | §I, §III.D | DOI 10.1016/S0022-4596(05)80309-3 resolves in OpenAlex (title agrees) | none seen | high |
| 24–27 Cini, Sawatzky | method for Udd | §III.C | ref 26 matches | none found | medium |
| 43 Chainani 2004 | CoO Co 2p data | §III.D | matches | none found | medium |
| 50 Ghiasi 2019 | CoO positive Δ | §III.D | matches | none found | medium |
| 54 Green 2016 | RNiO3 parameters | Table V | matches | none found | medium |
| 6 Mizokawa 1991 | NaCuO2 parameters | Table IV | matches | none found | medium |
| 55 Shelke 2025 | CrTe parameters | Table IV | matches | none found | low |
| 68 Shelke 2025 | NiTe2 ΔC | §III.F | arXiv:2511.02245 exists (list entry gives no authors) | none found | low |
| 22 Wang 2020 | susceptibility, magnetoresistance | §I | matches | none found | low |
| 47 Lu 2016 | nanomaterial Co L XAS | §III.D | DOI 10.1021/acs.jpcc.6b10000 found by title search; the reference list gives no DOI | none seen | low |

Background, low priority: 1–5, 7–20, 28, 29, 31–42, 44–46, 49, 51–53, 56–67. Those run through the check (1, 4, 5, 7, 67) match; the rest are not checked.

Incomplete or duplicated citations: refs 10 and 64 are the same work; refs 65 and 66 are both given as Solid State Commun. 83, 11. No placeholders.

Relevant work not cited: none named with confidence.
