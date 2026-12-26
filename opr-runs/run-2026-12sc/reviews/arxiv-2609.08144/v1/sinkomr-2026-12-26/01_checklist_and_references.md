# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques that matter to the headline: (i) HTS cavity fabrication and Q measurement; (ii) haloscope noise calibration and power-spectrum analysis; (iii) eigenmode simulation of seam leakage. Ad hoc items are written for all three.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data behind the limits available? | C-AVAILABILITY | p. 4 |
| P-2 | Is the analysis described well enough to redo? | C-AVAILABILITY | p. 4 |
| P-3 | Do headline quantities carry uncertainties? | C-UNCERTAINTY | Figs. 2–4 |
| P-4 | Are uncertainties propagated into the limit? | C-UNCERTAINTY | p. 4 |
| P-5 | Are instrument calibrations described? | C-UNCERTAINTY | pp. 3–4 |
| P-6 | Is there a comparison in which the effect is absent (copper cavity, unbacked seams)? | C-CONTROLS | pp. 1–3 |
| P-7 | Is the analysis protected against expectation (threshold, rescans, injected signals)? | C-CONTROLS | p. 4 |
| P-8 | Are ordinary alternatives tested by measurement? | C-CONTROLS | pp. 1–3 |
| P-9 | Is every processing step described with parameters? | C-PROCESSING | p. 4 |
| P-10 | Do results survive processing choices? | C-PROCESSING | p. 4 |
| P-11 | Do conclusions match results in scope and strength? | C-EVIDENCE | abstract, summary |
| P-12 | Do any values exceed established limits or prior bests? | C-EVIDENCE | Q0, T_sys, limits |
| P-13 | Are values consistent across text, figures, captions? | C-CONSISTENCY | all |
| P-14 | Can derived numbers be recomputed? | C-CONSISTENCY | pp. 2–4 |
| P-15 | Are exclusions (masking) and stopping rules disclosed? | C-STATISTICS | p. 4 |
| P-16 | Does the scatter of the grand spectrum fit the noise model? | C-STATISTICS | Fig. 4a,b |
| P-17 | Is the unloaded Q compared with a same-geometry copper value at the same frequency and temperature (benchmark: polygon YBCO vs OFHC copper of the same geometry, C-002)? | ad hoc (cavity) | p. 1 |
| P-18 | Is Q0 shown across every range claimed for it? (benchmark: logic) | ad hoc (cavity) | Fig. 2b |
| P-19 | Is T_sys uncertainty comparable to practice (6% quoted for an earlier haloscope, C-004)? | ad hoc (noise) | p. 4 |
| P-20 | Is the Bayesian exclusion defined as in the source (prior update 0.1 ↔ 90%, C-005)? | ad hoc (analysis) | p. 4 |
| P-21 | Is the leakage simulation's geometry given, including rod-end gaps, which tuning rods need (C-007, C-008)? | ad hoc (simulation) | Fig. 1 |

No core card was dropped. The sample-size item of C-STATISTICS is not applicable (one instrument, one run).

## Part B: Reference triage

Record checks by identifier lookup (Crossref, arXiv) on 2026-12-26.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [19] | source of fixed-cavity Q values and of the conductive-backing method | pp. 1–3 | matches | none | high |
| [18] | HTS cavity seam concept; N seams | pp. 1–2 | matches | none | high |
| [20] | "ULC engineering"; analysis pipeline; systematics | pp. 1–4 | matches (both parts) | none | medium |
| [26] | Bayesian framework | p. 4 | matches | none | medium |
| [23] | prior limits in this band (factor 60) | p. 1 | matches | none | medium |
| [11] | previous setup; pipeline | pp. 1–4 | matches | correction (publisher, 2021-08-11) on the record; no claim depends on a number from it | low |
| [12] | previous setup, JPA | pp. 1–4 | matches | none | low |
| [13] | copper Q ceiling | p. 1 | matches | none | low |
| [36] | pipeline, systematics | p. 4 | matches | none | low |
| [37] | ρ_a = 0.45 GeV/cm³ / line shape | p. 4 | matches | none | low |

Background, low priority: [1]–[10], [14]–[17], [21], [22], [24], [25], [31], [32], [35], [38]–[50]. [30], [33], [34] are vendor web pages, not checked. Lookups: all records match, except that [4] lists individual authors where Crossref lists "Planck Collaboration" (not an error), and the DOI linked for [43] (10.1038/s41467-022-33913-0) does not resolve; the article (Nat. Commun. 13, 6180) has DOI 10.1038/s41467-022-33913-6.

Incomplete or placeholder citations: none. "[39]" inside C-001 is that paper's own numbering.

Uncited work a reader would expect: none that changes a claim. Rod-end-gap studies (C-007, C-008) bear on the leakage discussion.
