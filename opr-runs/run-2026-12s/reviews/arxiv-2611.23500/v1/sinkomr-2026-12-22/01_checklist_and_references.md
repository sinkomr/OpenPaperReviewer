# Checklist and reference triage

## Part A: Checklist

| Item | Source | Question | Applies to |
|---|---|---|---|
| P-1 | C-AVAILABILITY 1 | Are data for main results available and identified? | Data availability |
| P-2 | C-AVAILABILITY 2 | Is the analysis reproducible from code or description? | Methods |
| P-3 | C-CONSISTENCY 1 | Same samples and values everywhere? | whole paper |
| P-4 | C-CONSISTENCY 2 | Do derived numbers follow from their inputs? | pp. 15, 46 |
| P-5 | C-CONSISTENCY 3 | Do figures show what the text says? | Figs. 1, 2, 5, S2, S5, S13 |
| P-6 | C-CONSISTENCY 4 | Do separate measurements show separate data? | Figs. 2, S2, S10, S12 |
| P-7 | C-CONTROLS 1 | Is there a comparison sample without the effect, measured the same way? | furnace control |
| P-8 | C-CONTROLS 3 | Are ordinary alternatives tested by measurement? | impurity, disorder, strain |
| P-9 | C-EVIDENCE 2 | More than one independent line for each headline? | headline claims |
| P-10 | C-EVIDENCE 3 | Conclusions no stronger than results? | Abstract, Conclusions |
| P-11 | C-EVIDENCE 4 | Any value beyond established limits? | τ0, χm |
| P-12 | C-PROCESSING 1, 3 | Processing described and robust (phonon subtraction, fits)? | INS, fits |
| P-13 | C-PROCESSING 2 | Raw data shown or available? | Data availability |
| P-14 | C-STATISTICS 1 | Number of independent samples stated for each result? | Methods |
| P-15 | C-STATISTICS 4 | Scatter consistent with quoted errors? | Fig. 5, S7 |
| P-16 | C-UNCERTAINTY 1, 2 | Uncertainties stated and carried through, including model choice? | θ, µeff, Γ2, ξ |
| P-17 | C-UNCERTAINTY 3 | Calibration described? | SQUID, IRF, vanadium |
| P-18 | ad hoc (AC susceptibility) | Is the frequency shift quantified (ΔTf/(Tf Δln ω)) and are fitted τ0, Ea physical? Benchmark: Topping and Blundell 2019 [C-014]. | Figs. 2, S7 |
| P-19 | ad hoc (AC susceptibility) | Are frequencies compared at equal drive amplitude, with instrumental χ'' excluded? Benchmark: unverified judgement. | Methods p. 22 |
| P-20 | ad hoc (Rietveld) | Do nested models with more parameters fit no worse, and are chemically motivated disorder models all tested? Benchmark: McCusker et al. 1999, abstract only, so unverified judgement [C-016]. | Tables S2, S3 |
| P-21 | ad hoc (powder INS) | Is absence of magnetic Bragg intensity shown from elastic data? Benchmark: unverified judgement. | D-02 |

Techniques with ad hoc items: AC susceptibility, Rietveld refinement, powder inelastic neutron scattering. SEM got none (not central). All core cards apply; C-CONTROLS 2 (blinding) is dropped as not applicable to these measurements.

## Part B: Reference triage

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| [24] Ueda 1997 | conventional TS, TN; θ comparison | pp. 2-9 | matches | medium |
| [25] Reehuis 2003 | conventional synthesis, magnetic Bragg peaks | pp. 3, 4 | matches | medium |
| [26] Lee 2004 | only furnace INS comparison | p. 16 | matches | high |
| [39] Pohle and Shannon | phase diagram for interpretation | p. 15 | year differs (cited 2026; record 2025) | medium |
| [48] Ebbinghaus 2004 | CVT crystals: same behaviour | pp. 3, 6, 10 | matches | high |
| [60] Oka 1993 | VO2 is non-magnetic below its transition | pp. 6, 9 | matches | high |
| [67] Pohle and Jaubert 2023 | Husimi ansatz for θ | pp. 9, 44 | matches | medium |
| [72] Plumb 2019 | NaCaNi2F7 analogy | p. 16 | matches | medium |
| [22] Syzranov and Ramirez 2022 | alternative freezing mechanism | p. 17 | matches | medium |
| [49] Shrivastava 2020 | sol-gel samples | pp. 3, 34 | matches | low |
| [66] Nishiguchi 2002 | µeff, J comparison | p. 9 | matches | low |

Background, low priority: all other references. Record check with verify_citations.py: 71 matched on the first pass and 7 lookups that failed with HTTP 429 ([5], [8], [17], [34], [51], [70] and [22]) matched when retried. Differences: [28] year (cited 2015, record 2016) and [39] year. [56] and [59] are books without identifiers: not checked. Retraction notices were checked only where the record source reports them; none seen.

Incomplete or placeholder citations: none found. Uncited work a reader would expect: none named.
