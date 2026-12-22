# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques used: ToF-ERDA (items written), NDP (items written), DC biasing of a thin-film cell (items written), ion-beam sputtering (no item).

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the profiles available? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is the analysis (depth scale, 9.3%) described well enough to repeat? | C-AVAILABILITY 2 | pp. 4-5 |
| P-3 | Do the 9.3%, the Li totals and the charge carry uncertainties? | C-UNCERTAINTY 1 | p. 5 |
| P-4 | Are calibration and model uncertainties carried through? | C-UNCERTAINTY 2 | p. 5 |
| P-5 | Is each instrument's calibration described? | C-UNCERTAINTY 3 | p. 4 |
| P-6 | Is there a control in which the effect should be absent? | C-CONTROLS 1 | Fig. 3 |
| P-7 | Were steps taken against expectation (order, blinding)? | C-CONTROLS 2 | Fig. 3 |
| P-8 | Are the ordinary alternatives tested by measurement? | C-CONTROLS 3 | pp. 6-8 |
| P-9 | Are the processing steps described? | C-PROCESSING 1 | Figs. 2, 3 |
| P-10 | Are raw spectra shown, and is the result robust to processing? | C-PROCESSING 2, 3 | Figs. 2, 3 |
| P-11 | Is the evidence for the tier-3 claims strong enough? | C-EVIDENCE 1 | abstract |
| P-12 | Is there an independent second line of evidence for the redistribution? | C-EVIDENCE 2 | Fig. 3 |
| P-13 | Do the conclusions match the results? | C-EVIDENCE 3 | abstract, p. 8 |
| P-14 | Does any value lie beyond an established limit? | C-EVIDENCE 4 | p. 5 |
| P-15 | Are samples and values the same everywhere? | C-CONSISTENCY 1 | Figs. 2, 3; NDP |
| P-16 | Can the derived numbers be recomputed? | C-CONSISTENCY 2 | p. 5 |
| P-17 | Do the figures show what the text says? | C-CONSISTENCY 3 | Figs. 2, 3 |
| P-18 | Do separate measurements show different data? | C-CONSISTENCY 4 | Fig. 3 |
| P-19 | Is the number of independent samples stated? | C-STATISTICS 1 | whole paper |
| P-20 | Are effect sizes given with intervals, and analysis choices disclosed? | C-STATISTICS 2, 3 | p. 5 |
| P-21 | Is the scatter what the measurement should give? | C-STATISTICS 4 | Fig. 3 |
| P-22 | Is the Li depth resolution at the buried interface stated, and is it finer than the effect? | ad hoc; benchmark ref. [13] (C-001) | Figs. 2, 3 |
| P-23 | Is beam damage or beam-driven Li motion assessed? | ad hoc; benchmark ref. [13] (C-001) | p. 6 |
| P-24 | Do heavier-element profiles stay fixed under bias, as a check on the depth scale? | ad hoc; benchmark Zhu et al. (C-002) | Fig. 3 |
| P-25 | Does the ERDA integral agree with the NDP areal density? | ad hoc; unverified judgement, follows from the paper's own normalisation | p. 5 |
| P-26 | Was the current or charge measured with the profile? | ad hoc; benchmark Katzenmeier et al. (C-003) | p. 5 |

No core item was dropped.

## Part B: Reference triage

Records were looked up with `verify_citations.py` (Crossref) or a Crossref title search. No notice was reported on any of them.

| Ref. | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [13] Mathayan 2021 | one of several supports for ToF-ERDA depth resolution | p. 3 | matches (article number 125306 missing) | none found | high |
| [6] Swift and Qi 2019 | theoretical basis for space charge | p. 2 | matches | none found | medium |
| [7] Zhukovskii 2006 | theoretical basis for the capacitive/battery transition | pp. 2-3 | matches | none found | medium |
| [14] Hong 1997, [15] Dobrovodský 2026, [16] Noga 2017 | method: ToF-ERDA | pp. 3, 4 | match | none found | medium |
| [8]-[12] | method: NDP | p. 3 | match ([11] looked up in Phase 7, doi:10.1080/10420150.2019.1701471) | none found | medium |
| [23] Schäfer and Weitzel 2018 | theoretical basis for site energies | p. 7 | matches | none found | medium |

Background, low priority: [1]-[5], [17]-[22]. All match by record. [1] is printed without its venue (Nature Energy 10, 1301-1302).

**Incomplete citations.** [1] has no venue; [13] has no article number.

**Relevant work not cited.**
- Zhu et al., ACS Nano (2025) (C-002): operando nuclear reaction analysis and Kelvin probe of Li redistribution at a buried LPO/LCO interface. It bears directly on the novelty statement on p. 3.
- Tsuchiya et al., Adv. Mater. Interfaces (2019) (C-004): ion-beam (ERD and RBS) Li profiling around the LiCoO2/LATP interface of a solid-state battery.
- Katzenmeier et al., Adv. Mater. (2021) (C-003): bias-dependent accumulation and depletion layers in a solid Li electrolyte between −1 and 1 V.
- Wang et al., Nat. Commun. (2020) (C-005): in-situ DPC-STEM of Li-ion accumulation at a LiCoO2/Li6PS5Cl interface.
- Nomura et al., Angew. Chem. (2019) (C-006): Li-ion and potential profiles of a space-charge layer at a Cu/solid-electrolyte interface.
