# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: wide-field PL localization, HBT autocorrelation, Hong-Ou-Mandel (HOM) interference, optical multilayer simulation. Ad hoc items were written for all four.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data available or a reason given? | C-AVAILABILITY 1 | whole paper |
| P-2 | Are code and analysis steps given (fits, simulations, integration)? | C-AVAILABILITY 2 | p. 4-8 |
| P-3 | Does each headline quantity carry an uncertainty with a stated origin? | C-UNCERTAINTY 1 | p. 5-9 |
| P-4 | Are uncertainties carried into derived quantities (visibility, purity, precision)? | C-UNCERTAINTY 2 | p. 8-9 |
| P-5 | Are calibrations (pixel size, reflectivity reference, detector response) described? | C-UNCERTAINTY 3 | p. 4-8 |
| P-6 | Is there a comparison where the effect should be absent (no DBR; orthogonal polarization)? | C-CONTROLS 1 | p. 5, 8 |
| P-7 | Were choices protected against expectation (how the dot was chosen)? | C-CONTROLS 2 | p. 6 |
| P-8 | Are ordinary alternatives tested by measurement? | C-CONTROLS 3 | p. 6-8 |
| P-9 | Is every processing step described? | C-PROCESSING 1 | p. 5-8 |
| P-10 | Is unprocessed data shown for the headline results? | C-PROCESSING 2 | Fig. 3, 4 |
| P-11 | Do results survive changes of window, normalization or fit model? | C-PROCESSING 3 | p. 8 |
| P-12 | Is each tier-3 claim supported strongly enough? | C-EVIDENCE 1 | p. 3, 10 |
| P-13 | Independent lines of evidence for headline claims? | C-EVIDENCE 2 | whole paper |
| P-14 | Do abstract and summary match the body? | C-EVIDENCE 3 | p. 1, 9-10 |
| P-15 | Any value beyond an established limit? | C-EVIDENCE 4 | Fig. 2, 4 |
| P-16 | Same samples and values everywhere? | C-CONSISTENCY 1 | whole paper |
| P-17 | Can quoted numbers be recomputed? | C-CONSISTENCY 2 | p. 6-9 |
| P-18 | Do figures show what the text says? | C-CONSISTENCY 3 | Fig. 2-4 |
| P-19 | Do separate panels show separate data? | C-CONSISTENCY 4 | Fig. 2, 4 |
| P-20 | Number of emitters or samples behind each result? | C-STATISTICS 1 | p. 5-9 |
| P-21 | Effect sizes with uncertainties? | C-STATISTICS 2 | p. 7-8 |
| P-22 | How were the shown dot and images chosen? | C-STATISTICS 3 | p. 5-6 |
| P-23 | Is the scatter in keeping with quoted uncertainties? | C-STATISTICS 4 | Fig. 4 |
| P-24 | HBT: is the normalization taken at delays much longer than the blinking time? | ad hoc (HBT); benchmark C-003, which normalizes to peaks at delays far beyond the blinking time | p. 8, Fig. 4b |
| P-25 | HOM: are fitted model, raw integrated visibility and window consistent? | ad hoc (HOM); benchmark C-003 (same fit model, integral consistent with the measured visibility) | p. 8 |
| P-26 | HOM: are both polarizations normalized equally, and counting errors propagated? | ad hoc (HOM); benchmark C-001, C-003 (errors from counts or side peaks) | p. 8 |
| P-27 | Localization: does the precision follow from the photon budget and repeat measurements? | ad hoc (imaging); benchmark C-009 | p. 5-6 |
| P-28 | Simulation: do the plotted spectra follow from the stated layer indices and thicknesses, and is the collection angle stated? | ad hoc (multilayer optics); unverified judgement (checked by an independent transfer-matrix calculation) | p. 4, Fig. 2 |

No core card was dropped.

## Part B: Reference triage

| Ref | Role | Cited at | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [46] Vajner | comparison | p. 2, 9, Table 1 | matches | none found | high |
| [47] Kim | number source; comparison | p. 2, 8, Table 1 | matches | none found | high |
| [31] Hauser | number source; comparison | p. 2, 8, Table 1 | matches | none found | high |
| [43] Holewa 2024 | comparison; cited for a planar InGaAs result | p. 2, 9, Table 1 | matches (DOI lookup rate-limited; arXiv 2304.02515 opened) | not checked | high |
| [50] Joos | Table 1 value | Table 1 | matches | none found | medium |
| [52] Nawrath 2021 | Table 1 value; planar comparator | Table 1 | matches | none found | medium |
| [51] Nawrath 2023 | Table 1 value | Table 1 | matches | none found | medium |
| [39]-[42] | cited for In(Ga)As/GaAs strain-reducing C-band dots | p. 2 | matches ([39] is an InP/InGaAlAs DBR paper) | none found | medium |

Background, low priority: [1]-[30], [32]-[38], [44], [45], [48], [49]. Records checked by identifier lookup match, except: [4] not resolved (lookup rate-limited: not checked); [38] page is L620, listed as "1"; [37] article number is 8655, listed as "6"; [12] title carries an encoding error ("1.5 ?? m").

**Incomplete or duplicated citations.** No placeholders. Six works are listed twice: [9]=[44], [18]=[39], [19]=[40], [20]=[41], [21]=[42], [28]=[45]. [27] lacks volume and pages. [26], a chapter on photonic-crystal nanolasers, is cited under micropillars.

**Relevant work not cited.** None named: a search found no pulsed HOM result for a planar InAs/InP C-band device that the paper omits.
