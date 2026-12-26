# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: ac Josephson effect (Shapiro steps) with dc I-V, dV/dI and dI/dV; current annealing and superconducting-diode operation; R(T); cross-sectional TEM; RCSJ-type simulation. Ad hoc items are written for Shapiro-step spectroscopy and for the simulation. No core card was dropped.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results available? | C-AVAILABILITY | p. 17 |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY | Fig. 2g-i |
| P-3 | Is there an uncertainty on each headline quantity? | C-UNCERTAINTY | step voltages |
| P-4 | Is the voltage measurement chain and its calibration described? | C-UNCERTAINTY | p. 16 |
| P-5 | Is there a control in which the effect should be absent, under matched conditions? | C-CONTROLS | Fig. 1c, ED Table 2 |
| P-6 | Is each ordinary alternative tested by measurement? | C-CONTROLS | pp. 7, 9, 13 |
| P-7 | Were selection and exclusion rules stated? | C-PROCESSING, C-STATISTICS | Fig. 2g-h |
| P-8 | Are raw data shown, and do features survive processing choices? | C-PROCESSING | Figs. 2, 3 |
| P-9 | Do samples, values and units agree everywhere, and recompute? | C-CONSISTENCY | whole paper |
| P-10 | Do figures carry correct axes, units and labels? | C-CONSISTENCY | Figs. 3e, 4, ED |
| P-11 | Is the evidence in proportion to a tier-3 claim, with independent lines? | C-EVIDENCE | H1-H3 |
| P-12 | Number of independent devices behind each statement? | C-STATISTICS | pp. 6, 15 |
| P-13 | Do protections against expectation exist (selection of devices, cool-downs)? | C-CONTROLS | devices |
| P-14 | Are fractional steps of an ordinary 2e junction (thirds, from trapped vortices, parallel paths, higher harmonics) excluded? | ad hoc; benchmark: the authors' own fractional-step study [25] (C-001) | pp. 9-15 |
| P-15 | Is the current-phase relation used for comparisons correct for the stated limit? | ad hoc; benchmark: Agraït et al., Phys. Rep. review, Eq. 70 (C-002) | p. 3 |
| P-16 | Are junction parameters (Jc, size against Josephson depth, damping, drive against plasma frequency) given and comparable between test and control? | ad hoc; benchmark: [25] (C-001), which invokes junction size and Jc | ED Table 1 |
| P-17 | Are simulation parameters and equations stated? | ad hoc (unverified judgement: ordinary modelling practice) | Fig. 4g, ED Fig. 6 |

## Part B: Reference triage

All records with DOIs were checked with `verify_citations.py`: the 35 entries looked up match. Ref. 15 duplicates ref. 8 (same DOI). Ref. 8/15 carries a publisher correction (doi:10.1038/s41567-024-02491-3); the notice was not opened beyond its record (C-009). The paper uses ref. 8 as background on harmonics, and no verdict rests on it.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [25] Zhu et al., NSR 2026 | prior fractional steps; trapped-flux comparison | pp. 9, 11, 14, 15 | matches | high |
| [9] Golubov et al., RMP 2004 | CPR theory basis | p. 3 | matches | high |
| [17] Can et al., Nat. Phys. 2021 | 4e lowest order in twisted cuprates | pp. 4, 14 | matches | high |
| [22] Zhu et al., PRB 2023 | fabrication, optimal-doping comparison | pp. 6, 15 | matches | medium |
| [27] Wang et al., Nat. Phys. 2026 | annealing and diode response | pp. 11, 14 | matches | medium |
| [28] Ge et al., PRX 2024 | charge-6e temperature window | p. 13 | matches | medium |
| [26] Early et al., PRB 1994 | cited both for parallel junctions and as "our previous works" | pp. 9, 16 | matches | medium |

Background, low priority (records match): [1]-[8], [10]-[16], [18]-[21], [23], [24], [29]-[36].

Incomplete or wrong citations: data-availability DOI is a placeholder (p. 17); ref. 26 is cited for the authors' own fabrication procedure.

Uncited work: none named.
