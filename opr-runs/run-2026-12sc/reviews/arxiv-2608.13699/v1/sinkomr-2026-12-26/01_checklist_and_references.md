# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: dc-magnetometry mapping of instability thresholds, magneto-optical imaging (MOI), ion irradiation, normal-metal overlayers. Ad hoc items were written for all four. No core card was dropped.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data behind Figs. 4-10 available? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis (thresholds, jump histogram) described enough to redo? | C-AVAILABILITY, C-PROCESSING | Figs. 4c, 5, 8 |
| P-3 | Do headline numbers carry uncertainties, propagated into derived values (S)? | C-UNCERTAINTY | Table II, thresholds |
| P-4 | Are calibrations described (fluence, magnetometer, thickness)? | C-UNCERTAINTY | Sec. II |
| P-5 | Is each effect compared with a control where it is absent? | C-CONTROLS | Figs. 4-11 |
| P-6 | Is each ordinary alternative for the suppression tested (lower Jc, Tc shift, implanted Ar, thickness loss)? | C-CONTROLS | Sec. IV.B-C |
| P-7 | Does the evidence match the word "complete"? | C-EVIDENCE | title, abstract |
| P-8 | Do conclusions match results without outrunning them? | C-EVIDENCE | abstract, Sec. V |
| P-9 | Are samples and values consistent between text, tables and figures? | C-CONSISTENCY | all |
| P-10 | Can derived numbers be recomputed? | C-CONSISTENCY | Table II, Fig. 4c |
| P-11 | Do figures show what the text says? | C-CONSISTENCY | all figures |
| P-12 | Are separate measurements separate data? | C-CONSISTENCY | Figs. 6, 11 |
| P-13 | Number of independent samples per condition? | C-STATISTICS | all |
| P-14 | Are differences in distributions larger than counting noise? | C-STATISTICS | Fig. 4c |
| P-15 | Is the scatter consistent with the measurement? | C-STATISTICS | Figs. 4, 7, 9 |
| P-16 | Are instability boundaries mapped with a stated criterion, over virgin and return branches? Benchmark: Colauto et al. 2008, 2007 [58, 59] | ad hoc (magnetometry) | Figs. 5, 8-10 |
| P-17 | Is MOI shown with repeats, since avalanche patterns differ run to run? Benchmark: Denisov et al. 2006 [57] | ad hoc (MOI) | Figs. 6, 11 |
| P-18 | Is the ion range and implanted fraction calculated (e.g. SRIM)? Benchmark: Ziegler et al., NIM B 268, 1818 (2010) | ad hoc (irradiation) | Sec. II |
| P-19 | Is the metal-superconductor thermal and electrical contact characterized? Benchmark: Vestgarden et al. 2013 [33] | ad hoc (overlayers) | Sec. II, IV.A |
| P-20 | Is Jc (or at least the moment width) reported when a treatment removes avalanches? Benchmark: Yurchenko et al. 2007 [61] | ad hoc (irradiation) | Sec. IV.B-C |

## Part B: Reference triage

Record checks were run with `verify_citations.py` on DOIs supplied by the reviewer (not printed in the paper) and, where a guessed DOI failed, with a Crossref bibliographic search. Several first-pass mismatches were wrong guesses by the reviewer, not errors in the paper. No correction or retraction notice was reported for any record that was looked up.

| Ref | Role | Where cited | Record check | Priority |
|---|---|---|---|---|
| [31] Colauto 2010 | basis: braking mechanism | I, IV.A | matches | high |
| [32] Baziljevich 2002 | source of heat-sink explanation | I, IV.A | matches (Crossref) | medium |
| [33] Vestgarden 2013 | theoretical basis | I, IV.A | matches (Crossref) | high |
| [34] Vestgarden 2014 | theoretical basis, S parameter | I, IV.A | matches | high |
| [50] Choi 2004 | justifies 1 um thickness | II, IV.A | matches (Crossref) | medium |
| [57] Denisov 2006 | background theory | IV.A | matches | medium |
| [58] Colauto 2008 | basis of threshold mapping | IV.A | matches | medium |
| [59] Colauto 2007 | basis of jump-size analysis | IV.A | matches (Crossref) | medium |
| [61] Yurchenko 2007 | theoretical basis of upper threshold | IV.B | matches | high |
| [62] Christen 1987 | cited at the Hc2 increase | IV.B | matches (Crossref) | medium |
| [45] Pease 1984 | background: irradiation changes Nb structure | I | matches (Crossref) | low |

Background, low priority, no record problem found: [1-3], [6], [7], [9-12], [14], [15], [17-21], [24-28], [30], [36], [37], [39], [41], [44], [49], [54-56]; by Crossref bibliographic search [4], [5], [8], [13], [16], [22], [29], [35], [40], [42], [43], [46-48], [51-53], [60]. Not checked (lookup rate-limited): [23], [38].

**Incomplete or placeholder citations:** none. Small record typos: "Appiled" in [48]; [52] garbled venue string.

**Relevant work not cited:** none asserted.
