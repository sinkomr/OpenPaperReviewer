# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: (a) LN2 cryostat boil-off modelling and weighing; (b) Josephson-junction transport with A–H analysis; (c) dc-SQUID V–Φ and noise measurement. Ad hoc items were written for all three. No core card was dropped.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available in a form a reader can use? | C-AVAILABILITY | p. 9 |
| P-2 | Do headline quantities carry uncertainties, carried into derived values? | C-UNCERTAINTY | 224 h, 41.5 fT, neff, Ic |
| P-3 | Are scale, field and effective-area calibrations described? | C-UNCERTAINTY | 2.4–2.6 |
| P-4 | Is there a control or baseline for each effect claimed (e.g. noise outside the Dewar)? | C-CONTROLS | 3.4, 4 |
| P-5 | Are ordinary alternatives tested by measurement? | C-CONTROLS | 3.2–3.4 |
| P-6 | Is every processing step (offset shifts, stitching, smoothing, temperature re-anchoring) described? | C-PROCESSING | Figs. 2–4 |
| P-7 | Is each conclusion no stronger than a result shown? | C-EVIDENCE | Abstract, 4 |
| P-8 | Do values agree across text, figures and the paper's own inputs? | C-CONSISTENCY | all |
| P-9 | Are separate measurements separate data, including against earlier work by overlapping authors? | C-CONSISTENCY | Figs. 3–4 |
| P-10 | How many vessels, runs and devices stand behind each result? | C-STATISTICS | all |
| P-11 | Does the data scatter as the measurement should? | C-STATISTICS | Figs. 2a, 4b |
| P-12 | Does the boil-off model account for, or bound, the heat paths a cryostat design model normally includes (solid conduction incl. probe and wiring, radiation, gas)? | ad hoc; benchmark C-006 | Eqs. 5–11 |
| P-13 | Are model residuals examined for trend before extrapolating? | ad hoc; unverified judgement | Fig. 2 |
| P-14 | Is the SQUID bias scheme (dc or bias reversal) stated with the noise figure? | ad hoc; benchmarks C-002, C-004 | 2.6 |
| P-15 | Is the magnetic shielding stated with the noise figure? | ad hoc; benchmarks C-003, C-004, C-005 | 2.6 |
| P-16 | Are all A–H fit parameters and their temperature range given? | ad hoc; unverified judgement | 2.5, Fig. 3a |

## Part B: Reference triage

Record checks were run on identifiers (scripts/verify_citations.py, 32 of 32 listed identifiers match; reference 26 by arXiv id). No record carried a notice in that lookup.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 26 | Basis of the SQUID fabrication; authors overlap | 2.6 | matches | high |
| 19 | Prior Dewar heat-load model, >100 h with 0.8 L | 1 | matches | medium |
| 23 | Theory for the A–H fit | 2.5 | matches | medium |
| 27, 28, 29, 30, 31, 32 | Benchmark for "state-of-the-art range" | 3.4 | match | medium |
| 24, 25 | RSJ model | 2.5 | match | low |

Background, low priority, records match: 1–18, 20–22.

Incomplete or placeholder citations: none. The NIST G-10 CR conductivity fit (Eq. 5) is used without a citation; a reader would expect the NIST cryogenic material properties page (C-007).
