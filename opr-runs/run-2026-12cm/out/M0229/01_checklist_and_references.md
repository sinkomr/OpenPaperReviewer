# Phase 1: Checklist and reference triage

## Part A: Checklist

All seven core cards apply; none dropped (protection against expectation, C-CONTROLS 2, is answered under P-8). No user concerns. Ad hoc items were written for: anti-Stokes photoluminescence, TCSPC, blinking analysis, dark-field strong-coupling spectroscopy. None were written for TEM/EDX or UV–vis, which do not carry a headline claim.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data behind the main results available, with location and form? | C-AVAILABILITY | Data availability, p. 10 |
| P-2 | Is the analysis described well enough to redo (PLE correction, fits, FLID, dwell times)? | C-AVAILABILITY | Methods; captions |
| P-3 | Is there a control where asPL should be absent, and is it shown? | C-CONTROLS | SI S1a; p. 3 |
| P-4 | Is each ordinary alternative for the headline interpretations tested by a measurement? | C-CONTROLS | pp. 3–7 |
| P-5 | Do headline quantities carry uncertainties with their origin? | C-UNCERTAINTY | Figs. 2, 4, 6 |
| P-6 | Are power, wavelength, collection and timing calibrations described? | C-UNCERTAINTY | Methods |
| P-7 | Is the number of independent nanocavities stated for each result? | C-STATISTICS | all figures |
| P-8 | Is the choice of representative particles and excluded data disclosed? | C-STATISTICS | Figs. 1f, 3, 4, 6 |
| P-9 | Does the scatter fit the stated measurement and the fitted curves? | C-STATISTICS | Fig. 2a,c; Fig. 3e |
| P-10 | Is every processing step from raw data to plot described? | C-PROCESSING | Figs. 2c, 3c, 4 |
| P-11 | Do features survive reasonable changes of processing choices? | C-PROCESSING | Fig. 2c, 4d |
| P-12 | Does each quantity have one value and unit everywhere, and can numbers be recomputed? | C-CONSISTENCY | abstract to captions |
| P-13 | Do figures show what the text says, with units and labels? | C-CONSISTENCY | Figs. 1–6 |
| P-14 | Do separately presented measurements show separate data? | C-CONSISTENCY | Figs. 1–6 |
| P-15 | Is evidence strong enough for tier-3 claims, with independent lines? | C-EVIDENCE | mechanism |
| P-16 | Are abstract, title and conclusions no stronger than the results? | C-EVIDENCE | title, abstract, p. 8 |
| P-17 | Does any value lie beyond established limits or best values without comment? | C-EVIDENCE | ΔE, efficiency, tail |
| P-18 | Up-conversion: is emission separated from pump leakage, Au light emission and Raman? | ad hoc: anti-Stokes PL (benchmark C-003) | Figs. 1f, 2b, 4a |
| P-19 | Up-conversion: do power and temperature dependences discriminate the mechanisms? | ad hoc: anti-Stokes PL (benchmark C-003) | Fig. 2a, SI S13 |
| P-20 | Time-resolved PL: source, filters, instrument response and reconvolution stated? | ad hoc: TCSPC (unverified judgement) | Fig. 4a, p. 9 |
| P-21 | Blinking: are dwell statistics robust to bin width and threshold? | ad hoc: blinking (benchmark C-007) | Fig. 4c,d |
| P-22 | Strong coupling: is the splitting compared with both linewidths? | ad hoc: dark-field spectroscopy (benchmark C-010) | Fig. 6a,b |

## Part B: Reference triage

Record checks by `verify_citations.py` on the 92 entries: 91 matched; ref. 47 was not found only because its identifier was truncated at "<" in parsing, and its DOI resolves at Crossref (title-level confirmation). One notice: ref. 61 has an Author Correction (doi:10.1038/s41467-019-11159-z), which changes acknowledgements only.

| Ref | Role | Where cited | Record | Notice | Priority |
|---|---|---|---|---|---|
| 27 | prior asPL; surface-state model | pp. 1, 3 | matches | none | high |
| 28 | prior asPL; range of shifts; strong enhancement | pp. 1, 3 | matches | none | high |
| 24 | 1–3 QD mode extent; strong coupling | pp. 2, 4, 7 | matches | none | high |
| 10 | B-type blinking | p. 4 | matches | none | high |
| 61 | trion radiative rate | p. 4 | matches | correction | high |
| 29, 30, 35, 44–47 | range of prior shifts | p. 3 | match (47 see above) | none | medium |
| 49, 50 | Urbach tail | p. 3 | matches | none | medium |
| 55–58 | exciton fine structure | p. 3 | matches | none | medium |
| 62 | dwell-time exponents | p. 5 | matches | none | medium |
| 63–75 | mechanism background | p. 6–7 | match | none | medium |

Background, low priority (all other entries 1–9, 11–23, 25, 26, 31–34, 36–43, 48, 51–54, 59, 60, 76–92): records match, no notices.

Incomplete or placeholder citations: none found. Refs 51 and 89 are the same work listed twice. Uncited work: none named.
