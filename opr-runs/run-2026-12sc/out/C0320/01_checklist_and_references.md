# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: TES transition characterization (ad hoc), optimum-filter baseline resolution (ad hoc), 55Fe/LED energy calibration (ad hoc), cross-talk and veto compatibility (ad hoc), Geant4 background simulation (core cards only), material screening (core cards only).

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and analysis available? | C-AVAILABILITY | p. 27 |
| P-2 | Are calibration, uncertainties and their propagation given for headline numbers? | C-UNCERTAINTY | Secs 5.3–5.5, Table 1 |
| P-3 | Is there a control or null for each main effect (noise, cross-talk)? | C-CONTROLS | Sec. 5.6 |
| P-4 | Were selections (best configuration, noise traces, template events) disclosed? | C-STATISTICS, C-CONTROLS | Secs 5.1, 5.4 |
| P-5 | Is processing (truncated fit, filtering) described and robust to choices? | C-PROCESSING | Secs 5.1, 5.3 |
| P-6 | Do text, tables, figures and captions agree, and do derived numbers recompute? | C-CONSISTENCY | all |
| P-7 | Is evidence in proportion to each claim, and conclusions no stronger than results? | C-EVIDENCE | abstract, Sec. 6 |
| P-8 | Is the number of independent units stated (detectors, channels, events, runs)? | C-STATISTICS | Secs 5.4, 5.6 |
| P-9 | Is the threshold measured by trigger efficiency and noise-trigger rate, not only quoted as 5σ? | ad hoc (benchmark: Abele et al., Phys. Rev. D 112, 072013, the paper's Ref. [8]) | Secs 5.4, 6 |
| P-10 | Is the absolute energy scale cross-checked between calibration methods near the region of interest, with a systematic uncertainty quoted on eV values? | ad hoc (benchmark: Ref. [8]; Cappelli et al., arXiv:2603.28276) | Secs 5.3–5.5 |
| P-11 | For a resolution quoted from a double-TES 2D filter, are per-channel values, noise correlation and trigger use stated? | ad hoc (benchmark: arXiv:2603.28276) | Sec. 5.1, Table 1 |
| P-12 | Does the transition-curve fit act on the quantity the text says (resistance or current ratio)? | ad hoc (benchmark: none beyond the paper's circuit, Sec. 3) | Sec. 2.4 |

No core card was dropped; C-CONTROLS items on randomization and blinding do not apply to an instrument commissioning.

## Part B: Reference triage

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [6] | sensitivity, 25 % scale tolerance | pp. 3, 22, 25 | matches | none | medium |
| [7] | 20 eV goal; 29 % comparison | pp. 2, 15, 21, 24 | matches | none | high |
| [8] | comparison detector, Cu/LED discrepancy, coincidence window | pp. 11–21 | matches | none | high |
| [10] | 18 % nonlinearity | p. 21 | matches | none | medium |
| [16] | background simulation procedure, physics-phase rate | pp. 3, 13, 14 | matches (arXiv) | none | medium |
| [44] | 2D filter, optimization, LED value | pp. 15, 19–21, 24 | matches (arXiv) | none | high |
| [48] | motivation to drop W under-layer | p. 17 | matches | none | low |
| [17] | pulse-shape model | pp. 6, 15, 16 | DOI resolves; the script reports a first-author mismatch that is a character-encoding difference (Pröbst) | none | medium (not opened: no open copy found) |
| [43] | CaWO4 radiopurity | p. 14 | DOI resolves; same encoding difference (Münster) | none | low |

Background, low priority, records match by DOI or arXiv: [1–5], [9] (a correction is registered, doi:10.1140/epjc/s10052-026-16224-8), [11–15], [18], [19] (erratum registered, doi:10.1140/epjc/s10052-024-13581-0; the paper notes it), [21–26], [35], [40–42], [45–47], [51–53]. Not checked (no DOI or arXiv identifier): [20], [27–34], [36–39], [49], [50].

Incomplete citations: [27] has no DOI; [31] is a thesis "in preparation"; [34] is "unpublished". No placeholder marks in the text.

Uncited relevant work: CRESST-III first results (Abdelhameed et al., Phys. Rev. D 100, 102002; arXiv:1904.00498) reports a CaWO4 detector with 4.6 eV baseline resolution; a reader would expect it next to a "best reported CaWO4" statement.
