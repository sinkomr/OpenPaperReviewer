# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: pressure-cell magnetotransport; tensor inversion to σxx; Hikami–Larkin–Nagaoka (HLN) fitting; dephasing-exponent analysis. Ad hoc items cover the last two.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the results available? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY | p. 4 |
| P-3 | Do headline quantities carry uncertainties, with their origin? | C-UNCERTAINTY | Figs. 3, 4 |
| P-4 | Are uncertainties carried into p, D, τφ, E_SO? | C-UNCERTAINTY | pp. 6, 9–10 |
| P-5 | Are pressure, temperature and field calibrated? | C-UNCERTAINTY | p. 3 |
| P-6 | Is there a control where the effect should be absent? | C-CONTROLS | Figs. 2, 4 |
| P-7 | Are ordinary alternatives tested by measurement? | C-CONTROLS | pp. 6–9 |
| P-8 | Is every processing step described? | C-PROCESSING | Figs. 1, 2 |
| P-9 | Do conclusions survive reasonable processing choices? | C-PROCESSING | fit window |
| P-10 | Is evidence in proportion to tier-3 claims? | C-EVIDENCE | abstract |
| P-11 | Do independent measurements support headlines? | C-EVIDENCE | whole paper |
| P-12 | Do conclusions match specific results? | C-EVIDENCE | pp. 8–10 |
| P-13 | Do values lie beyond established limits? | C-EVIDENCE | σ, α, τ |
| P-14 | Same samples and values everywhere? | C-CONSISTENCY | Figs. 1–4, text |
| P-15 | Can derived numbers be recomputed? | C-CONSISTENCY | pp. 9–10 |
| P-16 | Do figures show what the text says? | C-CONSISTENCY | Figs. 1e, 2, 4c |
| P-17 | Do separate panels show separate data? | C-CONSISTENCY | Figs. 1, 2 |
| P-18 | Number of independent samples stated? | C-STATISTICS | p. 3 |
| P-19 | Are conclusions based on effect sizes with intervals? | C-STATISTICS | Fig. 4c |
| P-20 | Are analysis choices disclosed? | C-STATISTICS | p. 4 |
| P-21 | Is the scatter consistent with the measurement? | C-STATISTICS | Figs. 2, 3 |
| P-22 | Is the diffusive condition (mean free path and τ much shorter than Lφ and τφ) met? | ad hoc (Lu, Shi, Shen [34]) | Eq. (1), p. 9 |
| P-23 | Are saturation sources (magnetic impurities, heating) excluded before reading an exponent? | ad hoc (Pierre et al., PRB 68, 085413) | Figs. 3, 4c |
| P-24 | Is the assumed dimensionality of dephasing tested? (quasi-1D gives τφ ∝ T^-2/3) | ad hoc (Pierre et al.) | p. 4, Fig. 3 |

No core-card item was dropped.

## Part B: Reference triage

Record check: the 35 references with a DOI (from the Crossref record of the published article) were checked with `verify_citations.py`; all 35 matched (first author, year); titles are not printed in the reference list. No notice was reported. Ref. 30 is "to be reported elsewhere" and has no record.

| Ref | Role | Where | Priority |
|---|---|---|---|
| 4, 5 | sole support: theory predicts suppressed p | pp. 2, 5 | high |
| 18 | sole support: gapless QPT at 1.2 GPa; source of vF | pp. 2, 7, 9 | high |
| 21 | prior WAL and in-plane-field cusp | pp. 3–4 | high |
| 24 | SOC 1–2 meV | p. 4 | high |
| 28, 29 | theoretical basis of quantum-critical scenario | p. 7 | high |
| 36 | key number τtr | p. 9 | high |
| 31 | alternative scenario (mass gap) | p. 9 | medium |
| 34 | WAL–WL crossover with mass | p. 9 | medium |
| 15 | earlier WAL report | p. 2 | medium |
| 19, 20 | standard exponents 1/2, 3/4 | p. 2 | medium |
| 22, 27 | HLN and graphene theory | p. 4 | medium |
| 30 | AHE scaling | pp. 8–9 | medium |
| 35 | vF | p. 9 | medium |
| 3, 6–7 | QCP theory | p. 2 | low |
| 1, 2, 8–14, 16, 17, 23, 25, 26, 32, 33 | background | — | low (records match) |

- **Incomplete citations:** ref. 30 (unpublished).
- **Relevant uncited work:** D. Liu et al., Phys. Rev. Lett. 116, 226401 (2016), reports transport in the same compound across the same transition, calls it first order, and discusses Dirac-phase coexistence near Pc.
