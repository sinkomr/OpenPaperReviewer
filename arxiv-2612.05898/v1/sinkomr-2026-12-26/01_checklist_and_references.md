# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: four-contact magnetotransport with in-situ single-axis rotation; hydrostatic pressure in piston-cylinder cells; angle determination from a Hall sensor and resistance symmetry; criterion-based extraction of phase boundaries. Ad hoc items were written for all four. No core card was dropped. No user concerns (standard review).

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are the data available, and is the analysis repeatable? | C-AVAILABILITY | whole paper |
| P-2 | Do samples and values agree everywhere? | C-CONSISTENCY | text, Figs. 1–12 |
| P-3 | Can derived numbers be recomputed? | C-CONSISTENCY | Figs. 2, 6, 10 |
| P-4 | Do figures show what the text says? | C-CONSISTENCY | Figs. 1, 4, 5 |
| P-5 | Do separate panels show separate data, and repeated data agree? | C-CONSISTENCY | Figs. 3, 4, 8, 9, 12 |
| P-6 | Is there a comparison in which the effect should be absent? | C-CONTROLS | SC and non-SC samples |
| P-7 | Were alternatives to the headline interpretations tested by measurement? | C-CONTROLS | coexistence, cutoff |
| P-8 | Were choices protected against expectation (criteria fixed, all data shown)? | C-CONTROLS | Hm criteria |
| P-9 | Is the evidence in proportion to the tier-3 claims? | C-EVIDENCE | coexistence, Fermi surface |
| P-10 | Do independent lines of evidence support each headline claim? | C-EVIDENCE | abstract |
| P-11 | Do conclusions match results? | C-EVIDENCE | abstract, Sec. V |
| P-12 | Do any values lie beyond established limits or best reports? | C-EVIDENCE | Hc2 |
| P-13 | Is every processing step described, raw data shown, and features robust? | C-PROCESSING | angle reduction, criteria |
| P-14 | Are uncertainties stated and carried through? | C-UNCERTAINTY | Hm, angle, pressure |
| P-15 | Are calibrations described? | C-UNCERTAINTY | pressure, rotator |
| P-16 | How many independent samples; is scatter in keeping with noise? | C-STATISTICS | whole paper |
| P-17 | Is the field-angle zero fixed with a stated uncertainty, and the same in all figures? | ad hoc (rotation transport); unverified judgement | Figs. 2–12 |
| P-18 | Is the pressure the low-temperature value, with uncertainty? | ad hoc (piston cells); unverified judgement | Sec. II |
| P-19 | Are first-order claims backed by up and down sweeps at the same conditions? | ad hoc; benchmark C-002, C-004 | Sec. IV, V |
| P-20 | Is Hm determined by a criterion independent of the superconducting transition? | ad hoc; benchmark C-004, C-005 | Figs. 3, 6 |

## Part B: Reference triage

Records were checked by DOI or arXiv identifier with `verify_citations.py`. No correction or retraction was reported for any of them.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [22] | cutoff; broadening of the transition | I, III, IV | matches | high |
| [24] | FP/SC3 separation, hysteresis, spillover, Fig. 6 points | IV, Fig. 6 | matches | high |
| [25] | cutoff, hysteresis, Fig. 6 points | III, IV, Fig. 6 | matches | high |
| [33] | cutoff, Hc2 value, Fig. 6 point | III, IV, Fig. 6 | matches | high |
| [34] | scaling relation Eq. (2) | IV | matches | high |
| [37] | easy/hard axes near pc | IV | matches | high |
| [43] | Fig. 6 c-axis anchor | IV, Fig. 6 | matches | high |
| [44] | spillover across Hm | IV | matches (arXiv) | high |
| [38] | analogy for phase coexistence | IV | matches | medium |
| [39] | analogy | IV | matches (DOI 10.1016/j.jmmm.2006.10.008, found from the printed PII) | medium |
| [40] | hysteresis | IV | matches | medium |
| [42] | analogy, single-component scaling | IV | matches | medium |
| [45] | spillover | IV | matches | medium |
| [16] | ambient metamagnetism | IV | matches | medium |
| [46]–[49] | comparison with other U compounds | IV | [46]–[49] match | medium |
| [7] | complex phases under field and pressure | I | entry gives no authors or year (the DOI is Hayes et al., Science 2021) | medium |
| [15] | Eq. (1) | IV | matches (PRB 110, 184520) | low |

Background, low priority (records match or are books without identifiers): [1]–[6], [8]–[14], [17]–[21], [23], [26]–[32], [35], [36], [41]. The title of [28] is printed with raw LaTeX markup.

Incomplete citations: [7]. Missing work: none named.
