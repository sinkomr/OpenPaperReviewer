# Phase 1: checklist and reference triage

## Part A: checklist

Techniques: time-resolved pump-probe reflectivity (mid-IR pump); FTIR transmission; DFT (constrained, Wannier frozen-phonon). Ad hoc items written for pump-probe and for the DFT force model. No core card was dropped.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | SM p. 21 |
| P-2 | Do headline quantities carry uncertainties, carried into derived values? | C-UNCERTAINTY | Figs. 2, 4 |
| P-3 | Is each calibration (fluence, time zero) described? | C-UNCERTAINTY | SM pp. 2, 4 |
| P-4 | Are there controls that separate a phonon-specific effect from an experimental one? | C-CONTROLS | Figs. 1, 2 |
| P-5 | Is each ordinary alternative to the mechanism tested? | C-CONTROLS | pp. 3-5 |
| P-6 | Is every processing step described, with raw data shown? | C-PROCESSING | SM pp. 5-8 |
| P-7 | Do results survive reasonable processing and fit choices? | C-PROCESSING | Fig. 2, Fig. 4 |
| P-8 | Is evidence in proportion for the tier-3 claims? | C-EVIDENCE | abstract |
| P-9 | Do values, conditions and descriptions agree across text, figures and SM? | C-CONSISTENCY | whole paper |
| P-10 | Are numbers of scans, fit points and replications stated? | C-STATISTICS | SM |
| P-11 | Was data exclusion or point selection disclosed? | C-STATISTICS | Fig. 2b, fit |
| P-12 | Is time zero and relative phase fixed independently of the sample response (cross-correlation on a reference)? | ad hoc (pump-probe); benchmark C-005 (DECP cosine phase referenced to pump arrival), otherwise unverified judgement | Fig. 4b |
| P-13 | Are the two setups cross-calibrated at a common photon energy and fluence? | ad hoc (pump-probe); unverified judgement | Fig. 2c |
| P-14 | Does the band-structure calculation include spin-orbit coupling, which is strong in Te? | ad hoc (DFT); benchmark C-007 | SM p. 14 |
| P-15 | Is the broadening of the model consistent with the measured absorption edge? | ad hoc (DFT optics); unverified judgement | Fig. 4, Fig. S5 |

## Part B: reference triage

| Ref | Role | Where | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [9] Zeiger 1992 | theoretical basis (DECP) | pp. 1, 3 | matches | none found | high |
| [12] Stevens 2002 | theoretical basis (two-Raman) | pp. 1, 3 | matches | none found | high |
| [31] Johnson 2009 | number (1.15 pm) | p. 3 | matches | none found | high |
| [32] Hunsche 1995 | number (2%) | p. 3 | matches | none found | high |
| [33] Wörle 2021 | plausibility of the lifetime | p. 5 | matches | none found | high |
| [34] Schultze 2014 | plausibility of the lifetime | p. 5 | matches | none found | high |
| [35] Dogadov 2026 | comparison | p. 5 | matches | none found | medium |
| [36] Qu 2025 | support, momentum dependence | p. 5 | matches (checked in Phase 7) | none found | medium |
| [37] Waldecker 2017 | support, momentum dependence | p. 5 | matches | none found | medium |
| [19] Zhuo 2024 | carrier persistence | p. 2 | not checked (no identifier) | not checked | low |

Other references ([1-8], [10, 11, 13-18, 20-30] and the SM list) are background or method citations, low priority, not checked for want of an identifier; Palik (SM [2]) supplies optical constants and was not opened.

Incomplete citations: none found. Ref. [20] points to the appended SM.

Relevant work not cited: Hirayama et al., Phys. Rev. Lett. 114, 206401 (2015) [C-007], on the strong spin-orbit effects in the Te bands near the gap, which bears directly on the model of near-gap transitions.
