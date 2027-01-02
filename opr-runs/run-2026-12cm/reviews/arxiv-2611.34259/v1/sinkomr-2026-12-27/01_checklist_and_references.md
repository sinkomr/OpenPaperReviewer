# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards used: C-AVAILABILITY, C-UNCERTAINTY, C-CONTROLS, C-PROCESSING, C-EVIDENCE, C-CONSISTENCY, C-STATISTICS. No user concerns. Dropped items: blinding and randomisation (C-CONTROLS 2), not applicable to single-device transport sweeps.

Techniques: (i) gate-swept resistance hysteresis as a ferroelectric probe; (ii) angle- and field-dependent magnetotransport with branch-resolved power-law fits. Ad hoc items written for both.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are the data for the main results available? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is the analysis (area integral, fits) described well enough to repeat? | C-AVAILABILITY 2, C-PROCESSING 1 | pp. 2–3 |
| P-3 | Do headline quantities carry uncertainties, carried into derived quantities? | C-UNCERTAINTY 1–2 | Figs. 2–4 |
| P-4 | Are geometry, excitation and thermometry calibrations described? | C-UNCERTAINTY 3 | p. 2 |
| P-5 | Is there a null where the effect should be absent? | C-CONTROLS 1 | Fig. 2b, 4a |
| P-6 | Is every ordinary alternative tested by a measurement? | C-CONTROLS 3 | discussion |
| P-7 | Are unprocessed (unsymmetrised) data shown? | C-PROCESSING 2 | p. 2, S1 |
| P-8 | Do conclusions survive other processing choices (fit form, range)? | C-PROCESSING 3 | pp. 2–3 |
| P-9 | Is the evidence in proportion to each claim; is more than one line used? | C-EVIDENCE 1–3 | abstract, conclusion |
| P-10 | Do any values exceed established limits? | C-EVIDENCE 4 | Figs. 1–4 |
| P-11 | Same samples and values everywhere; do derived numbers recompute; do figures show what the text says; separate data for separate measurements? | C-CONSISTENCY 1–4 | whole paper |
| P-12 | Number of devices and unit of replication; analysis choices disclosed; scatter consistent with noise? | C-STATISTICS 1–4 | Figs. 2–4 |
| P-13 | Is the ferroelectric origin of the gate hysteresis separated from charge trapping or other hysteresis (dual-gate, sweep-rate, range or temperature tests)? | ad hoc; benchmark Fei et al., Nature 560, 336 (2018) (C-001) | Fig. 1d |
| P-14 | Is the in-plane response tested both along and across the current? | ad hoc; benchmark Thoutam et al., PRL 115, 046602 (2015) (C-006) | Fig. 2b |
| P-15 | Is field parity interpreted consistently with Onsager reciprocity? | ad hoc; benchmark Das et al., arXiv:2509.13277 (C-007) | pp. 2, 5 |
| P-16 | Are branch differences judged from the measured ∆R, not from fit coefficients with different units? | ad hoc; unverified judgement | Fig. 3 |
| P-17 | Is the contrast reported also as a fraction of the resistance, to separate it from trivial MR scaling? | ad hoc; unverified judgement | Fig. 2 |

## Part B: Reference triage

Record check by `verify_citations.py` on 58 references with DOIs (all but [51], the supplement): 56 match; [7] gives 2023 where the lookup returns 2022 (online year; the print volume cited is consistent); [53] doi:10.1103/PhysRevB.114.045111 was not found (and the DOI link returned 404 in this run). The lookup reported no retraction or correction notice.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [9] Fei 2018 | basis of FE interpretation | pp. 1, 2, 4 | matches | high |
| [36] Yang 2018 | theory of sliding FE | pp. 1, 2, 4 | matches | high |
| [48] Kim 2024 | sole support: a axis is sliding direction | p. 2 | matches | high |
| [17] de la Barrera 2021 | carrier-density dependence of polarisation (mechanism) | pp. 1, 4 | matches | high |
| [25] Wang 2019 | compensation and MR (mechanism) | p. 4 | matches | high |
| [43] Ye 2025 | BCP magnetoelectric effect | pp. 1, 5 | matches | medium |
| [22] Lai 2021 | sole citation for "ferroelectric vdW semimetal" | p. 1 | matches | medium |
| [3], [12], [59] | higher-order magnetoelectric coupling | p. 5 | match | medium |
| [26] Thoutam 2015 | anisotropic MR, branch analysis | pp. 1, 3 | matches | high |
| [53]–[55] | temperature dependence of MR | p. 3 | [53] not found | medium |
| [35] Linnartz 2022 | CVT growth method | p. 1 | matches | medium |
| [42] Yasuda 2021 | one of [37–42] on nonreciprocal FE in WTe2 | p. 1 | matches | low |
| [15] Wang 2025 | prior field-dependent transport in FE WTe2 | p. 1 | matches | medium |

Background, low priority (record matches, no notice found): [1], [2], [4]–[8], [10], [11], [13], [14], [16], [18]–[21], [23], [24], [27]–[34], [37]–[41], [44]–[47], [49], [50], [52], [56]–[58]. [51] is the unsupplied supplement.

Incomplete or placeholder citations: none. [43] appears after the full stop of a sentence that states an open question (p. 1).

Relevant work not cited: Xiao et al., "Berry curvature memory through electrically driven stacking transitions", Nat. Phys. 16, 1028 (2020), arXiv:1912.01037, which reports the sliding direction (b axis) in Td-WTe2 (C-004).
