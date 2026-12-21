# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards (all seven apply). Ad hoc items written for: current-driven switching transport / diode-effect measurement, and cryogenic thermal management. None for XRD, Raman or SEM (not central to the headline).

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Data available? | C-AVAILABILITY 1 | all |
| P-2 | Analysis (how currents are read off, η) reproducible? | C-AVAILABILITY 2 | §3.2.4 |
| P-3 | Uncertainties on headline numbers? | C-UNCERTAINTY 1–2 | η, currents |
| P-4 | Calibration and thermometry described? | C-UNCERTAINTY 3 | §2 |
| P-5 | A control where the effect should be absent? | C-CONTROLS 1 | NbN, 14 T |
| P-6 | Selection or blinding of traces disclosed? | C-CONTROLS 2 | figures |
| P-7 | Alternatives tested by measurement? | C-CONTROLS 3 | §3.2.4 |
| P-8 | Processing steps described? | C-PROCESSING 1–3 | I–V |
| P-9 | Evidence proportional; more than one line? | C-EVIDENCE 1–3 | headline |
| P-10 | Values beyond established limits? | C-EVIDENCE 4 | Tc, cooling power |
| P-11 | Same samples and values everywhere; numbers recompute? | C-CONSISTENCY 1–2 | all |
| P-12 | Figures show what the text says; separate data? | C-CONSISTENCY 3–4 | Figs 1–4 |
| P-13 | Number of samples and repeats stated; scatter plausible? | C-STATISTICS 1–4 | all |
| P-14 | Is the diode efficiency formed from the switching (S→N) currents of the two polarities, not from retrapping currents? | ad hoc [C-001] | Eq. 1 |
| P-15 | Are both sweep directions, from zero or reversed, compared so hysteresis is separated from polarity asymmetry? | ad hoc [C-001, C-002] | Figs 1, 4 |
| P-16 | Is self-heating tested by sweep rate, pulsing or bath-temperature dependence? | ad hoc [C-002] | §3.2.4 |
| P-17 | Is comparison between cryostats done with the same device state (R_N, Tc, contacts, temperature)? | ad hoc, unverified judgement | Fig. 4 |
| P-18 | Does any thermal model use properties at the operating temperature and include the dissipated power? | ad hoc, unverified judgement | §3.2.5 |

Dropped: none.

## Part B: Reference triage

Records were matched against Crossref by bibliographic query. Queries for [3], [10], [13], [18], [32], [33], [34] were rate-limited (not checked).

| Ref | Role | Where | Record | Notices | Priority |
|---|---|---|---|---|---|
| [31] Wu et al., Small 2018 | sole support for Raman MoO3 assignment | §3.2.2 | matches | none found | high |
| [32] Gurevich & Mints 1987 | support for electrothermal hysteresis | §3.2.4 | not checked | not checked | high |
| [33] Viña et al. 2003 | support for electrothermal hysteresis | §3.2.4 | not checked | not checked | high |
| [34] Xie 2012 | simulation tool | §3.2.5 | not checked | not checked | low |
| [35]–[37] | material constants | §3.2.5 | [35], [36], [37] DOIs found; [37] online 2010, cited 2011 | none found | medium |
| [13] Ando 2020 | field background | Intro | not checked | not checked | low |
| [15] G. Hu 2025 | cited for Hu et al. 2007 and others | Intro | matches | none found | medium |
| [16] Carapella 2010 | Py/Nb observation "in 2009" | Intro | matches; year 2010 | none found | medium |
| [27] J. Hu 2007 | Josephson diode design | Intro | matches | none found | medium |

Background, low priority: [1]–[14], [17]–[26], [28]–[30] otherwise match where checked. Corrections are registered by Crossref on [23] and [25]; neither carries a claim of this paper.

Placeholders: none. Uncited work a reader would expect: H. Courtois et al., PRL 101, 067002 (2008), on the thermal origin of switching/retrapping hysteresis [C-002].
